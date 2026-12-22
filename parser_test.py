from parser import parse

def test_parse_set():
    assert parse("set name Ian") == ("SET", ["name", "Ian"])

def test_parse_empty():
    assert parse("") is None