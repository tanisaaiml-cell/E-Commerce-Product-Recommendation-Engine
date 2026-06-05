# Interview Preparation

## 1. Explain your project.

This project is an E-Commerce Product Recommendation Engine. It recommends products to users by analyzing purchase history, search history, cart items, product ratings, categories, and tags. I used HashMap for fast data access, lists for storing user activities, sets for tag matching, sorting for ranking, and priority queue for extracting top recommendations. It also has a CLI and Streamlit UI dashboard.

## 2. What problem does it solve?

It solves the product discovery problem. In e-commerce, users may not know which product to buy. Recommendation systems help users find relevant products quickly.

## 3. Which DSA concepts did you use?

I used HashMap, Array/List, Set, Sorting, Priority Queue/Heap, and similarity scoring.

## 4. Why did you use HashMap?

HashMap allows fast access to products and users using product_id and user_id. Average lookup time is O(1).

## 5. Why did you use heap?

Heap is used to efficiently find the top N products based on recommendation score.

## 6. What is similarity scoring?

Similarity scoring is a method to calculate how related two products are based on category, brand, tags, and rating.

## 7. How do you avoid recommending purchased products?

I store purchased product IDs in a set and skip those products while generating recommendations.

## 8. What is the time complexity?

For one user, if there are P products and K purchased/cart products, the similarity comparison is roughly O(K × P). Heap insertion is O(P log P).

## 9. How can this project be improved?

It can be improved by adding collaborative filtering, real database storage, login system, API backend, graph-based recommendations, and ML-based ranking.

## 10. HR explanation

This project shows that I can connect DSA concepts with real-world software. It proves that I understand data storage, ranking, recommendation logic, UI building, documentation, and GitHub workflow.
