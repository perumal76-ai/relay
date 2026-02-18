import streamlit as st
import paho.mqtt.publish as publish

# 1. Setup Credentials using Secrets
# Do NOT type your actual keys here; add them to the Streamlit Cloud dashboard.
AIO_USER = st.secrets["AIO_USERNAME"]
AIO_KEY = st.secrets["AIO_KEY"]
FEED_ID = f"{AIO_USER}/feeds/relay-feed"

# 2. UI Configuration
st.set_page_config(page_title="Relay Control", page_icon="⚡")
st.title("🔌 ESP8266 Relay Control")
st.info(f"Connected to Feed: {FEED_ID}")

# 3. Control Buttons
col1, col2 = st.columns(2)

with col1:
    if st.button("TURN ON", use_container_width=True, type="primary"):
        try:
            publish.single(FEED_ID, "ON", hostname="io.adafruit.com", 
                           auth={'username':AIO_USER, 'password':AIO_KEY})
            st.success("ON Signal Sent")
        except Exception as e:
            st.error(f"Error: {e}")

with col2:
    if st.button("TURN OFF", use_container_width=True):
        try:
            publish.single(FEED_ID, "OFF", hostname="io.adafruit.com", 
                           auth={'username':AIO_USER, 'password':AIO_KEY})
            st.warning("OFF Signal Sent")
        except Exception as e:
            st.error(f"Error: {e}")