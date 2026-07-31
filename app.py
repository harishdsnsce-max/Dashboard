import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from database import get_sales_data, add_record, delete_record
import os
from database import create_database

# Auto-create DB if not exists
if not os.path.exists('sales.db'):
    create_database()

# Page config
st.set_page_config(page_title="Sales Dashboard", layout="wide", page_icon="📊")

st.title("📊 Sales Dashboard Analysis")
st.markdown("---")

# Load data from SQLite
df = get_sales_data()

# Sidebar filters
st.sidebar.header("🔍 Filters")
selected_region = st.sidebar.multiselect("Region", df['region'].unique(), default=df['region'].unique())
selected_product = st.sidebar.multiselect("Product", df['product'].unique(), default=df['product'].unique())

filtered_df = df[(df['region'].isin(selected_region)) & (df['product'].isin(selected_product))]

# KPI Cards
total_revenue = filtered_df['revenue'].sum()
total_units = filtered_df['units_sold'].sum()
total_target = filtered_df['target'].sum()
achievement = round((total_revenue / total_target) * 100, 1)

col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 Total Revenue", f"₹{total_revenue:,}")
col2.metric("📦 Units Sold", f"{total_units:,}")
col3.metric("🎯 Target", f"₹{total_target:,}")
col4.metric("✅ Achievement", f"{achievement}%")

st.markdown("---")

# Charts Row 1
col1, col2 = st.columns(2)

with col1:
    st.subheader("Revenue by Region")
    region_df = filtered_df.groupby('region')['revenue'].sum().reset_index()
    fig1 = px.bar(region_df, x='region', y='revenue', color='region', text_auto=True)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("Revenue by Product")
    product_df = filtered_df.groupby('product')['revenue'].sum().reset_index()
    fig2 = px.pie(product_df, names='product', values='revenue', hole=0.4)
    st.plotly_chart(fig2, use_container_width=True)

# Charts Row 2
col1, col2 = st.columns(2)

with col1:
    st.subheader("Monthly Revenue Trend")
    month_order = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    monthly_df = filtered_df.groupby('month')['revenue'].sum().reindex(month_order).reset_index()
    fig3 = px.line(monthly_df, x='month', y='revenue', markers=True)
    st.plotly_chart(fig3, use_container_width=True)

with col2:
    st.subheader("Sales Rep Performance")
    rep_df = filtered_df.groupby('sales_rep')['revenue'].sum().reset_index().sort_values('revenue', ascending=True)
    fig4 = px.bar(rep_df, x='revenue', y='sales_rep', orientation='h', color='revenue')
    st.plotly_chart(fig4, use_container_width=True)

# Revenue vs Target
st.subheader("📈 Revenue vs Target by Region")
compare_df = filtered_df.groupby('region')[['revenue', 'target']].sum().reset_index()
fig5 = go.Figure()
fig5.add_trace(go.Bar(name='Revenue', x=compare_df['region'], y=compare_df['revenue']))
fig5.add_trace(go.Bar(name='Target', x=compare_df['region'], y=compare_df['target']))
fig5.update_layout(barmode='group')
st.plotly_chart(fig5, use_container_width=True)

st.markdown("---")

# Add New Record
st.subheader("➕ Add New Sales Record")
with st.expander("Add Record"):
    c1, c2, c3 = st.columns(3)
    with c1:
        new_month = st.selectbox("Month", ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
        new_region = st.selectbox("Region", ['North','South','East','West'])
    with c2:
        new_product = st.selectbox("Product", ['Product A','Product B','Product C'])
        new_rep = st.selectbox("Sales Rep", ['Arun','Priya','Karthik','Meena','Raj'])
    with c3:
        new_revenue = st.number_input("Revenue", min_value=0, value=100000)
        new_units = st.number_input("Units Sold", min_value=0, value=100)
        new_target = st.number_input("Target", min_value=0, value=120000)

    if st.button("➕ Add Record"):
        add_record(new_month, new_region, new_product, new_rep, new_revenue, new_units, new_target)
        st.success("✅ Record added! Refresh to see updates.")

st.markdown("---")

# Delete Record
st.subheader("🗑️ Delete a Record")
with st.expander("Delete Record"):
    record_id = st.number_input("Enter Record ID to Delete", min_value=1, step=1)
    if st.button("🗑️ Delete Record"):
        delete_record(record_id)
        st.warning(f"⚠️ Record ID {record_id} deleted! Refresh to see updates.")

st.markdown("---")

# Raw Data Table
st.subheader("📋 Raw Data")
st.dataframe(filtered_df, use_container_width=True)