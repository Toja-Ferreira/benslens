import json
from pathlib import Path

import pytest
import yaml

from app.schema import Plan

GOLD = Path(__file__).resolve().parents[2] / "data" / "gold"


SOURCES = {e["id"] for e in yaml.safe_load((GOLD.parent / "sources.yaml").read_text(encoding="utf-8"))}


@pytest.mark.parametrize("path", sorted(GOLD.glob("*.json")), ids=lambda p: p.stem)
def test_final_gold_is_valid(path: Path) -> None:
    plan = Plan.model_validate(json.loads(path.read_text(encoding="utf-8")))
    assert plan.plan_id == path.stem and path.stem in SOURCES


def test_every_gold_file_belongs_to_a_source() -> None:
    names = {p.stem for p in GOLD.glob("**/*.json")}
    assert names <= SOURCES, names - SOURCES
