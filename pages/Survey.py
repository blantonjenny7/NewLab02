# This creates the page for users to input data.
# The collected data should be appended to the 'data.csv' file.

import streamlit as st
import pandas as pd
import os # The 'os' module is used for file system operations (e.g. checking if a file exists).

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Survey",
    page_icon="📝",
)

# PAGE TITLE AND USER DIRECTIONS
st.title("Day in the life")
st.write("How many hours do you spend on the following activities in a day?")

# DATA INPUT FORM
# 'st.form' creates a container that groups input widgets.
# The form is submitted only when the user clicks the 'st.form_submit_button'.
# This is useful for preventing the app from re-running every time a widget is changed.
with st.form("survey_form"):
    # Create text input widgets for the user to enter data.
    # The first argument is the label that appears above the input box.
    workingOut_input = st.text_input("Working out")
    cooking_input = st.text_input("Cooking")
    driving_input = st.text_input("Driving")
    studying_input = st.text_input("Studying")
    sleeping_input = st.text_input("Sleeping")
    phone_input = st.text_input("Phone screen time")

    # The submit button for the form.
    submitted = st.form_submit_button("Submit Data")

    # This block of code runs ONLY when the submit button is clicked.
    if submitted:
        # --- YOUR LOGIC GOES HERE ---
        # TO DO:
        # 1. Create a new row of data from 'category_input' and 'value_input'.
        # 2. Append this new row to the 'data.csv' file.
        #    - You can use pandas or Python's built-in 'csv' module.
        #    - Make sure to open the file in 'append' mode ('a').
        #    - Don't forget to add a newline character '\n' at the end.
        newRow = {
            "Working out": workingOut_input,
            "Cooking": cooking_input,
            "Driving": driving_input,
            "Studying": studying_input,
            "Sleeping": sleeping_input,
            "Phone screen time": phone_input
        }
        df = pd.DataFrame([newRow])
        df.to_csv("data.csv", mode='a', index=False, header=not pd.io.common.file_exists("data.csv"))
        
        
        st.success("Your data has been submitted!, Go to Visuals page to see the graphs! ")
        st.write("You entered: ")
        for category, value in newRow.items():
            st.write(f"**Activity:** {category}, **Hours Spent:** {value}")



