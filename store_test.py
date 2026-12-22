from store import Store

def test_set_and_get():
    store = Store()
    store.set("name", "Ian")
    assert store.get("name") == "Ian"