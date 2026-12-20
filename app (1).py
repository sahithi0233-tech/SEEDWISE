
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="SEEDWISE",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 SEEDWISE")
st.caption("SEED QUALITY & OPERATIONS INTELLIGENCE PLATFORM")

# Sidebar navigation

st.sidebar.title("SEEDWISE NAVIGATION")

page = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "Seed Lot Management",
        "Laboratory Management",
        "Quality Assessment",
        "Storage Monitoring",
        "Analytics"
    ]
)

# Dashboard

if page == "Dashboard":

    st.header("Executive Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Seed Lots", "301")
    col2.metric("Crop Categories", "3")
    col3.metric("Laboratory Records", "1")
    col4.metric("Registered New Lots", "1")

    st.divider()

    st.subheader("Platform Overview")

    st.write("""
    Welcome to SEEDWISE.

    This platform demonstrates an integrated seed quality
    and operations management workflow for:

    - Maize
    - Groundnut
    - Soybean

    Explore the navigation menu to access different modules.
    """)

elif page == "Seed Lot Management":

    st.header("Seed Lot Management")
    st.info("Seed lot registration module will be connected here.")

elif page == "Laboratory Management":

    st.header("Laboratory Management")
    st.info("Laboratory test-entry module will be connected here.")

elif page == "Quality Assessment":

    st.header("Quality Assessment")
    st.info("Crop-specific quality assessment module will be connected here.")

elif page == "Storage Monitoring":

    st.header("Storage Monitoring")
    st.info("Storage risk monitoring module will be connected here.")

elif page == "Analytics":

    st.header("Seed Quality Analytics")
    st.info("Interactive analytics module will be connected here.")

print("SEEDWISE APPLICATION FILE CREATED!")
