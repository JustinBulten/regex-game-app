import streamlit as st
import pandas as pd
 
st.set_page_config(page_title="Regex Game", layout="centered")
 
st.title("🎯 Regex Game Leaderboard")
 
# RegEx input
regex = st.text_input("Submit your RegEx:")
 
# Submit button
if st.button("Submit"):
    st.success(f"Your RegEx '{regex}' has been submitted!")
 
# Placeholder for leaderboard
st.subheader("🏆 Leaderboard")
st.write("Leaderboard will appear here...")
 
# Placeholder for histogram
st.subheader("📊 Histogram")
st.write("Histogram will appear here...")