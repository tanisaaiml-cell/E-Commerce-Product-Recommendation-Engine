# Project Explanation

## Simple Explanation

An E-Commerce Product Recommendation Engine is a system that suggests products a user may like. It checks what the user bought, searched, rated, and added to cart. Then it finds similar products and ranks them.

## Technical Explanation

This project stores products and users using HashMaps. It calculates product similarity using category, brand, rating, and tag overlap. Then it ranks all candidate products using a scoring formula. Finally, it uses a heap/priority queue to return the top N recommended products.

## Architecture Diagram

```text
Product Dataset        User Dataset
      |                    |
      v                    v
 Product HashMap       User HashMap
      |                    |
      +-------> Recommendation Engine <-------+
                    |                         |
           Similarity Calculation             |
                    |                         |
              Score Ranking                   |
                    |                         |
          Priority Queue / Heap               |
                    |
              Top N Products
```
