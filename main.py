#Import Libraries Here
import streamlit as st
import sys
from pathlib import Path
from App.search_data import search_keyword

sys.path.append(str(Path(__file__).parent.parent))

#Setup a container
with st.container(border=True):
    st.title("Finn")
    st.subheader("Financial News Search Engine")

    keyword = st.text_input("Search Keyword", "Type here...")

    if st.button("Search"):
        articles = search_keyword(keyword)

        for index, article in articles.iterrows():
            with st.container(border=True):
                st.page_link(article["Link"], label=article["Title"])
                st.write(article["Description"])
                st.write(article["Timestamp"])
