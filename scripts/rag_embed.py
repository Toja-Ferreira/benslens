"""Rank the pieces of scripts/trial_rag.py by meaning, with a local embedding model.

Usage:  python scripts/rag_embed.py DIR   # DIR/pieces.json to DIR/ranks.json
Nothing leaves the machine. Needs a GPU and sentence-transformers, which this project does not install: run it
with a Python that has them.
"""

import importlib
import json
import sys
from pathlib import Path

MODEL = "Qwen/Qwen3-Embedding-4B"


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    folder = Path(argv[0])
    data = json.loads((folder / "pieces.json").read_text(encoding="utf-8"))
    library = importlib.import_module("sentence_transformers")
    model = library.SentenceTransformer(MODEL, model_kwargs={"torch_dtype": "float16"}, device="cuda")
    areas = list(data["queries"])
    asked = model.encode(list(data["queries"].values()), prompt_name="query", normalize_embeddings=True)
    ranks: dict[str, dict[str, dict[str, list[int]]]] = {}
    for doc_id, arms in data["pieces"].items():
        ranks[doc_id] = {}
        for arm, pieces in arms.items():
            scores = asked @ model.encode(pieces, normalize_embeddings=True, batch_size=8).T
            ranks[doc_id][arm] = {
                area: [int(i) for i in (-row).argsort()] for area, row in zip(areas, scores, strict=True)
            }
    (folder / "ranks.json").write_text(json.dumps(ranks), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
