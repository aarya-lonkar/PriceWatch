
import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(
    page_title="PriceWatch",
    page_icon="📚",
    layout="wide"
)

st.title("📚 PriceWatch Dashboard")
st.write("Track book prices and identify price drops.")

# Connect to database
conn = sqlite3.connect("prices.db")

df = pd.read_sql_query(
    "SELECT * FROM prices ORDER BY id",
    conn
)

conn.close()

if df.empty:
    st.warning("No price data found. Run database.py first.")

else:
    # Latest price of each book
    latest = df.groupby("title").tail(1)

    # Dashboard metrics
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Books", len(latest))
    col2.metric("Total Records", len(df))
    col3.metric("Average Price", f"£{latest['price'].mean():.2f}")

    st.divider()

    # Latest prices
    st.subheader("📖 Latest Book Prices")

    latest = latest.sort_values("title")

    st.dataframe(
        latest[["title", "price", "date"]],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Price history
    st.subheader("📈 Price History")

    selected_book = st.selectbox(
        "Select a book",
        sorted(df["title"].unique())
    )

    book_data = df[df["title"] == selected_book]

    st.line_chart(
        book_data.set_index("date")["price"]
    )

    st.divider()

    # Price drop alerts
    st.subheader("🔔 Price Drop Alerts")

    drops = []

    for title, group in df.groupby("title"):
        group = group.sort_values("id")

        if len(group) >= 2:
            old_price = group.iloc[-2]["price"]
            new_price = group.iloc[-1]["price"]

            if new_price < old_price:
                drops.append({
                    "Book": title,
                    "Previous Price": old_price,
                    "Current Price": new_price,
                    "Savings": round(old_price - new_price, 2)
                })

    if drops:
        st.success("Price drops detected!")

        st.dataframe(
            pd.DataFrame(drops),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No price drops detected yet.")
