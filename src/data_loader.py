import csv
from typing import Dict
from src.models import Product, User


def split_pipe(value: str):
    if not value:
        return []
    return [item.strip() for item in value.split('|') if item.strip()]


def parse_ratings(value: str):
    ratings = {}
    if not value:
        return ratings
    for pair in value.split('|'):
        if ':' in pair:
            pid, score = pair.split(':', 1)
            ratings[pid.strip()] = float(score)
    return ratings


def load_products(path: str) -> Dict[str, Product]:
    products = {}
    with open(path, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            product = Product(
                product_id=row['product_id'],
                name=row['name'],
                category=row['category'],
                brand=row['brand'],
                price=float(row['price']),
                rating=float(row['rating']),
                tags=row['tags'].lower().split()
            )
            products[product.product_id] = product
    return products


def load_users(path: str) -> Dict[str, User]:
    users = {}
    with open(path, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            user = User(
                user_id=row['user_id'],
                name=row['name'],
                purchases=split_pipe(row['purchases']),
                search_history=split_pipe(row['search_history']),
                cart_items=split_pipe(row['cart_items']),
                ratings=parse_ratings(row['ratings'])
            )
            users[user.user_id] = user
    return users
