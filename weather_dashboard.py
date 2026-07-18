import requests
import streamlit as st

st.set_page_config(page_title="Weather Dashboard", page_icon="🌤️")

st.title("🌤️ Real-Time Weather Dashboard")

API_KEY = "29cc9865ae8fe19030b2809991c66c52"

city = st.text_input("Enter City Name")

if st.button("Get Weather"):

    if city == "":
        st.warning("Please enter a city name.")
    else:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            st.success("Weather Found!")

            st.write("📍 City:", data["name"])
            st.write("🌡️ Temperature:", data["main"]["temp"], "°C")
            st.write("💧 Humidity:", data["main"]["humidity"], "%")
            st.write("🌬️ Wind Speed:", data["wind"]["speed"], "m/s")
            st.write("☁️ Weather:", data["weather"][0]["description"])

        else:
            st.error("City not found or API key is invalid.")