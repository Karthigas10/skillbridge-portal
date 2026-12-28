
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="SkillBridge Portal",
    page_icon="🎓",
    layout="wide"
)

with open("index.html", "r", encoding="utf-8") as file:
    html = file.read()

with open("style.css", "r", encoding="utf-8") as file:
    css = file.read()

with open("script.js", "r", encoding="utf-8") as file:
    js = file.read()

html = html.replace(
    '<link rel="stylesheet" href="style.css">',
    f"<style>{css}</style>"
)

html = html.replace(
    '<script src="script.js"></script>',
    f"<script>{js}</script>"
)

components.html(html, height=900, scrolling=True)
