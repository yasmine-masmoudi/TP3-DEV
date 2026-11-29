
from fastapi.testclient import TestClient
from main import app, items

client = TestClient(app)


def test_soustraction():
    response = client.get("/soustraction?a=10&b=4")
    assert response.status_code == 200
    assert response.json() == {"result a-b=": 6, "developer": "Dev1"}


def test_addition():
    response = client.get("/addition?a=10&b=5")
    assert response.json()["result a+b="] == 15


def test_greeting():
    response = client.get("/greeting?name=Yasmine")
    assert response.json()["message"] == "Hello, Yasmine"


def test_divide():
    response = client.post("/divide?a=10&b=2")
    assert response.json()["result"] == 5


def test_divide_by_zero():
    response = client.post("/divide?a=10&b=0")
    assert response.json()["error"] == "Division par zéro impossible"


def test_multiply():
    response = client.post("/multiply?a=4&b=5")
    assert response.json()["result"] == 20


def test_update_item():
    response = client.put("/update/1?name=NouveauProduit")
    assert response.json()["item"]["name"] == "NouveauProduit"
    items[1] = {"name": "Produit A"}


def test_update_item_not_found():
    response = client.put("/update/999?name=Test")
    assert response.json()["error"] == "Élément introuvable"


def test_remove_item():
    items[999] = {"name": "Produit Test"}
    response = client.delete("/remove/999")
    assert response.json()["message"] == "Élément 999 supprimé"


def test_remove_item_not_found():
    response = client.delete("/remove/999")
    assert response.json()["error"] == "Élément introuvable"
