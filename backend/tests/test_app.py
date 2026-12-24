import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ["DATABASE_PATH"] = "/tmp/test-shopping.db"
from fastapi.testclient import TestClient
from app.main import app
from app.nlp import parse

client = TestClient(app)

def test_parse_english_budget():
    r = parse("I need 1 litre milk, 12 eggs, bread, rice and cooking oil under 1000")
    names = [i.name for i in r.items]
    assert names == ["milk", "eggs", "bread", "rice", "cooking oil"]
    assert r.budget == 1000

def test_parse_telugu():
    r = parse("naku 1 litre paalu, 12 gudlu, biyyam kavali 500 lopu")
    assert [i.name for i in r.items] == ["milk", "eggs", "rice"]
    assert r.language == "telugu" and r.budget == 500

def test_compare_mock_and_budget():
    r = client.post("/compare", json={"text": "milk and eggs under 1000"}).json()
    assert r["within_budget"] and r["best_total"] > 0
    assert all(o["is_mock"] for g in r["groups"] for o in g["options"])

def test_cart_needs_confirmation():
    assert client.post("/cart/add", json={"product_id": "zepto-milk"}).status_code == 400
    ok = client.post("/cart/add", json={"product_id": "zepto-milk", "confirmed": True})
    assert ok.status_code == 200 and ok.json()["total"] >= 66
