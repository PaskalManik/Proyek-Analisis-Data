import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

st.set_page_config(
    page_title="E-Commerce Insights Pro",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background-color: #f8f9fa;
    }
    
    [data-testid="stMetricValue"] {
        font-size: 28px;
        color: #1a202c;
    }
    
    [data-testid="stMetricLabel"] {
        font-weight: 600;
        color: #4a5568;
    }

    .stMetric {
        background-color: rgba(255, 255, 255, 0.8);
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border: 1px solid #edf2f7;
    }
    
    .stMetric:hover {
        transform: translateY(-2px);
        transition: all 0.3s ease;
        box-shadow: 0 10px 15px rgba(0,0,0,0.1);
    }
    
    h1, h2, h3 {
        color: #1a202c;
        font-weight: 700 !important;
    }
    
    .sidebar-text {
        color: #718096;
        font-size: 0.9rem;
    }
    </style>
""", unsafe_allow_html=True)

sns.set_theme(style="whitegrid")

@st.cache_data
def load_data():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, 'main_data.csv')
    
    if not os.path.exists(file_path):
        st.error(f"File '{file_path}' tidak ditemukan.")
        st.stop()
        
    df = pd.read_csv(file_path)
    
    datetime_cols = [
        'order_purchase_timestamp', 'order_approved_at', 
        'order_delivered_carrier_date', 'order_delivered_customer_date', 
        'order_estimated_delivery_date'
    ]
    for col in datetime_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col])
            
    if 'category' not in df.columns:
        if 'product_category_name_english' in df.columns:
            df['category'] = df['product_category_name_english'].fillna(df.get('product_category_name', 'unknown')).fillna('unknown')
        else:
            df['category'] = df.get('product_category_name', 'unknown').fillna('unknown')
            
    return df

with st.spinner("Loading insights..."):
    main_df = load_data()

with st.sidebar:
    st.title("Insights Pro")
    st.divider()
    
    min_date = main_df["order_purchase_timestamp"].min()
    max_date = main_df["order_purchase_timestamp"].max()
    
    try:
        date_range = st.date_input(
            "Select Date Range",
            value=[min_date, max_date],
            min_value=min_date,
            max_value=max_date
        )
        if len(date_range) == 2:
            start_date, end_date = date_range
        else:
            start_date = end_date = date_range[0]
    except Exception:
        start_date, end_date = min_date, max_date
    
    st.divider()
    menu = st.radio("Navigation", ["🏠 Overview", "📦 Product Performance", "📍 Geography", "🚚 Logistics & Satisfaction"])

filtered_df = main_df[
    (main_df["order_purchase_timestamp"] >= pd.to_datetime(start_date)) & 
    (main_df["order_purchase_timestamp"] <= pd.to_datetime(end_date))
]


if filtered_df.empty:
    st.warning("Tidak ada data dalam rentang tanggal ini. Silakan pilih rentang tanggal lain.")
else:
    if menu == "🏠 Overview":
        st.title("🏠 Executive Overview")
        col1, col2, col3, col4 = st.columns(4)
        
        col1.metric("Total Orders", f"{filtered_df['order_id'].nunique():,}")
        col2.metric("Total Revenue", f"{filtered_df['payment_value'].sum():,.0f}")
        col3.metric("Avg Review Score", f"{filtered_df['review_score'].mean():.2f} ⭐")
        col4.metric("Active Customers", f"{filtered_df['customer_unique_id'].nunique():,}")
        
        st.divider()
        st.subheader("📈 Revenue & Order Trends")
        
        # Fixed 'M' to 'ME' for Pandas 2.2+ compatibility
        trend_df = filtered_df.resample('ME', on='order_purchase_timestamp').agg({
            'order_id': 'nunique',
            'payment_value': 'sum'
        }).reset_index()
        
        if not trend_df.empty:
            fig, ax = plt.subplots(figsize=(12, 5))
            sns.lineplot(data=trend_df, x='order_purchase_timestamp', y='payment_value', marker='o', color='#3182ce', ax=ax)
            ax.fill_between(trend_df['order_purchase_timestamp'], trend_df['payment_value'], color='#3182ce', alpha=0.1)
            ax.set_title('Monthly Revenue Evolution', fontsize=14, fontweight='bold')
            ax.set_xlabel('Month')
            ax.set_ylabel('Revenue (R$)')
            st.pyplot(fig)

    elif menu == "📦 Product Performance":
        st.title("📦 Product & Category Insights")
        cat_df = filtered_df.groupby('category').agg({
            'order_id': 'nunique',
            'payment_value': 'sum'
        }).sort_values('payment_value', ascending=False).head(10).reset_index()
        
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Top 10 Categories by Revenue")
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.barplot(data=cat_df, x='payment_value', y='category', palette='Blues_d', ax=ax)
            ax.set_xlabel('Revenue (R$)')
            ax.set_ylabel('Category')
            st.pyplot(fig)
            
        with col2:
            st.subheader("Sales Volume Distribution")
            fig, ax = plt.subplots(figsize=(8, 8))
            ax.pie(cat_df['order_id'], labels=cat_df['category'], autopct='%1.1f%%', colors=sns.color_palette('RdBu', 10), startangle=140)
            ax.set_title('Sales Volume by Category')
            st.pyplot(fig)

    elif menu == "📍 Geography":
        st.title("📍 Geographic Analysis")
        state_df = filtered_df.groupby('customer_state').agg({
            'customer_id': 'nunique',
            'payment_value': 'sum'
        }).sort_values('payment_value', ascending=False).head(10).reset_index()
        
        col1, col2 = st.columns([1, 2])
        with col1:
            st.subheader("Top 10 States")
            st.dataframe(state_df.rename(columns={'customer_state': 'State', 'customer_id': 'Customers', 'payment_value': 'Revenue'}), hide_index=True)
            
        with col2:
            st.subheader("Revenue by State")
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.barplot(data=state_df, x='payment_value', y='customer_state', palette='viridis', ax=ax)
            ax.set_xlabel('Revenue (R$)')
            ax.set_ylabel('State')
            st.pyplot(fig)

    elif menu == "🚚 Logistics & Satisfaction":
        st.title("🚚 Delivery & Customer Sentiment")
        filtered_df['delivery_time'] = (filtered_df['order_delivered_customer_date'] - filtered_df['order_purchase_timestamp']).dt.days
        
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Delivery Time vs Review Score")
            bins = [0, 5, 10, 15, 20, 30, 50, 100]
            labels = ['0-5', '6-10', '11-15', '16-20', '21-30', '31-50', '50+']
            filtered_df['delivery_bin'] = pd.cut(filtered_df['delivery_time'], bins=bins, labels=labels)
            log_df = filtered_df.groupby('delivery_bin', observed=False)['review_score'].mean().reset_index()
            
            fig, ax = plt.subplots(figsize=(10, 5))
            sns.lineplot(data=log_df, x='delivery_bin', y='review_score', marker='o', color='#e53e3e', ax=ax)
            ax.set_xlabel('Delivery Days')
            ax.set_ylabel('Avg Review Score')
            st.pyplot(fig)
            
        with col2:
            st.subheader("Review Score Distribution")
            score_df = filtered_df['review_score'].value_counts().sort_index().reset_index()
            fig, ax = plt.subplots(figsize=(10, 5))
            sns.barplot(data=score_df, x='review_score', y='count', palette='RdYlGn', ax=ax)
            ax.set_xlabel('Review Score')
            ax.set_ylabel('Count')
            st.pyplot(fig)

st.divider()
st.markdown("<div style='text-align: center; color: #718096; padding: 20px;'><p>© 2026 E-Commerce Insights Pro | Visualized with Seaborn</p></div>", unsafe_allow_html=True)