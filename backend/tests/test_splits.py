from pathlib import Path

import yaml

DATA = Path(__file__).resolve().parents[2] / "data"


def read_split(name: str) -> list[str]:
    lines = (DATA / "splits" / name).read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.startswith("#")]


def test_splits_match_sources() -> None:
    test, dev = read_split("test.txt"), read_split("dev.txt")
    sources = {e["id"] for e in yaml.safe_load((DATA / "sources.yaml").read_text(encoding="utf-8"))}
    assert not set(test) & set(dev), "ids in both splits"
    assert not set(test + dev) - sources, "ids missing from sources.yaml"
    assert not sources - set(test + dev), "sources in no split"
    assert len(test + dev) == len(set(test + dev)), "duplicate ids"
    assert len(test) == 6
