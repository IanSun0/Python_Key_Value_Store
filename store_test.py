from store import Store
import time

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

#expire command
def test_expire():
    store = Store()
    store.set("code", "1234")
    store.expire("code", 0.1)
    time.sleep(0.2)
    assert store.get("code") == None

def test_cleanup():
    store = Store()
    store.set("code", "1234")
    store.expire("code", 0.1)
    time.sleep(0.2)
    store.cleanup()
    assert "code" not in store.data