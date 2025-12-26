import streamlit as st
from streamlit_geolocation import streamlit_geolocation
import requests

st.set_page_config(page_title="AeroGuardian", page_icon="🌬️")

st.title("🌬️ AeroGuardian: Global Air Status")
st.write("Detecting the air quality at your exact location...")

# 1. GET YOUR LIVE GPS
location = streamlit_geolocation()

if location and location['latitude']:
    lat = location['latitude']
    lon = location['longitude']
    
    # 2. CALL THE SATELLITE API
    api_key = "09cfde6a3f4df82966fdc0005ff1ec5d"
    url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={api_key}"
    
    try:
        data = requests.get(url).json()
        aqi = data['list'][0]['main']['aqi']
        
        # 3. DISPLAY THE STATUS
        if aqi == 1:
            st.success("### ✅ STATUS: GOOD")
            st.write("The air is fresh. Perfect for outdoor activities and farming.")
        elif aqi == 2:
            st.info("### 🟡 STATUS: FAIR")
            st.write("Generally safe, but sensitive groups (Asthma/Children) should be cautious.")
        elif aqi == 3:
            st.warning("### 🟠 STATUS: MODERATE")
            st.write("Unhealthy for sensitive groups. Limit heavy outdoor exercise.")
        elif aqi >= 4:
            st.error("### 🔴 STATUS: POOR / DANGEROUS")
            st.write("Health alert! Wear a mask and try to stay indoors.")
            
        st.write(f"**Coordinates:** {lat:.4f}, {lon:.4f}")
        
    except:
        st.error("Waiting for API to activate... try again in 10 minutes.")
else:
    st.info("Please click 'Allow' to let the app see your location.")