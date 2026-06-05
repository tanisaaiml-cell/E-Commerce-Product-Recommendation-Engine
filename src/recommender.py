import heapq
from collections import defaultdict
from typing import Dict, List, Tuple
from src.models import Product, User


class RecommendationEngine:
    def __init__(self, products: Dict[str, Product], users: Dict[str, User]):
        self.products = products                      # HashMap: product_id -> Product
        self.users = users                            # HashMap: user_id -> User
        self.category_map = self.build_category_map() # HashMap: category -> product_ids

    def build_category_map(self):
        category_map = defaultdict(list)
        for pid, product in self.products.items():
            category_map[product.category].append(pid)
        return dict(category_map)

    def jaccard_similarity(self, tags_a: List[str], tags_b: List[str]) -> float:
        set_a, set_b = set(tags_a), set(tags_b)
        if not set_a or not set_b:
            return 0.0
        return len(set_a.intersection(set_b)) / len(set_a.union(set_b))

    def product_similarity(self, product_a: Product, product_b: Product) -> float:
        score = 0.0

        # Same category products are more likely to be relevant.
        if product_a.category == product_b.category:
            score += 0.35

        # Same brand can be a small positive signal.
        if product_a.brand == product_b.brand:
            score += 0.10

        # Tag similarity captures keyword-level matching.
        score += 0.40 * self.jaccard_similarity(product_a.tags, product_b.tags)

        # Higher-rated products get a small boost.
        score += 0.15 * (product_b.rating / 5.0)
        return round(score, 4)

    def get_similar_products(self, product_id: str, top_n: int = 5) -> List[Tuple[float, Product]]:
        if product_id not in self.products:
            return []

        base_product = self.products[product_id]
        heap = []

        for pid, product in self.products.items():
            if pid == product_id:
                continue
            score = self.product_similarity(base_product, product)
            heapq.heappush(heap, (-score, pid))

        result = []
        for _ in range(min(top_n, len(heap))):
            score, pid = heapq.heappop(heap)
            result.append((-score, self.products[pid]))
        return result

    def recommend_for_user(self, user_id: str, top_n: int = 5) -> List[Tuple[float, Product, str]]:
        if user_id not in self.users:
            return []

        user = self.users[user_id]
        already_seen = set(user.purchases)
        user_keywords = set(word.lower() for phrase in user.search_history for word in phrase.split())
        candidate_scores = defaultdict(float)
        reasons = defaultdict(list)

        # 1. Purchase-history based similarity.
        for purchased_id in user.purchases:
            if purchased_id not in self.products:
                continue
            purchased_product = self.products[purchased_id]
            for pid, product in self.products.items():
                if pid in already_seen:
                    continue
                similarity = self.product_similarity(purchased_product, product)
                candidate_scores[pid] += similarity * 2.0
                if similarity > 0.25:
                    reasons[pid].append(f"similar to {purchased_product.name}")

        # 2. Search-history keyword matching.
        for pid, product in self.products.items():
            if pid in already_seen:
                continue
            tag_match = len(user_keywords.intersection(set(product.tags)))
            if tag_match > 0:
                candidate_scores[pid] += tag_match * 0.45
                reasons[pid].append("matches search history")

        # 3. Cart-based similarity signal.
        for cart_id in user.cart_items:
            if cart_id not in self.products:
                continue
            cart_product = self.products[cart_id]
            for pid, product in self.products.items():
                if pid in already_seen:
                    continue
                similarity = self.product_similarity(cart_product, product)
                candidate_scores[pid] += similarity * 1.5
                if similarity > 0.25:
                    reasons[pid].append(f"related to cart item {cart_product.name}")

        # 4. Rating boost.
        for pid, product in self.products.items():
            if pid in already_seen:
                continue
            candidate_scores[pid] += product.rating * 0.12

        # Priority queue / heap for top N products.
        heap = []
        for pid, score in candidate_scores.items():
            heapq.heappush(heap, (-score, pid))

        recommendations = []
        for _ in range(min(top_n, len(heap))):
            score, pid = heapq.heappop(heap)
            reason = ', '.join(sorted(set(reasons[pid]))) or 'high product rating'
            recommendations.append((round(-score, 4), self.products[pid], reason))

        return recommendations

    def top_products_by_category(self, category: str, top_n: int = 5):
        product_ids = self.category_map.get(category, [])
        products = [self.products[pid] for pid in product_ids]
        products.sort(key=lambda p: (p.rating, -p.price), reverse=True)
        return products[:top_n]

    def add_user_activity(self, user_id: str, search_term: str = '', cart_product_id: str = ''):
        if user_id not in self.users:
            return False
        if search_term:
            self.users[user_id].search_history.append(search_term)
        if cart_product_id and cart_product_id in self.products:
            self.users[user_id].cart_items.append(cart_product_id)
        return True
