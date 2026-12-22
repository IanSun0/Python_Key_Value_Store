from store import Store 
from handler import handle 

def test_set_then_get():
    store = Store()
    assert handle(store, "SET", ["name", "Ian"]) == "OK"
    assert handle(store, "GET", ["name"]) == "Ian"

def test_unknown():
    store = Store()
    assert handle(store, "FLY", []) == "ERROR unknown command"
