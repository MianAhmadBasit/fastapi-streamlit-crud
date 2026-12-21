# frontend.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000/products"  # Ensure this matches the backend URL

st.set_page_config(layout="wide")
st.title("📦 Product Inventory Management (CRUD)")

# Sidebar for global actions / Refreshing data
if st.sidebar.button("🔄 Refresh Data"):
    st.rerun()

# Layout layout: Left side for viewing data, Right side for operations
col_view, col_ops = st.columns([3, 2])

# ==========================================
# READ Operation (Always display current data)
# ==========================================
with col_view:
    st.header("📊 Current Inventory")
    try:
        response = requests.get(BASE_URL)
        if response.status_code == 200:
            products_db = response.json()
            if products_db:
                # Formatting dictionary for clean UI viewing
                for p_id, details in products_db.items():
                    with st.container(border=True):
                        st.subheader(f"ID: {p_id} — {details['name']}")
                        st.write(f"**Category:** {details['category']} | **Price:** ${details['price']} | **Stock:** {details['stock']}")
            else:
                st.info("Inventory is empty.")
        else:
            st.error("Failed to fetch inventory from backend.")
    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to backend server. Make sure FastAPI is running on port 8000.")

# ==========================================
# CREATE, UPDATE, DELETE Operations
# ==========================================
with col_ops:
    operation = st.selectbox("Choose Action", ["Create Product", "Update Product", "Delete Product"])

    # --- CREATE FORM ---
    if operation == "Create Product":
        st.subheader("➕ Add New Product")
        c_id = st.number_input("New Product ID", min_value=1, step=1, key="c_id")
        c_name = st.text_input("Product Name", key="c_name")
        c_cat = st.text_input("Category", key="c_cat")
        c_price = st.number_input("Price ($)", min_value=0.0, step=1.0, key="c_price")
        c_stock = st.number_input("Stock Count", min_value=0, step=1, key="c_stock")
        
        if st.button("Submit Product"):
            payload = {"name": c_name, "category": c_cat, "price": c_price, "stock": c_stock}
            res = requests.post(f"{BASE_URL}/{c_id}", json=payload)
            if res.status_code == 201:
                st.success(f"Product {c_id} added successfully!")
                st.rerun()
            else:
                st.error(res.json().get("detail", "Error creating product"))

    # --- UPDATE FORM ---
    elif operation == "Update Product":
        st.subheader("📝 Update Existing Product")
        u_id = st.number_input("Product ID to Update", min_value=1, step=1, key="u_id")
        u_name = st.text_input("Updated Name", key="u_name")
        u_cat = st.text_input("Updated Category", key="u_cat")
        u_price = st.number_input("Updated Price ($)", min_value=0.0, step=1.0, key="u_price")
        u_stock = st.number_input("Updated Stock Count", min_value=0, step=1, key="u_stock")
        
        if st.button("Save Changes"):
            payload = {"name": u_name, "category": u_cat, "price": u_price, "stock": u_stock}
            res = requests.put(f"{BASE_URL}/{u_id}", json=payload)
            if res.status_code == 200:
                st.success(f"Product {u_id} updated successfully!")
                st.rerun()
            else:
                st.error(res.json().get("detail", "Error updating product"))

    # --- DELETE FORM ---
    elif operation == "Delete Product":
        st.subheader("❌ Remove a Product")
        d_id = st.number_input("Product ID to Delete", min_value=1, step=1, key="d_id")
        
        if st.button("Delete Permanently", type="primary"):
            res = requests.delete(f"{BASE_URL}/{d_id}")
            if res.status_code == 200:
                st.success(f"Product {d_id} successfully deleted.")
                st.rerun()
            else:
                st.error(res.json().get("detail", "Error deleting product"))

# pip install fastapi uvicorn streamlit requests
# python -m streamlit run .\front.py
# python -m uvicorn backend:app --reload --port 8000
