from datetime import datetime
from typing import List, Tuple
from src.models import Product, User


def generate_report(user: User, recommendations: List[Tuple[float, Product, str]], output_path: str):
    with open(output_path, 'w', encoding='utf-8') as file:
        file.write('E-Commerce Product Recommendation Report\n')
        file.write('=' * 48 + '\n')
        file.write(f'Generated on: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}\n')
        file.write(f'User: {user.name} ({user.user_id})\n')
        file.write(f'Purchases: {", ".join(user.purchases)}\n')
        file.write(f'Search History: {", ".join(user.search_history)}\n')
        file.write(f'Cart Items: {", ".join(user.cart_items)}\n\n')
        file.write('Top Recommendations:\n')
        for index, (score, product, reason) in enumerate(recommendations, start=1):
            file.write(f'{index}. {product.name} | {product.category} | ₹{product.price} | Rating {product.rating} | Score {score} | Reason: {reason}\n')
