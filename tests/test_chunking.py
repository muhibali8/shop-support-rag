import sys

sys.path.insert(0, "src")
from ingest import chunk_markdown


def test_heading_path_becomes_title():
    md = "# Shop\n\n## Delivery\n\n### Charges\n- PKR 250\n"
    chunks = chunk_markdown(md)
    assert len(chunks) == 1
    assert chunks[0]["title"] == "Delivery > Charges"

def test_faq_split_into_separate_chunks():
    md = (
        "## Frequently Asked Questions\n\n"
        "**Do you offer gift wrapping?**\nYes, for PKR 300.\n\n"
        "**Do you have a shop?**\nNo.\n"
    )
    chunks = chunk_markdown(md)
    assert len(chunks) == 2
    assert chunks[0]["title"] == "Frequently Asked Questions > Do you offer gift wrapping?"
    assert "PKR 300" in chunks[0]["text"]