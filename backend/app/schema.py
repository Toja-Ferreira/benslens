"""benslens: canonical schema for one health/dental insurance plan.

One `Plan` = one source document. Which tier, if several: LABELLING.md §1.
Every extracted value carries `evidence` (page + short verbatim quote).

Design choices (human rules in LABELLING.md):
- Coverage status is four-valued: covered / excluded / optional_addon / not_stated.
- Every "how much / how long" slot has an explicit status:
    stated     -> the document gives a value (list/number filled, with evidence)
    none       -> the document explicitly says there is none ("full cover",
                  "sem copagamento", "no waiting period")
    not_stated -> the document says nothing (or defers to other documents)
  So "full cover" and "see policy conditions" are never confused, and eval can
  score invented limits separately from missed ones.
- One fact = one object: a Limit is EITHER money OR a count, never both.
- Cost sharing is always what the MEMBER pays.
- Money arrives as JSON numbers only. Strings are rejected, so "2.000" can never
  silently become 2.
- Gap flags vs the statutory baseline are NOT part of a Plan: they are
  computed from Plan + Baseline.
"""

from __future__ import annotations

from decimal import Decimal
from enum import StrEnum
from typing import Annotated, Literal

from pydantic import BaseModel, Field, HttpUrl, PlainSerializer, field_validator, model_validator

MAX_QUOTE_WORDS = 25

# Pydantic writes Decimal to JSON as a string, which Money rejects on reload.
JsonDecimal = Annotated[Decimal, PlainSerializer(float, return_type=float, when_used="json")]


class Country(StrEnum):
    PT = "PT"
    ES = "ES"
    IE = "IE"
    FR = "FR"
    IT = "IT"


class Lang(StrEnum):
    pt = "pt"
    es = "es"
    en = "en"
    fr = "fr"
    it = "it"


COUNTRY_LANG = {
    Country.PT: Lang.pt,
    Country.ES: Lang.es,
    Country.IE: Lang.en,
    Country.FR: Lang.fr,
    Country.IT: Lang.it,
}


class DocType(StrEnum):
    ipid = "ipid"  # EU IPID, Reg. (EU) 2017/1469 format
    table_of_cover = "table_of_cover"  # Irish insurer benefit table


class CoverageArea(StrEnum):
    inpatient = "inpatient"
    day_case = "day_case"
    outpatient_gp = "outpatient_gp"
    outpatient_specialist = "outpatient_specialist"
    diagnostics = "diagnostics"
    emergency = "emergency"
    maternity = "maternity"
    mental_health = "mental_health"
    dental = "dental"
    optical = "optical"
    therapies = "therapies"
    pharmacy = "pharmacy"
    oncology = "oncology"
    overseas_emergency = "overseas_emergency"
    telemedicine = "telemedicine"


CoverageStatus = Literal["covered", "excluded", "optional_addon", "not_stated"]
SlotStatus = Literal["stated", "none", "not_stated"]
# "unspecified": the document gives an amount but no period or unit; "other": it gives one that no value
# here expresses, so read the quote (LABELLING.md §5). per_month, per_24_months, per_prescription and other
# exist since rules v3: labels made with v2 never use them.
Basis = Literal[
    "per_year",
    "per_month",
    "per_24_months",
    "per_event",
    "per_visit",
    "per_day",
    "per_claim",
    "per_prescription",
    "lifetime",
    "other",
    "unspecified",
]


class Evidence(BaseModel):
    page: int = Field(ge=1, description="1-based physical PDF page")
    quote: str = Field(min_length=1, description="Verbatim span, original language, <=25 words")

    @field_validator("quote")
    @classmethod
    def _quote_ok(cls, v: str) -> str:
        v = " ".join(v.split())
        if not v:
            raise ValueError("quote is empty")
        if len(v.split()) > MAX_QUOTE_WORDS:
            raise ValueError(f"quote has more than {MAX_QUOTE_WORDS} words")
        return v


class Money(BaseModel):
    amount: JsonDecimal = Field(ge=0)
    currency: Literal["EUR"] = "EUR"

    @field_validator("amount", mode="before")
    @classmethod
    def _numbers_only(cls, v: object) -> object:
        if isinstance(v, str):
            # ValueError, not TypeError: Pydantic only turns ValueError into a ValidationError.
            raise ValueError("amount must be a JSON number; normalise text like '2.000 €' first")  # noqa: TRY004, RUF100
        return v


class Limit(BaseModel):
    """A cap on what the insurer pays: EITHER money OR a count."""

    money: Money | None = None
    max_count: int | None = Field(default=None, ge=1)
    basis: Basis
    evidence: list[Evidence] = Field(min_length=1)

    @model_validator(mode="after")
    def _exactly_one(self) -> Limit:
        if (self.money is None) == (self.max_count is None):
            raise ValueError("Limit needs exactly one of money or max_count (split into two limits)")
        return self


class CostShare(BaseModel):
    """What the MEMBER pays. Insurer 'pays 80%' -> member_pct=20."""

    kind: Literal["copay_fixed", "coinsurance", "excess"]
    money: Money | None = None
    member_pct: JsonDecimal | None = Field(default=None, ge=0, le=100)
    basis: Basis
    evidence: list[Evidence] = Field(min_length=1)

    @model_validator(mode="after")
    def _shape(self) -> CostShare:
        if self.kind == "coinsurance":
            if self.member_pct is None or self.money is not None:
                raise ValueError("coinsurance needs member_pct only")
        elif self.money is None or self.member_pct is not None:
            raise ValueError(f"{self.kind} needs money only")
        return self


def _check_slot(name: str, status: SlotStatus, filled: bool) -> None:
    if status == "stated" and not filled:
        raise ValueError(f"{name}: status 'stated' but no value")
    if status != "stated" and filled:
        raise ValueError(f"{name}: value given but status is '{status}'")


class AreaCover(BaseModel):
    area: CoverageArea
    status: CoverageStatus
    evidence: list[Evidence] = []
    limits_status: SlotStatus = "not_stated"
    limits: list[Limit] = []
    limits_evidence: list[Evidence] = []  # only for 'none'; stated limits carry their own
    cost_sharing_status: SlotStatus = "not_stated"
    cost_sharing: list[CostShare] = []
    cost_sharing_evidence: list[Evidence] = []  # only for 'none'
    waiting_status: SlotStatus = "not_stated"
    waiting_period_days: int | None = Field(default=None, ge=1)
    waiting_evidence: list[Evidence] = []
    # Rows after the recorded one. None: not recorded (labels before rules v3), not "no other rows".
    other_rows: list[Evidence] | None = None

    @model_validator(mode="after")
    def _consistent(self) -> AreaCover:
        a = self.area.value
        if self.status != "not_stated" and not self.evidence:
            raise ValueError(f"{a}: status '{self.status}' needs evidence")
        if self.status == "not_stated" and self.evidence:
            raise ValueError(f"{a}: not_stated must have no evidence")
        if self.status in ("excluded", "not_stated"):
            slots = (self.limits_status, self.cost_sharing_status, self.waiting_status)
            if any(s != "not_stated" for s in slots):
                raise ValueError(
                    f"{a}: '{self.status}' area cannot have limits, cost sharing or waiting period"
                )
            if self.other_rows:
                raise ValueError(f"{a}: '{self.status}' area cannot have other_rows")
        _check_slot(f"{a}.limits", self.limits_status, bool(self.limits))
        _check_slot(f"{a}.cost_sharing", self.cost_sharing_status, bool(self.cost_sharing))
        _check_slot(f"{a}.waiting", self.waiting_status, self.waiting_period_days is not None)
        for slot, status, evidence in (
            ("limits", self.limits_status, self.limits_evidence),
            ("cost_sharing", self.cost_sharing_status, self.cost_sharing_evidence),
        ):
            if status == "none" and not evidence:
                raise ValueError(f"{a}: {slot} 'none' needs {slot}_evidence")
            if status != "none" and evidence:
                raise ValueError(f"{a}: {slot}_evidence is only for status 'none'")
        if self.waiting_status == "not_stated" and self.waiting_evidence:
            raise ValueError(f"{a}: waiting 'not_stated' must have no waiting_evidence")
        if self.waiting_status in ("stated", "none") and not self.waiting_evidence:
            raise ValueError(f"{a}: waiting '{self.waiting_status}' needs waiting_evidence")
        return self


class ExclusionCategory(StrEnum):
    pre_existing = "pre_existing"
    cosmetic = "cosmetic"
    fertility = "fertility"
    self_inflicted = "self_inflicted"
    alcohol_drugs = "alcohol_drugs"
    hazardous_sports = "hazardous_sports"
    compulsory_insurance = "compulsory_insurance"
    epidemics = "epidemics"
    war_terrorism = "war_terrorism"
    experimental = "experimental"
    other = "other"


class Exclusion(BaseModel):
    category: ExclusionCategory
    evidence: list[Evidence] = Field(min_length=1)


PlanEvidenceKey = Literal[
    "is_group_product",
    "network_model",
    "territorial_scope",
    "general_waiting",
    "overall_limit",  # only for status 'none'
    "general_excess",  # only for status 'none'
]


class Plan(BaseModel):
    # identity / provenance: filled by the pipeline from sources.yaml, not graded
    plan_id: str = Field(pattern=r"^[a-z0-9_]+$")
    source_url: HttpUrl
    doc_type: DocType
    country: Country
    language: Lang
    insurer: str = Field(min_length=1)  # graded, no evidence required
    product_name: str = Field(min_length=1)  # graded, no evidence required
    tier_count: int = Field(default=1, ge=1)  # recorded, not graded
    plan_name: str | None = Field(default=None, min_length=1)  # "Name (labelled tier)" if tier_count > 1
    ambiguities: list[str] = Field(default_factory=list)  # reference labels only; not graded
    prompt_sha256: str | None = Field(default=None, pattern=r"^[0-9a-f]{64}$")  # reference labels only

    # plan-level facts: evidence in plan_evidence when set
    is_group_product: bool | None = None
    network_model: Literal["network", "reimbursement", "mixed", "not_stated"] = "not_stated"
    territorial_scope: Literal["national", "europe", "worldwide", "not_stated"] = "not_stated"
    overall_limit_status: SlotStatus = "not_stated"
    overall_annual_limit: Limit | None = None
    general_excess_status: SlotStatus = "not_stated"
    general_excess: CostShare | None = None
    general_waiting_status: SlotStatus = "not_stated"
    general_waiting_period_days: int | None = Field(default=None, ge=1)
    plan_evidence: dict[PlanEvidenceKey, list[Evidence]] = {}

    coverage: list[AreaCover]
    exclusions: list[Exclusion] = []

    @model_validator(mode="after")
    def _plan_rules(self) -> Plan:
        if self.doc_type == DocType.table_of_cover and self.country not in (Country.IE, Country.FR):
            raise ValueError("table_of_cover requires country IE or FR")
        if self.language != COUNTRY_LANG[self.country]:
            raise ValueError(
                f"country {self.country.value} requires language '{COUNTRY_LANG[self.country].value}'"
            )

        if self.tier_count > 1 and not self.plan_name:
            raise ValueError("several tiers: plan_name must name the labelled tier")

        seen = [c.area for c in self.coverage]
        if len(seen) != len(set(seen)):
            raise ValueError("duplicate coverage area")
        missing = set(CoverageArea) - set(seen)
        if missing:
            raise ValueError(
                f"every area must be labelled (use not_stated): {sorted(m.value for m in missing)}"
            )

        _check_slot("overall_annual_limit", self.overall_limit_status, self.overall_annual_limit is not None)
        if self.overall_annual_limit and self.overall_annual_limit.basis not in ("per_year", "unspecified"):
            raise ValueError("overall_annual_limit must have basis per_year or unspecified")
        _check_slot("general_excess", self.general_excess_status, self.general_excess is not None)
        if self.general_excess and self.general_excess.kind != "excess":
            raise ValueError("general_excess must be kind 'excess'")
        _check_slot(
            "general_waiting", self.general_waiting_status, self.general_waiting_period_days is not None
        )

        needs = {
            "is_group_product": self.is_group_product is not None,
            "network_model": self.network_model != "not_stated",
            "territorial_scope": self.territorial_scope != "not_stated",
            "general_waiting": self.general_waiting_status != "not_stated",
            "overall_limit": self.overall_limit_status == "none",
            "general_excess": self.general_excess_status == "none",
        }
        for key, required in needs.items():
            has = bool(self.plan_evidence.get(key))  # type: ignore[call-overload]
            if required and not has:
                raise ValueError(f"{key} is set but plan_evidence['{key}'] is missing")
            if not required and has:
                raise ValueError(f"plan_evidence['{key}'] given but {key} is not set")

        cats = [e.category for e in self.exclusions]
        if len(cats) != len(set(cats)):
            raise ValueError("one Exclusion per category (merge evidences)")
        return self


# The LLM fills these; the pipeline adds identity/provenance fields.
PIPELINE_FIELDS = {"plan_id", "source_url", "doc_type", "country", "language"}
LLM_FIELDS = set(Plan.model_fields) - PIPELINE_FIELDS


# --- What the public system covers. scripts/baseline.py fills it; rules in docs/baseline-rules.md. ---


class PublicEvidence(Evidence):
    source: str = Field(pattern=r"^[a-z0-9_]+$", description="Source id, as printed above its text")
    page: int = Field(ge=1, description="Page number, as printed in the source text")


class PublicArea(BaseModel):
    """What a standard adult gets from the public system in one area, and whether they pay for it."""

    area: CoverageArea
    status: Literal["covered", "partial", "not_covered", "not_stated"]
    evidence: list[PublicEvidence] = []
    charge: Literal["free", "charged", "not_stated"] = "not_stated"
    charge_evidence: list[PublicEvidence] = []

    @model_validator(mode="after")
    def _consistent(self) -> PublicArea:
        a = self.area.value
        if (self.status != "not_stated") != bool(self.evidence):
            raise ValueError(f"{a}: evidence is needed for every status except not_stated, and only then")
        if (self.charge != "not_stated") != bool(self.charge_evidence):
            raise ValueError(f"{a}: charge_evidence is needed for free or charged, and only then")
        if self.charge != "not_stated" and self.status not in ("covered", "partial"):
            raise ValueError(f"{a}: a '{self.status}' area cannot have a charge")
        return self


class Baseline(BaseModel):
    country: Country
    areas: list[PublicArea]

    @model_validator(mode="after")
    def _every_area_once(self) -> Baseline:
        if sorted(a.area for a in self.areas) != sorted(CoverageArea):
            raise ValueError("every area must be given exactly once (use not_stated)")
        return self
