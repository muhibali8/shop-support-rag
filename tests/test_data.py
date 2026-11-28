import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "src"))
from ingest import chunk_markdown

text = (ROOT / "data" / "zaras_boutique.md").read_text(encoding="utf-8")
chunks = chunk_markdown(text)


def test_data_makes_chunks():
    assert len(chunks) > 0


def test_every_chunk_has_title_and_text():
    for c in chunks:
        assert c["title"].strip() != ""
        assert c["text"].strip() != ""


def test_titles_are_unique():
    titles = [c["title"] for c in chunks]
    assert len(titles) == len(set(titles))