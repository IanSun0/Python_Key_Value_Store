from store import Store

def test_set_and_get():
    store = Store()
    store.set("name", "Ian")
    assert store.get("name") == "Ian"

def test_delete():
    store = Store()
    store.set("name", "Ian")
    assert store.delete("name") == True
    assert store.get("name") is None

def test_get_missing():
    store = Store()
    assert store.get("nope") is None