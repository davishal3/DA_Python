import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title = "Superstore Dashboard", layout = "wide")

df = pd.read_csv(  r"C:\Users\Asus\Desktop\superstore_analytics\data\processed\superstore_clean.csv", parse_dates = ["Order Date", "Ship Date"])
df["order_month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()

st.title("Superstore Analytics Dashboard")

# Sidebar Filters
st.sidebar.header("Filters")
regions = sorted(df["Region"].dropna().unique())
categories = sorted(df["Category"].dropna().unique())

sel_regions = st.sidebar.multiselect("Region", regions, default=regions)
sel_categories = st.sidebar.multiselect("Category", categories, default=categories)

f = df[df["Region"].isin(sel_regions) & df["Category"].isin(sel_categories)].copy()

# KPIs
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Sales", f"{f['Sales'].sum():,.2f}")
c2.metric("Total Profit", f"{f['Profit'].sum():,.2f}")
c3.metric("Avg Discount", f"{(f['Discount'].mean()*100):.2f}%")
c4.metric("Return Rate", f"{(f['is_returned'].mean()*100):.2f}%")

st.divider()

# Monthly trend
monthly = f.groupby("order_month")[["Sales","Profit"]].sum().reset_index()
colA, colB = st.columns(2)

with colA:
    fig = px.line(monthly, x="order_month", y="Sales", title="Monthly Sales")
    st.plotly_chart(fig, use_container_width=True)

with colB:
    fig2 = px.line(monthly, x="order_month", y="Profit", title="Monthly Profit")
    st.plotly_chart(fig2, use_container_width=True)

# Category/Sub-Category breakdown
st.subheader("Category & Sub-Category Breakdown")

cat = f.groupby("Category")[["Sales","Profit"]].sum().reset_index()
sub = f.groupby("Sub-Category")[["Sales","Profit"]].sum().reset_index().sort_values("Profit")

colC, colD = st.columns(2)

with colC:
    fig3 = px.bar(cat, x="Category", y="Sales", title="Sales by Category")
    st.plotly_chart(fig3, use_container_width=True)

with colD:
    fig4 = px.bar(sub.tail(15), x="Sub-Category", y="Profit", title="Top 15 Sub-Categories by Profit")
    st.plotly_chart(fig4, use_container_width=True)

# Discount vs Profit
st.subheader("Discount Impact")
fig5 = px.scatter(f, x="Discount", y="Profit", title="Discount vs Profit", hover_data=["Category","Sub-Category","Region"])
st.plotly_chart(fig5, use_container_width=True)