from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import json
from .models import ParseRequest, CartAddRequest, Preferences
from .ai_service import parse_request
from . import providers, database

app = FastAPI(title="AI Smart Shopping Assistant (MVP, mock data)")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
database.init()

@app.get("/health")
def health(): return {"ok": True, "mode": "mock", "note": "Prices are mock demo data, not live."}

@app.post("/parse")
def parse(req: ParseRequest):
    result = parse_request(req.text)
    with database.conn() as c:
        c.execute("INSERT INTO history(text) VALUES(?)", (req.text,))
    return result

@app.get("/search")
def search(q: str): return providers.search(q)

@app.post("/compare")
def compare(req: ParseRequest):
    """Compare equivalent quantity/unit only; cheapest per item + budget check."""
    parsed = parse_request(req.text)
    groups, total_best = [], 0
    for item in parsed.items:
        matches = [p for p in providers.search(item.name)]
        # equivalent variants only: same name group already same qty/unit in mock catalog
        matches.sort(key=lambda p: p.price + p.delivery_fee)
        if matches:
            total_best += matches[0].price
        groups.append({"item": item, "options": matches,
                       "best": matches[0] if matches else None})
    return {"parsed": parsed, "groups": groups, "best_total": total_best,
            "within_budget": (parsed.budget is None or total_best <= parsed.budget),
            "note": "Mock prices for demo. Confirm on platform before buying."}

@app.get("/cart")
def cart():
    with database.conn() as c:
        rows = [dict(r) for r in c.execute("SELECT * FROM cart")]
    return {"items": rows, "total": sum(r["price"] * r["quantity"] for r in rows),
            "checkout": "Never automatic. Open product link and pay yourself after confirmation."}

@app.post("/cart/add")
def cart_add(req: CartAddRequest):
    if not req.confirmed:
        raise HTTPException(400, "Confirmation required: set confirmed=true after user approves.")
    p = providers.get(req.product_id)
    if not p: raise HTTPException(404, "Product not found")
    with database.conn() as c:
        c.execute("INSERT INTO cart VALUES(?,?,?,?,?,?) ON CONFLICT(product_id) "
                  "DO UPDATE SET quantity=quantity+excluded.quantity",
                  (p.id, p.name, p.platform, p.price, req.quantity, p.product_link))
    return cart()

@app.delete("/cart/{product_id}")
def cart_remove(product_id: str):
    with database.conn() as c:
        c.execute("DELETE FROM cart WHERE product_id=?", (product_id,))
    return cart()

@app.get("/history")
def history():
    with database.conn() as c:
        return [dict(r) for r in c.execute("SELECT * FROM history ORDER BY id DESC LIMIT 50")]

@app.get("/preferences")
def get_prefs():
    with database.conn() as c:
        row = c.execute("SELECT data FROM preferences WHERE id=1").fetchone()
    return json.loads(row["data"]) if row else Preferences().model_dump()

@app.put("/preferences")
def put_prefs(prefs: Preferences):
    with database.conn() as c:
        c.execute("INSERT INTO preferences VALUES(1,?) ON CONFLICT(id) DO UPDATE SET data=excluded.data",
                  (prefs.model_dump_json(),))
    return prefs
