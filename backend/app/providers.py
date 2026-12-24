"""Provider adapters. MVP = MOCK data only.
No scraping, no login bypass, no fake 'real' prices: every product is_mock=True.
Real integration later only via official/authorized APIs. Link = platform search fallback."""
from .models import Product

LINKS = {
    "Zepto": "https://www.zeptonow.com/search?query={q}",
    "Blinkit": "https://blinkit.com/s/?q={q}",
    "BigBasket": "https://www.bigbasket.com/ps/?q={q}",
}
# name, brand, category, qty, unit, {platform: (price, delivery_fee, minutes)}
CATALOG = [
    ("Milk", "Amul", "dairy", 1, "litre", {"Zepto": (66, 25, 12), "Blinkit": (68, 25, 15), "BigBasket": (64, 40, 120)}),
    ("Eggs", "FarmFresh", "dairy", 12, "pieces", {"Zepto": (84, 25, 12), "Blinkit": (79, 25, 15), "BigBasket": (90, 40, 120)}),
    ("Bread", "Britannia", "bakery", 400, "g", {"Zepto": (45, 25, 12), "Blinkit": (42, 25, 15), "BigBasket": (45, 40, 120)}),
    ("Rice", "Daawat", "staples", 5, "kg", {"Zepto": (349, 25, 12), "Blinkit": (365, 25, 15), "BigBasket": (329, 40, 120)}),
    ("Cooking Oil", "Fortune", "staples", 1, "litre", {"Zepto": (145, 25, 12), "Blinkit": (149, 25, 15), "BigBasket": (139, 40, 120)}),
    ("Sugar", "Madhur", "staples", 1, "kg", {"Zepto": (48, 25, 12), "Blinkit": (50, 25, 15), "BigBasket": (46, 40, 120)}),
    ("Atta", "Aashirvaad", "staples", 5, "kg", {"Zepto": (245, 25, 12), "Blinkit": (239, 25, 15), "BigBasket": (235, 40, 120)}),
    ("Tomato", "Fresh", "vegetables", 1, "kg", {"Zepto": (38, 25, 12), "Blinkit": (42, 25, 15), "BigBasket": (35, 40, 120)}),
    ("Onion", "Fresh", "vegetables", 1, "kg", {"Zepto": (42, 25, 12), "Blinkit": (40, 25, 15), "BigBasket": (44, 40, 120)}),
    ("Curd", "Amul", "dairy", 400, "g", {"Zepto": (35, 25, 12), "Blinkit": (35, 25, 15), "BigBasket": (33, 40, 120)}),
]

def all_products() -> list[Product]:
    out = []
    for name, brand, cat, qty, unit, platforms in CATALOG:
        for platform, (price, fee, mins) in platforms.items():
            out.append(Product(
                id=f"{platform.lower()}-{name.lower().replace(' ', '-')}",
                name=name, brand=brand, category=cat, quantity=qty, unit=unit,
                price=price, platform=platform, delivery_fee=fee,
                delivery_minutes=mins,
                product_link=LINKS[platform].format(q=name.replace(" ", "+")),
                is_mock=True))
    return out

def search(query: str) -> list[Product]:
    q = query.lower()
    return [p for p in all_products() if q in p.name.lower() or q in p.category]

def get(product_id: str):
    return next((p for p in all_products() if p.id == product_id), None)
