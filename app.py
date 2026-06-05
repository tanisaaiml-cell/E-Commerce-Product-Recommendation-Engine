import pandas as pd
import plotly.express as px
import streamlit as st

from src.data_loader import load_products, load_users
from src.recommender import RecommendationEngine
from src.report import generate_report

PRODUCT_PATH = 'data/products.csv'
USER_PATH = 'data/users.csv'

st.set_page_config(
    page_title='E-Commerce Recommendation Engine',
    page_icon='🛒',
    layout='wide'
)

st.markdown('''
<style>
    .main {background: linear-gradient(135deg, #f8fbff 0%, #eef4ff 100%);}
    .hero {
        padding: 28px;
        border-radius: 24px;
        background: linear-gradient(135deg, #7c3aed, #4c1d95);;
        color: white;
        box-shadow: 0 18px 45px rgba(31, 41, 55, 0.22);
    }
    .hero h1 {font-size: 42px; margin-bottom: 8px;}
    .hero p {font-size: 18px; opacity: 0.92;}
    .metric-card {
        padding: 18px;
        border-radius: 18px;
        background: white;
        box-shadow: 0 10px 30px rgba(15, 23, 42, 0.08);
        border: 1px solid #e5e7eb;
    }
    .product-card {
        padding: 18px;
        border-radius: 18px;
        background: white;
        border: 1px solid #e5e7eb;
        box-shadow: 0 10px 30px rgba(15, 23, 42, 0.07);
        margin-bottom: 12px;
    }
    .score-pill {
        display: inline-block;
        padding: 5px 12px;
        border-radius: 999px;
        background: #dbeafe;
        color: #1d4ed8;
        font-weight: 700;
        margin-bottom: 6px;
    }
</style>
''', unsafe_allow_html=True)

products = load_products(PRODUCT_PATH)
users = load_users(USER_PATH)
engine = RecommendationEngine(products, users)
products_df = pd.read_csv(PRODUCT_PATH)
users_df = pd.read_csv(USER_PATH)

st.markdown('''
<div class="hero">
    <h1>🛒 E-Commerce Product Recommendation Engine</h1>
    <p>Discover personalized product recommendations, explore similar items, and gain insights from our interactive dashboard.</p>
</div>
''', unsafe_allow_html=True)

st.write('')

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f'<div class="metric-card"><h3>{len(products)}</h3><p>Total Products</p></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="metric-card"><h3>{len(users)}</h3><p>Total Users</p></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="metric-card"><h3>{products_df["category"].nunique()}</h3><p>Categories</p></div>', unsafe_allow_html=True)
with col4:
    st.markdown(f'<div class="metric-card"><h3>{round(products_df["rating"].mean(), 2)}</h3><p>Average Rating</p></div>', unsafe_allow_html=True)

st.write('')

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    '🎯 Personalized Recommendations',
    '🔎 Similar Products',
    '📦 Product Dataset',
    '📊 Analytics',
    '📝 Report'
])

with tab1:
    left, right = st.columns([1, 2])
    with left:
        selected_user = st.selectbox('Select User', list(users.keys()), format_func=lambda uid: f'{uid} - {users[uid].name}')
        top_n = st.slider('Number of recommendations', 3, 10, 5)
        user = users[selected_user]
        st.info(f'Purchases: {", ".join(user.purchases)}')
        st.info(f'Search History: {", ".join(user.search_history)}')
        st.info(f'Cart Items: {", ".join(user.cart_items)}')
    with right:
        st.subheader('Recommended Products')
        recommendations = engine.recommend_for_user(selected_user, top_n)
        for rank, (score, product, reason) in enumerate(recommendations, start=1):
            st.markdown(f'''
            <div class="product-card">
                <span class="score-pill">Rank #{rank} • Score {score}</span>
                <h3>{product.name}</h3>
                <p><b>Category:</b> {product.category} | <b>Brand:</b> {product.brand} | <b>Price:</b> ₹{product.price} | <b>Rating:</b> ⭐ {product.rating}</p>
                <p><b>Why recommended:</b> {reason}</p>
            </div>
            ''', unsafe_allow_html=True)

with tab2:
    selected_product = st.selectbox('Choose a product', list(products.keys()), format_func=lambda pid: f'{pid} - {products[pid].name}')
    similar = engine.get_similar_products(selected_product, 6)
    st.subheader(f'Similar to {products[selected_product].name}')
    for score, product in similar:
        st.markdown(f'''
        <div class="product-card">
            <span class="score-pill">Similarity {score}</span>
            <h3>{product.name}</h3>
            <p><b>Category:</b> {product.category} | <b>Brand:</b> {product.brand} | <b>Price:</b> ₹{product.price} | <b>Rating:</b> ⭐ {product.rating}</p>
        </div>
        ''', unsafe_allow_html=True)

with tab3:
    st.subheader('Product Dataset')
    st.dataframe(products_df, use_container_width=True)
    st.subheader('User Interaction Dataset')
    st.dataframe(users_df, use_container_width=True)

with tab4:
    col_a, col_b = st.columns(2)
    with col_a:
        fig = px.histogram(products_df, x='category', title='Products by Category')
        st.plotly_chart(fig, use_container_width=True)
    with col_b:
        fig2 = px.scatter(products_df, x='price', y='rating', color='category', hover_name='name', title='Price vs Rating')
        st.plotly_chart(fig2, use_container_width=True)

with tab5:
    report_user = st.selectbox('Select user for report', list(users.keys()), format_func=lambda uid: f'{uid} - {users[uid].name}', key='report_user')
    if st.button('Generate Report'):
        recs = engine.recommend_for_user(report_user, 5)
        output_path = f'outputs/recommendation_report_{report_user}.txt'
        generate_report(users[report_user], recs, output_path)
        st.success(f'Report generated: {output_path}')
        with open(output_path, 'r', encoding='utf-8') as file:
            st.text(file.read())
