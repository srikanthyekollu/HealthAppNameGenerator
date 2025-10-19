import streamlit as st
import langchain_helper

#st.title("Health App Name Generator")
speciality = st.sidebar.selectbox("Pick a Speciality", ("Foot Health", "Mental Wellness", "Nutrition", "Cardio Fitness", "Yoga"))

if speciality:
    response = langchain_helper.generate_app_name_and_activities(speciality)
    st.header(response['app_name'].strip())
    activities = response['activities'].strip().split(",")
    st.write("**Activities**")
    for activity in activities:
        st.write("-", activity)
