import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "src"))

if not (ROOT / "chroma_db").exists():
    pytest.skip("chroma_db nahi bana, pehle ingest chalao", allow_module_level=True)

os.chdir(ROOT)
from retrieve import retrieve

CASES = [
    ("Delivery charges kitne hain?", "Delivery > Delivery Charges"),
    ("Do you accept credit cards?", "Payment Methods > Payment Options"),
    ("Can I return a dupatta?", "Return and Exchange Policy > Items That Cannot Be Returned"),
]


def test_known_questions_find_right_chunk():
    for question, expected in CASES:
        titles = [m["title"] for m, d in retrieve(question, k=3)]
        assert expected in titles, f"{question} -> {titles}"