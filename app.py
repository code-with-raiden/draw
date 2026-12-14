import pathlib
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Excalidraw Workspace", layout="wide",
                   initial_sidebar_state="collapsed")

st.markdown("""
<style>
#MainMenu, footer, header {visibility: hidden;}
.block-container {padding: 0 !important; max-width: 100% !important;}
</style>
""", unsafe_allow_html=True)

path = pathlib.Path(__file__).parent / "final.html"

if not path.exists():
    st.error(f"final.html not found. Build it and copy it to: {path.parent}")
    st.stop()

html = path.read_text(encoding="utf-8")
components.html(html, height=700, scrolling=False)
