from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Lily untukmu", page_icon="💐")
st.title("Lily untukmu")
st.write("Tekan tombol putar untuk melihat bunganya dan mendengar suaranya.")
st.video(str(Path(__file__).parent / "lily.mp4"), loop=True)
