import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
import random
import math

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="Smart Bus System", layout="wide")

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #667eea, #764ba2);
    color: white;
}
.title {
    text-align: center;
    font-size: 65px;
    font-weight: bold;
    background: linear-gradient(to right, #ffecd2, #fcb69f);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.subtitle {
    text-align: center;
    font-size: 20px;
    margin-bottom: 30px;
}
.card {
    background: rgba(255,255,255,0.15);
    padding: 20px;
    border-radius: 20px;
    backdrop-filter: blur(10px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    margin-bottom: 20px;
}
section[data-testid="stSidebar"] {
    background: linear-gradient(to bottom, #1e3c72, #2a5298);
}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.markdown('<div class="title">🚌 Smart College Bus System</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI + GPS Based Smart Transport 🚀</div>', unsafe_allow_html=True)

# ---------- SIDEBAR ----------
st.sidebar.title("📍 Navigation")
option = st.sidebar.radio("Go to", [
    "Dashboard",
    "Live Tracking",
    "Smart Stops",
    "Safety",
    "Maintenance"
])

# ---------- DATA ----------
data = {
    "Bus No": ["ESI", "BACHUPALLY", "KPHB"],
    "Driver": ["SWATHESH", "UJWAL", "SHAILESH"],
    "Latitude": [17.385044, 17.395044, 17.405044],
    "Longitude": [78.486671, 78.496671, 78.506671],
    "Status": ["On Time", "Late", "On Time"],
    "Speed": [40, 30, 50],
    "Seats": [10, 2, 25],
    "Fuel": [70, 30, 50],
    "Maintenance": ["Good", "Service Due", "Good"]
}

df = pd.DataFrame(data)

# ---------- DISTANCE FUNCTION ----------
def calculate_distance(lat1, lon1, lat2, lon2):
    return math.sqrt((lat1 - lat2)**2 + (lon1 - lon2)**2) * 111  # approx km

# ---------- USER LOCATION ----------
st.sidebar.subheader("📍 Your Location")
user_lat = st.sidebar.slider("Latitude", 17.30, 17.45, 17.38)
user_lon = st.sidebar.slider("Longitude", 78.45, 78.55, 78.48)

# ---------- FIND NEAREST BUS ----------
df["Distance"] = df.apply(
    lambda row: calculate_distance(user_lat, user_lon, row["Latitude"], row["Longitude"]),
    axis=1
)

nearest_bus = df.sort_values("Distance").iloc[0]

# ---------- DASHBOARD ----------
if option == "Dashboard":
    st.subheader("📊 Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("🚌 Total", len(df))
    col2.metric("✅ On Time", len(df[df["Status"] == "On Time"]))
    col3.metric("💺 Seats", df["Seats"].sum())
    col4.metric("⛽ Avg Fuel", f"{df['Fuel'].mean():.0f}%")

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.success(f"🚍 Nearest Bus: {nearest_bus['Bus No']} ({nearest_bus['Distance']:.2f} km away)")
    st.markdown('</div>', unsafe_allow_html=True)

# ---------- LIVE TRACKING ----------
elif option == "Live Tracking":
    st.subheader("📡 Live Tracking + GPS")

    bus = st.selectbox("Select Bus", df["Bus No"])
    bus_data = df[df["Bus No"] == bus].iloc[0]

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.markdown(f"### 🚍 {bus}")
        st.write(f"👨‍✈️ Driver: {bus_data['Driver']}")

        status_color = "#00ff9f" if bus_data["Status"] == "On Time" else "#ff4b5c"
        st.markdown(f"📍 Status: <span style='color:{status_color}'>{bus_data['Status']}</span>", unsafe_allow_html=True)

        st.write(f"⚡ Speed: {bus_data['Speed']} km/h")

        # Seat Indicator
        if bus_data["Seats"] > 20:
            st.success(f"💺 Seats Available: {bus_data['Seats']}")
        elif bus_data["Seats"] > 5:
            st.warning(f"💺 Few Seats: {bus_data['Seats']}")
        else:
            st.error(f"❌ Almost Full: {bus_data['Seats']}")

        # Bus Near Alert
        if nearest_bus["Bus No"] == bus and nearest_bus["Distance"] < 2:
            st.success("🚨 This bus is VERY NEAR to you!")
        else:
            st.info("🕒 Bus is on the way")

        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        m = folium.Map(location=[user_lat, user_lon], zoom_start=13)

        # User Marker
        folium.Marker(
            [user_lat, user_lon],
            popup="You",
            icon=folium.Icon(color="red", icon="user")
        ).add_to(m)

        # Bus Markers
        for i, row in df.iterrows():
            folium.Marker(
                [row["Latitude"], row["Longitude"]],
                popup=f"{row['Bus No']} ({row['Distance']:.2f} km)",
                icon=folium.Icon(color="blue", icon="bus", prefix='fa')
            ).add_to(m)

        st_folium(m, width=700, height=450)

# ---------- SMART STOPS ----------
elif option == "Smart Stops":
    st.subheader("🛑 Smart Stops")

    stop = st.selectbox("Select Stop", ["Stop A", "Stop B", "Stop C"])

    st.markdown('<div class="card">', unsafe_allow_html=True)

    fastest_bus = df.sort_values(by="Speed", ascending=False).iloc[0]
    st.success(f"🚀 Best Bus for you: {fastest_bus['Bus No']}")

    st.info("🧭 Route optimized for shortest time")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------- SAFETY ----------
elif option == "Safety":
    st.subheader("👩 Women Safety")

    st.markdown('<div class="card">', unsafe_allow_html=True)

    if st.button("🚨 SOS"):
        st.error("Alert sent!")

    if st.button("📍 Share Location"):
        st.success("Location shared")

    st.info("🔒 Safety tracking enabled")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------- MAINTENANCE ----------
elif option == "Maintenance":
    st.subheader("⛽ Maintenance")

    for i, row in df.iterrows():
        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.write(f"🚍 {row['Bus No']}")
        st.write(f"⛽ Fuel: {row['Fuel']}%")

        if row["Fuel"] < 40:
            st.warning("Low Fuel")

        st.write(f"🔧 {row['Maintenance']}")

        if row["Maintenance"] == "Service Due":
            st.error("Service Required")

        st.markdown('</div>', unsafe_allow_html=True)

# ---------- FOOTER ----------
st.markdown("---")
st.caption("🚀 AI + GPS Smart Transport System")
