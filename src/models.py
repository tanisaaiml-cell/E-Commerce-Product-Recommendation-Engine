from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class Product:
    product_id: str
    name: str
    category: str
    brand: str
    price: float
    rating: float
    tags: List[str]


@dataclass
class User:
    user_id: str
    name: str
    purchases: List[str] = field(default_factory=list)
    search_history: List[str] = field(default_factory=list)
    cart_items: List[str] = field(default_factory=list)
    ratings: Dict[str, float] = field(default_factory=dict)
