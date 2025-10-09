import streamlit as st

pg = st.navigation([st.Page("page_1.py", title="Feedback Generator"), st.Page("page_2.py", title="Data explorer")])
pg.run()