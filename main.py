from src.data_loader import load_products, load_users
from src.recommender import RecommendationEngine
from src.report import generate_report

PRODUCT_PATH = 'data/products.csv'
USER_PATH = 'data/users.csv'


def show_products(products):
    print('\nAvailable Products')
    print('-' * 90)
    for product in products.values():
        print(f'{product.product_id:<6} {product.name:<30} {product.category:<12} ₹{product.price:<8} Rating: {product.rating}')


def show_users(users):
    print('\nAvailable Users')
    print('-' * 60)
    for user in users.values():
        print(f'{user.user_id:<5} {user.name:<12} Purchases: {", ".join(user.purchases)}')


def print_recommendations(recommendations):
    if not recommendations:
        print('No recommendations found.')
        return
    print('\nTop Recommended Products')
    print('-' * 110)
    for rank, (score, product, reason) in enumerate(recommendations, start=1):
        print(f'{rank}. {product.name:<30} | {product.category:<12} | ₹{product.price:<7} | Rating {product.rating} | Score {score:<6} | {reason}')


def main():
    products = load_products(PRODUCT_PATH)
    users = load_users(USER_PATH)
    engine = RecommendationEngine(products, users)

    while True:
        print('\n========== E-Commerce Product Recommendation Engine ==========')
        print('1. Show all products')
        print('2. Show users')
        print('3. Recommend products for user')
        print('4. Show similar products')
        print('5. Show top products by category')
        print('6. Add user activity and compare recommendations')
        print('7. Generate recommendation report')
        print('0. Exit')

        choice = input('Enter your choice: ').strip()

        if choice == '1':
            show_products(products)

        elif choice == '2':
            show_users(users)

        elif choice == '3':
            user_id = input('Enter user id, example U1: ').strip().upper()
            top_n = int(input('How many recommendations? '))
            print_recommendations(engine.recommend_for_user(user_id, top_n))

        elif choice == '4':
            product_id = input('Enter product id, example P301: ').strip().upper()
            similar = engine.get_similar_products(product_id)
            print('\nSimilar Products')
            print('-' * 80)
            for score, product in similar:
                print(f'{product.product_id} | {product.name:<30} | {product.category:<12} | Score: {score}')

        elif choice == '5':
            category = input('Enter category, example Electronics/Fashion/Books: ').strip().title()
            top_products = engine.top_products_by_category(category)
            print(f'\nTop Products in {category}')
            print('-' * 80)
            for product in top_products:
                print(f'{product.product_id} | {product.name:<30} | ₹{product.price:<8} | Rating {product.rating}')

        elif choice == '6':
            user_id = input('Enter user id, example U1: ').strip().upper()
            print('\nBefore activity:')
            print_recommendations(engine.recommend_for_user(user_id, 5))
            search_term = input('\nEnter new search term, example headphones: ').strip().lower()
            cart_product_id = input('Enter product id to add to cart, example P103: ').strip().upper()
            engine.add_user_activity(user_id, search_term, cart_product_id)
            print('\nAfter activity:')
            print_recommendations(engine.recommend_for_user(user_id, 5))

        elif choice == '7':
            user_id = input('Enter user id, example U1: ').strip().upper()
            recommendations = engine.recommend_for_user(user_id, 5)
            output_path = f'outputs/recommendation_report_{user_id}.txt'
            generate_report(users[user_id], recommendations, output_path)
            print(f'Report generated successfully: {output_path}')

        elif choice == '0':
            print('Thank you! Project closed.')
            break

        else:
            print('Invalid choice. Please try again.')


if __name__ == '__main__':
    main()
