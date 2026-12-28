import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from validate import validate  # noqa: E402


def test_pack_structure_valid():
    assert validate() == []


def test_missing_pack_reported(tmp_path):
    assert validate(tmp_path)
