from pathlib import Path

import yaml

DATA = Path(__file__).resolve().parents[2] / "data"


def read_split(name: str) -> list[str]:
    lines = (DATA / "splits" / name).read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.startswith("#")]


def test_splits_match_sources() -> None:
    test, dev = read_split("test.txt"), read_split("dev.txt")
    sources = {e["id"] for e in yaml.safe_load((DATA / "sources.yaml").read_text(encoding="utf-8"))}
    sources -= {i for p in (DATA / "splits").glob("holdout-*.txt") for i in read_split(p.name)}
    assert not set(test) & set(dev), "ids in both splits"
    assert not set(test + dev) - sources, "ids missing from sources.yaml"
    assert not sources - set(test + dev), "sources in no split"
    assert len(test + dev) == len(set(test + dev)), "duplicate ids"
    assert len(test) == 6


def test_a_holdout_is_never_a_document_already_seen() -> None:
    seen = set(read_split("test.txt") + read_split("dev.txt"))
    for path in (DATA / "splits").glob("holdout-*.txt"):
        assert not seen & set(read_split(path.name)), path.name


def test_irish_test_pair_is_two_tables_from_different_insurers() -> None:
    sources = {e["id"]: e for e in yaml.safe_load((DATA / "sources.yaml").read_text(encoding="utf-8"))}
    irish = [i for i in read_split("test.txt") if sources[i]["country"] == "IE"]
    assert [sources[i]["doc_type"] for i in irish] == ["table_of_cover"] * 2
    assert len({i.split("_")[1] for i in irish}) == 2, "same insurer twice"
