# This creates the page for displaying data visualizations.
# It should read data from both 'data.csv' and 'data.json' to create graphs.

import streamlit as st
import pandas as pd
import json # The 'json' module is needed to work with JSON files.
import os   # The 'os' module helps with file system operations.
import numpy as np



# PAGE CONFIGURATION
st.set_page_config(
    page_title="Visualizations",
    page_icon="📈",
)

# PAGE TITLE AND INFORMATION
st.title("Activity Data Visualizations 📈")
st.write("This page displays graphs based on the collected data.")


# DATA LOADING
# A crucial step is to load the data from the files.
# It's important to add error handling to prevent the app from crashing if a file is empty or missing.

st.divider()
st.header("Load Data")




# TO DO:
# 1. Load the data from 'data.csv' into a pandas DataFrame.
#    - Use a 'try-except' block or 'os.path.exists' to handle cases where the file doesn't exist.

df = None
if os.path.exists("data.csv"):
    try:
        df = pd.read_csv("data.csv")
        st.success("data.csv loaded successfully.")
    except pd.errors.EmptyDataError:
        st.error("Error: data.csv is empty.")
    except pd.errors.ParserError:
        st.error("Error: data.csv is not formatted correctly.")
else: 
    st.error("Error: data.csv file not found")
    
    
        

# 2. Load the data from 'data.json' into a Python dictionary.
#    - Use a 'try-except' block here as well.

hoursData = None
if os.path.exists("data.json"):
    try:
        with open("data.json") as infile:
            hoursData = json.load(infile)
        st.success("data.json loaded successfully.")
    except json.JSONDecodeError:
        st.error("Invalid JSON format")
else:
    st.error("File not found")
    
#DISPLAY
# This section shows the current contents of the CSV file, which helps in debugging.
st.divider() # Adds a horizontal line for visual separation.
st.header("Current Data in CSV")

# Check if the CSV file exists and is not empty before trying to read it.
if os.path.exists('data.csv') and os.path.getsize('data.csv') > 0:
    # Read the CSV file into a pandas DataFrame.
    current_data_df = pd.read_csv('data.csv')
    # Display the DataFrame as a table.
    st.dataframe(current_data_df)
else:
    st.warning("The 'data.csv' file is empty or does not exist yet.")




# GRAPH CREATION
# The lab requires you to create 3 graphs: one static and two dynamic.
# You must use both the CSV and JSON data sources at least once.

st.divider()
st.header("Graphs")

# GRAPH 1: STATIC GRAPH
st.subheader("Static: Histogram Of My Activity Data") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TO DO:
# - Create a static graph (e.g., bar chart, line chart) using st.bar_chart() or st.line_chart().
# - Use data from either the CSV or JSON file.
# - Write a description explaining what the graph shows.
st.subheader(hoursData["chart_title"])

st.bar_chart(
        data=hoursData["data_points"],
        x="label",
        y="value",
        x_label="Activity",
        y_label="Hours Spent"
    )

st.warning("The bar graph above displays the duration in hours of how I spend my day doing various activities.")


# GRAPH 2: DYNAMIC GRAPH
st.subheader("Dynamic Graph 1: Selected Activites and Minimum Duration ") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TODO:
# - Create a dynamic graph that changes based on user input.
# - Use at least one interactive widget (e.g., st.slider, st.selectbox, st.multiselect).
# - Use Streamlit's Session State (st.session_state) to manage the interaction.
# - Add a '#NEW' comment next to at least 3 new Streamlit functions you use in this lab.
# - Write a description explaining the graph and how to interact with it.

if df is not None and not df.empty:
    activity_columns = df.columns.tolist()

    if "selected_activities" not in st.session_state:
        st.session_state.selected_activities = activity_columns[:3]

    if "min_hours" not in st.session_state:
        st.session_state.min_hours = 1

    selected_activities = st.multiselect(
        "Choose your activities:",
        activity_columns,
        default =st.session_state.selected_activities
    )

    st.session_state.selected_activities = selected_activities

    max_hours = int(df.max().max())

    min_hours = st.slider(
        "Select the minimum hours required to appear on graph:",
        min_value=0,
        max_value=max_hours,
        value=st.session_state.min_hours
    )

    st.session_state.min_hours = min_hours

    if selected_activities:
        filtered_df = df[selected_activities]
        filtered_df = filtered_df.where(filtered_df >= min_hours)
        counts = filtered_df.count()

        st.line_chart(counts)


        st.warning(" The line chart above displays the selected activities that met a duration above the minimum value selected")
        
        

    


# GRAPH 3: DYNAMIC GRAPH
st.subheader("Dynamic Graph 2: Choose Your Graph Type ") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TO DO:
# - Create another dynamic graph.
# - If you used CSV data for Graph 1 & 2, you MUST use JSON data here (or vice-versa).
# - This graph must also be interactive and use Session State.
# - Remember to add a description and use '#NEW' comments.

if df is not None and not df.empty:
     activity_columns = df.columns.tolist()

     if "graph_choice" not in st.session_state:
        st.session_state.graph_choice = "Bar Graph"


     graph_choice = st.radio(
         " Choose which way you want the data displayed:",
         ["Bar Graph", "Scatter Graph"]
     )

     st.session_state.graph_choice = graph_choice
     averages = df.mean().reset_index()
     averages.columns = ["Activity", "Hours"]

     if graph_choice == "Bar Graph":
        st.bar_chart(data=averages, x="Activity", y="Hours")
     else:
        st.scatter_chart(data=averages, x="Activity", y="Hours")
    

st.warning("Use the radio feature to choose the chart type in which you want the data displayed")
