iimmport streamlit as st
port pandas as pd 
import time
from google import genai

def cook_food(prompt):
    if prompt:
        msg = st.toast("Gathering emotions...")
        time.sleep(2)
        msg = st.toast("Writing...")
        time.sleep(2)
        msg = st.toast("Ready!", icon="📜")
        time.sleep(2)
        st.write(f"So you want to write {prompt} today.")
        time.sleep(1)
        st.write("Let's see how you can write it.")
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=f"Write a poem on {prompt}")
        st.write(response.text)

# a function to pull up images goes here
# I will write this function later 

if __name__=="__main__":
    API_KEY = "AIzaSyD3gdprGqVLGqGMTWDjmMv4tTRYM5VEkwI"   # YOUR API
    # initialize the client
    client = genai.Client(api_key=API_KEY)
    # title 
    st.title("Poetry generator")
    prompt = st.chat_input("What's in your mind?")
    cook_food(prompt)