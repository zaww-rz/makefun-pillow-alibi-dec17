from main import ENTRY, write_entry


def test_character_bounds():
    assert 1 <= len(ENTRY) <= 160


def test_single_line():
    assert "\n" not in ENTRY
    assert "\r" not in ENTRY
    assert ENTRY == ENTRY.strip()


def test_on_subject_pillow():
    assert "pillow" in ENTRY.lower()


def test_trailing_newline(tmp_path):
    target = tmp_path / "entry.txt"
    written = write_entry(str(target))
    data = open(written, "rb").read()
    assert data.endswith(b"\n")
    assert not data.endswith(b"\n\n")
    assert data.decode("utf-8").rstrip("\n") == ENTRY
