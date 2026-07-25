import streamlit as st
import json
import os

# Path ke data hasil scraping
DATA_PATH = "data/books.json"

st.set_page_config(page_title="Book Search (Scraped via Scrapy)", layout="wide")
st.title("📚 Book Search (Scraped via Scrapy)")

# Load data JSON
if os.path.exists(DATA_PATH):
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
else:
    st.warning("Data belum tersedia. Jalankan crawler terlebih dahulu.")
    st.stop()

# Input Pencarian
query = st.text_input("Cari...", "")

# Filter data berdasarkan Judul Buku
if query:
    filtered = [item for item in data if item.get("title") and query.lower() in item["title"].lower()]
else:
    filtered = data

st.markdown(f"### ✨ Ditemukan {len(filtered)} hasil")

# Tampilkan Hasil Search
for item in filtered:
    title = item.get("title", "No Title")
    price = item.get("price", "N/A")
    rating = item.get("rating", "N/A")
    availability = item.get("availability", "N/A")
    link = item.get("link", "#")

    st.markdown(f"### [{title}]({link})")
    st.markdown(f"**Price:** {price} | **Rating:** {rating} | **Availability:** {availability}")
    st.markdown("---")