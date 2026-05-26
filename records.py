import sqlite3
import pandas as pd
import streamlit as st

conn = sqlite3.connect("C:\\Users\\Lenovo\\Desktop\\data_science_course\\data_science_course\\Flask_app_project\\instance\\tasks.db")
cursor = conn.cursor()


cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print(cursor.fetchall())


cursor.execute("SELECT * FROM Review;")
rows = cursor.fetchall()
for row in rows:
    print(row)

df = pd.read_sql("SELECT * FROM review;", conn)
st.title("Reading Saved Data On Streamlit")
st.dataframe(df)
st.bar_chart(df[["teaching_rating", "knowledge_rating"]])       


conn.close()