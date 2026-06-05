# E-Commerce Product Recommendation Engine

A beginner-friendly, GitHub-ready DSA project that recommends products to users based on purchase history, search history, cart items, product categories, ratings, and tag similarity.

## Problem Statement

Online shopping platforms contain thousands or millions of products. A user may not know what to buy next. A recommendation engine solves this problem by ranking relevant products and showing the most useful items first.

## DSA Concepts Used

- HashMap / Dictionary: store products and users using IDs
- Arrays / Lists: store products, purchases, cart items, search terms
- Sorting: rank products by rating, category, and score
- Priority Queue / Heap: extract top N recommendations efficiently
- Set: calculate tag overlap and Jaccard similarity
- Greedy Ranking: assign scores and select the best products first

## Workflow

```text
Product Data + User Data
        ↓
HashMap Storage
        ↓
Purchase/Search/Cart Analysis
        ↓
Similarity Score Calculation
        ↓
Ranking using Sorting + Heap
        ↓
Top N Recommended Products
```

## Features

- Product dataset creation
- User interaction dataset creation
- Personalized recommendations
- Similar product recommendations
- Category-wise top products
- Search-history and cart-based recommendation
- Priority queue based top N selection
- CLI menu
- Streamlit UI dashboard
- Recommendation report generation

## Folder Structure

```text
E-Commerce-Product-Recommendation-Engine/
├── data/
│   ├── products.csv
│   └── users.csv
├── src/
│   ├── data_loader.py
│   ├── models.py
│   ├── recommender.py
│   └── report.py
├── outputs/
├── images/
├── docs/
├── app.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### Windows

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Mac / Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

## Run Streamlit UI

```bash
streamlit run app.py
```

## Sample CLI Output

```text
Top Recommended Products
1. Database Systems Book | Books | ₹799 | Rating 4.4 | Score 3.25 | similar to Data Structures Book
2. Bluetooth Headphones | Electronics | ₹3499 | Rating 4.6 | Score 2.61 | related to cart item Bluetooth Headphones
3. Machine Learning Book | Books | ₹1199 | Rating 4.6 | Score 2.44 | matches search history
```

## Algorithm Explanation

1. Store products in a dictionary using product_id.
2. Store users in a dictionary using user_id.
3. For each product purchased by the user, compare it with other products.
4. Calculate similarity using category match, brand match, tag overlap, and rating.
5. Add extra score if product tags match search history.
6. Add extra score if product is related to cart items.
7. Remove already purchased products.
8. Push candidate products into a heap.
9. Pop top N products from the heap.
10. Display final recommendations.

## Screenshots to Add

Save these inside the `images/` folder:

- Project folder screenshot
- Product dataset screenshot
- User dataset screenshot
- CLI menu screenshot
- Personalized recommendation output
- Similar products output
- Streamlit dashboard screenshot
- Generated report screenshot
- GitHub repository preview

## Learning Outcomes

After completing this project, you will understand:

- How recommendation systems work at a basic level
- How DSA is used in real e-commerce platforms
- How to use dictionaries, lists, sets, sorting, and heaps
- How to build CLI and UI-based projects
- How to document and upload a proof-of-work project on GitHub

## GitHub Tags

`python` `dsa` `recommendation-engine` `ecommerce` `priority-queue` `hashmap` `sorting` `streamlit` `software-development`
