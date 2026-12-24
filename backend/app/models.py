from pydantic import BaseModel, Field
from typing import Optional

class ParseRequest(BaseModel):
    text: str

class ParsedItem(BaseModel):
    name: str
    quantity: float = 1
    unit: str = "pack"

class ParsedRequest(BaseModel):
    items: list[ParsedItem]
    budget: Optional[float] = None
    language: str = "english"
    clarification: Optional[str] = None

class Product(BaseModel):
    id: str
    name: str
    brand: str
    category: str
    quantity: float
    unit: str
    price: float
    platform: str
    available: bool = True
    delivery_fee: float = 0
    delivery_minutes: Optional[int] = None
    image_url: Optional[str] = None
    product_link: str
    is_mock: bool = True  # MVP mock data, NOT a real live price

class CartAddRequest(BaseModel):
    product_id: str
    quantity: int = Field(default=1, ge=1, le=20)
    confirmed: bool = False  # user must confirm; never auto-add/checkout

class CartItem(BaseModel):
    product_id: str
    name: str
    platform: str
    price: float
    quantity: int
    product_link: str
    is_mock: bool = True

class Preferences(BaseModel):
    preferred_brands: list[str] = []
    budget: Optional[float] = None
    language: str = "english"
