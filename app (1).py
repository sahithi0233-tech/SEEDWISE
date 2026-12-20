
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import date
import sqlite3
st.set_page_config(
    page_title="SEEDWISE 2.0",
    page_icon="🌱",
    layout="wide"
)

# --------------------------------
# SEEDWISE CONFIGURATION
# --------------------------------

CROPS = {
    "Maize": "Zea mays",
    "Groundnut": "Arachis hypogaea",
    "Soybean": "Glycine max"
}

st.title("🌱 SEEDWISE 2.0")
st.caption("SEED QUALITY & OPERATIONS INTELLIGENCE PLATFORM")
# --------------------------------

# --------------------------------
# SQLITE DATABASE INITIALIZATION
# --------------------------------

def initialize_database():

    connection = sqlite3.connect("seedwise.db")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS seed_lots (
            Lot_ID TEXT PRIMARY KEY,
            Crop TEXT NOT NULL,
            Germination_Percentage REAL,
            Physical_Purity_Percentage REAL,
            Moisture_Percentage REAL,
            Seed_Vigour_Index REAL,
            Storage_Months INTEGER,
            Temperature_C REAL,
            Relative_Humidity REAL
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS lab_records (
            Record_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Lot_ID TEXT NOT NULL,
            Test_Date TEXT,
            Germination_Percentage REAL,
            Physical_Purity_Percentage REAL,
            Moisture_Percentage REAL,
            Seed_Vigour_Index REAL,
            Lab_Notes TEXT,
            FOREIGN KEY (Lot_ID) REFERENCES seed_lots(Lot_ID)
        )
    """)

    connection.commit()
    connection.close()


initialize_database()


# --------------------------------
# DATABASE SAVE AND RETRIEVE
# --------------------------------

def save_seed_lot(record):

    connection = sqlite3.connect("seedwise.db")

    connection.execute("""
        INSERT OR REPLACE INTO seed_lots
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        record["Lot_ID"],
        record["Crop"],
        record["Germination_Percentage"],
        record["Physical_Purity_Percentage"],
        record["Moisture_Percentage"],
        record["Seed_Vigour_Index"],
        record["Storage_Months"],
        record["Temperature_C"],
        record["Relative_Humidity"]
    ))

    connection.commit()
    connection.close()


def load_seed_lots():

    connection = sqlite3.connect("seedwise.db")
    data = pd.read_sql_query("SELECT * FROM seed_lots", connection)
    connection.close()

    return data


def save_lab_record(record):

    connection = sqlite3.connect("seedwise.db")

    connection.execute("""
        INSERT INTO lab_records (
            Lot_ID, Test_Date, Germination_Percentage,
            Physical_Purity_Percentage, Moisture_Percentage,
            Seed_Vigour_Index, Lab_Notes
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        record["Lot_ID"],
        record["Test_Date"],
        record["Germination_Percentage"],
        record["Physical_Purity_Percentage"],
        record["Moisture_Percentage"],
        record["Seed_Vigour_Index"],
        record["Lab_Notes"]
    ))

    connection.commit()
    connection.close()


def load_lab_records():

    connection = sqlite3.connect("seedwise.db")
    data = pd.read_sql_query("SELECT * FROM lab_records", connection)
    connection.close()

    return data

# --------------------------------

def initialize_database():
    
# --------------------------------
# DATABASE SAVE AND RETRIEVE FUNCTIONS
# --------------------------------

def save_seed_lot(record):

    connection = sqlite3.connect("seedwise.db")

    connection.execute("""
        INSERT OR REPLACE INTO seed_lots
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        record["Lot_ID"],
        record["Crop"],
        record["Germination_Percentage"],
        record["Physical_Purity_Percentage"],
        record["Moisture_Percentage"],
        record["Seed_Vigour_Index"],
        record["Storage_Months"],
        record["Temperature_C"],
        record["Relative_Humidity"]
    ))

    connection.commit()
    connection.close()


def load_seed_lots():

    connection = sqlite3.connect("seedwise.db")

    data = pd.read_sql_query(
        "SELECT * FROM seed_lots",
        connection
    )

    connection.close()

    return data


def save_lab_record(record):

    connection = sqlite3.connect("seedwise.db")

    connection.execute("""
        INSERT INTO lab_records (
            Lot_ID,
            Test_Date,
            Germination_Percentage,
            Physical_Purity_Percentage,
            Moisture_Percentage,
            Seed_Vigour_Index,
            Lab_Notes
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        record["Lot_ID"],
        record["Test_Date"],
        record["Germination_Percentage"],
        record["Physical_Purity_Percentage"],
        record["Moisture_Percentage"],
        record["Seed_Vigour_Index"],
        record["Lab_Notes"]
    ))

    connection.commit()
    connection.close()


def load_lab_records():

    connection = sqlite3.connect("seedwise.db")

    data = pd.read_sql_query(
        "SELECT * FROM lab_records",
        connection
    )

    connection.close()

    return data


    connection = sqlite3.connect("seedwise.db")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS seed_lots (
            Lot_ID TEXT PRIMARY KEY,
            Crop TEXT NOT NULL,
            Germination_Percentage REAL,
            Physical_Purity_Percentage REAL,
            Moisture_Percentage REAL,
            Seed_Vigour_Index REAL,
            Storage_Months INTEGER,
            Temperature_C REAL,
            Relative_Humidity REAL
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS lab_records (
            Record_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Lot_ID TEXT NOT NULL,
            Test_Date TEXT,
            Germination_Percentage REAL,
            Physical_Purity_Percentage REAL,
            Moisture_Percentage REAL,
            Seed_Vigour_Index REAL,
            Lab_Notes TEXT,
            FOREIGN KEY (Lot_ID) REFERENCES seed_lots(Lot_ID)
        )
    """)

    connection.commit()
    connection.close()


initialize_database()

st.sidebar.success("Database initialized")
# --------------------------------
# SYNTHETIC DEMONSTRATION DATABASE
# --------------------------------

@st.cache_data
def generate_demo_data():

    np.random.seed(42)
    records = []

    for crop, prefix in [
        ("Maize", "MAI"),
        ("Groundnut", "GRO"),
        ("Soybean", "SOY")
    ]:

        for i in range(1, 101):

            records.append({
                "Lot_ID": f"{prefix}-{i:03d}",
                "Crop": crop,
                "Germination_Percentage": round(np.random.uniform(65, 99), 2),
                "Physical_Purity_Percentage": round(np.random.uniform(90, 100), 2),
                "Moisture_Percentage": round(np.random.uniform(5, 15), 2),
                "Seed_Vigour_Index": round(np.random.uniform(800, 2500), 2),
                "Storage_Months": np.random.randint(1, 13),
                "Temperature_C": round(np.random.uniform(18, 35), 2),
                "Relative_Humidity": round(np.random.uniform(30, 85), 2)
            })

    return pd.DataFrame(records)


if "seed_data" not in st.session_state:
    st.session_state.seed_data = generate_demo_data()

seed_data = st.session_state.seed_data.copy()

# --------------------------------
# LOAD DEMO LOTS INTO SQLITE
# --------------------------------

database_lots = load_seed_lots()

if database_lots.empty:

    for record in st.session_state.seed_data.to_dict("records"):
        save_seed_lot(record)

    database_lots = load_seed_lots()

st.session_state.seed_data = database_lots
seed_data = database_lots.copy()

print("SEEDWISE DATABASE RECORDS:", len(seed_data))


# --------------------------------
# QUALITY ASSESSMENT
# Illustrative demo criteria only
# --------------------------------

QUALITY_CRITERIA = {
    "Maize": {
        "germination_min": 85,
        "purity_min": 95,
        "moisture_max": 12
    },
    "Groundnut": {
        "germination_min": 80,
        "purity_min": 95,
        "moisture_max": 9
    },
    "Soybean": {
        "germination_min": 80,
        "purity_min": 98,
        "moisture_max": 12
    }
}


def assess_lot(row):

    criteria = QUALITY_CRITERIA[row["Crop"]]
    issues = []

    if row["Germination_Percentage"] < criteria["germination_min"]:
        issues.append("Low Germination")

    if row["Physical_Purity_Percentage"] < criteria["purity_min"]:
        issues.append("Low Purity")

    if row["Moisture_Percentage"] > criteria["moisture_max"]:
        issues.append("High Moisture")

    if issues:
        return "Requires Review"

    return "Meets Demo Criteria"


def assess_storage(row):

    alerts = []

    if row["Temperature_C"] > 30:
        alerts.append("High Temperature")

    if row["Relative_Humidity"] > 70:
        alerts.append("High Humidity")

    if row["Storage_Months"] > 9:
        alerts.append("Long Storage")

    return " | ".join(alerts) if alerts else "No Demo Alert"


seed_data["Assessment_Status"] = seed_data.apply(assess_lot, axis=1)
seed_data["Storage_Alert"] = seed_data.apply(assess_storage, axis=1)

# --------------------------------
# SIDEBAR NAVIGATION
# --------------------------------

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Seed Lot Management",
        "Laboratory Management",
        "Quality Assessment",
        "Storage Monitoring",
        "Analytics"
    ]
)

st.sidebar.divider()
st.sidebar.caption("SEEDWISE 2.0 | Synthetic Demo Mode")

# --------------------------------
# DASHBOARD
# --------------------------------

if page == "Dashboard":

    st.header("Executive Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Seed Lots", len(seed_data))
    col2.metric("Crop Categories", seed_data["Crop"].nunique())
    col3.metric(
        "Average Germination",
        f"{seed_data['Germination_Percentage'].mean():.1f}%"
    )
    col4.metric(
        "Storage Alerts",
        int((seed_data["Storage_Alert"] != "No Demo Alert").sum())
    )

    st.divider()

    st.subheader("Crop-wise Seed Lot Distribution")

    crop_counts = seed_data["Crop"].value_counts().reset_index()
    crop_counts.columns = ["Crop", "Number of Lots"]

    fig = px.bar(
        crop_counts,
        x="Crop",
        y="Number of Lots",
        color="Crop",
        title="Seed Lots Across Crop Categories"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Germination Performance")

    fig2 = px.box(
        seed_data,
        x="Crop",
        y="Germination_Percentage",
        color="Crop",
        title="Germination Distribution by Crop"
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.info(
        "All automatically generated records are synthetic "
        "demonstration data. They are not actual laboratory results."
    )

# --------------------------------
# SEED LOT MANAGEMENT
# --------------------------------

elif page == "Seed Lot Management":

    st.header("Seed Lot Management")

    st.subheader("Register a New Seed Lot")

    with st.form("lot_registration"):

        crop = st.selectbox("Crop", list(CROPS.keys()))

        germination = st.number_input(
            "Germination (%)", 0.0, 100.0, 90.0
        )

        purity = st.number_input(
            "Physical Purity (%)", 0.0, 100.0, 98.0
        )

        moisture = st.number_input(
            "Moisture (%)", 0.0, 100.0, 9.0
        )

        vigour = st.number_input(
            "Seed Vigour Index", 0.0, 10000.0, 2000.0
        )

        storage_months = st.number_input(
            "Storage Months", 0, 120, 2
        )

        temperature = st.number_input(
            "Storage Temperature (°C)", -10.0, 60.0, 25.0
        )

        humidity = st.number_input(
            "Relative Humidity (%)", 0.0, 100.0, 55.0
        )

        submitted = st.form_submit_button("Register Seed Lot")

        if submitted:

            prefix = {
                "Maize": "MAI",
                "Groundnut": "GRO",
                "Soybean": "SOY"
            }

            existing = st.session_state.seed_data["Lot_ID"].tolist()

            number = len([
                x for x in existing if x.startswith(prefix[crop] + "-")
            ]) + 1

            lot_id = f"{prefix[crop]}-{number:03d}"

            new_lot = {
                "Lot_ID": lot_id,
                "Crop": crop,
                "Germination_Percentage": germination,
                "Physical_Purity_Percentage": purity,
                "Moisture_Percentage": moisture,
                "Seed_Vigour_Index": vigour,
                "Storage_Months": storage_months,
                "Temperature_C": temperature,
                "Relative_Humidity": humidity
            }

            new_lot["Assessment_Status"] = assess_lot(new_lot)
            new_lot["Storage_Alert"] = assess_storage(new_lot)

            st.session_state.seed_data = pd.concat(
                [
                    st.session_state.seed_data,
                    pd.DataFrame([new_lot])
                ],
                ignore_index=True
            )

            st.success(f"Seed lot {lot_id} registered successfully!")

    st.subheader("Registered Seed Lots")
    st.dataframe(
        st.session_state.seed_data,
        use_container_width=True
    )

# --------------------------------
# LABORATORY MANAGEMENT
# --------------------------------

elif page == "Laboratory Management":

    st.header("Laboratory Management")

    if "lab_records" not in st.session_state:
        st.session_state.lab_records = pd.DataFrame(
            columns=[
                "Lot_ID",
                "Test_Date",
                "Germination_Percentage",
                "Physical_Purity_Percentage",
                "Moisture_Percentage",
                "Seed_Vigour_Index",
                "Lab_Notes"
            ]
        )

    with st.form("lab_entry"):

        lot_id = st.selectbox(
            "Select Seed Lot",
            st.session_state.seed_data["Lot_ID"].tolist()
        )

        test_date = st.date_input("Test Date", value=date.today())

        germination = st.number_input(
            "Germination (%)", 0.0, 100.0, 90.0,
            key="lab_germ"
        )

        purity = st.number_input(
            "Physical Purity (%)", 0.0, 100.0, 98.0,
            key="lab_purity"
        )

        moisture = st.number_input(
            "Moisture (%)", 0.0, 100.0, 9.0,
            key="lab_moisture"
        )

        vigour = st.number_input(
            "Seed Vigour Index", 0.0, 10000.0, 2000.0,
            key="lab_vigour"
        )

        notes = st.text_area("Laboratory Notes")

        submitted = st.form_submit_button("Save Laboratory Results")

        if submitted:

            record = {
                "Lot_ID": lot_id,
                "Test_Date": str(test_date),
                "Germination_Percentage": germination,
                "Physical_Purity_Percentage": purity,
                "Moisture_Percentage": moisture,
                "Seed_Vigour_Index": vigour,
                "Lab_Notes": notes
            }

            st.session_state.lab_records = pd.concat(
                [
                    st.session_state.lab_records,
                    pd.DataFrame([record])
                ],
                ignore_index=True
            )

            st.success("Laboratory results saved!")

    st.subheader("Laboratory History")
    st.dataframe(
        st.session_state.lab_records,
        use_container_width=True
    )

# --------------------------------
# QUALITY ASSESSMENT
# --------------------------------

elif page == "Quality Assessment":

    st.header("Crop-specific Quality Assessment")

    st.warning(
        "Demo thresholds are illustrative only. "
        "They are not official certification standards."
    )

    st.dataframe(
        seed_data[
            [
                "Lot_ID",
                "Crop",
                "Germination_Percentage",
                "Physical_Purity_Percentage",
                "Moisture_Percentage",
                "Assessment_Status"
            ]
        ],
        use_container_width=True
    )

# --------------------------------
# STORAGE MONITORING
# --------------------------------

elif page == "Storage Monitoring":

    st.header("Storage Monitoring")

    st.dataframe(
        seed_data[
            [
                "Lot_ID",
                "Crop",
                "Temperature_C",
                "Relative_Humidity",
                "Storage_Months",
                "Storage_Alert"
            ]
        ],
        use_container_width=True
    )

    fig = px.scatter(
        seed_data,
        x="Temperature_C",
        y="Relative_Humidity",
        color="Storage_Alert",
        size="Storage_Months",
        hover_name="Lot_ID",
        title="Storage Environment Overview"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# ANALYTICS
# --------------------------------

elif page == "Analytics":

    st.header("Seed Quality Analytics")

    crop = st.selectbox(
        "Select Crop",
        ["All Crops"] + list(CROPS.keys())
    )

    if crop == "All Crops":
        chart_data = seed_data
    else:
        chart_data = seed_data[seed_data["Crop"] == crop]

    col1, col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            chart_data,
            x="Germination_Percentage",
            color="Crop",
            title="Germination Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.histogram(
            chart_data,
            x="Assessment_Status",
            color="Crop",
            title="Quality Assessment Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Download Demonstration Data")

    csv = chart_data.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download CSV",
        data=csv,
        file_name="SEEDWISE_Demo_Data.csv",
        mime="text/csv"
    )

st.divider()
st.caption(
    "SEEDWISE 2.0 | Independent Portfolio Prototype | "
    "Synthetic Demonstration Data"
)
