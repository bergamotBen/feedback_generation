import json
import streamlit as st
import pandas as pd

# Data to display
df = pd.read_csv('data.csv')
cols = ['text','feedback_llama', 'feedback_mistral']
selected_df = df[cols]

column_map = {
    'text': 'Student writing',
    'feedback_llama': 'Feedback (Llama3.2:3b)',
    'feedback_mistral': 'Feedback (Mistral:7b)'
}

display_df = selected_df.rename(columns=column_map)

with open('optimized_write_feedback.json', 'r') as f:
    json = json.load(f)

# Page layout
st.title("Data Explorer")
st.subheader("Writing and feedback dataset.")

prompt = pd.read_json('optimized_write_feedback.json')

st.dataframe(display_df, use_container_width=True)

st.divider()

st.subheader("The optimised prompt.")

st.code(json, language="json", line_numbers=True, wrap_lines=True, height="content", width="stretch")