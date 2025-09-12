# app/app.py

import streamlit as st
import os
import sys
import csv
import uuid
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))
from core.main import generate_ppt
from utils.prompt_logger import log_prompt

# 🧠 Page setup
st.set_page_config(page_title="Prompt2Pitch", layout="wide")
st.title("📽️ Prompt2Pitch — From Prompt to PowerPoint")

# 🎨 Sidebar customization
st.sidebar.header("🎨 Customize Your Style")

font = st.sidebar.selectbox("Choose Font", [
    "Arial", "Comic Sans MS", "Times New Roman", "Georgia", "Verdana"
])

theme = st.sidebar.selectbox("Choose Theme", [
    "default", "coquette", "minimalist", "dark academia", "pastel goth", "retro"
])

animation = st.sidebar.selectbox("Slide Animation Style", [
    "none", "fade", "zoom", "fly"
])

# 📝 Prompt input
st.subheader("📝 Describe your presentation casually")
prompt = st.text_area("Enter your prompt", height=200, placeholder="e.g. Make a deck on Q2 sales & projections...")

# 🚀 Submit
if st.button("🚀 Generate Presentation"):
    if not prompt.strip():
        st.warning("Please enter a prompt first.")
    else:
        with st.spinner("Generating your slides, hang tight..."):
            log_prompt(prompt)

            # 👇 Use unique file name to prevent browser duplication issues
            filename = f"generated_{uuid.uuid4().hex[:6]}.pptx"
            theme_settings = {
                "font": font,
                "color_scheme": theme,
                "animation": animation,
                "filename": filename  # 👈 pass this along
            }

            ppt_path = generate_ppt(prompt, theme_settings)

        if ppt_path and os.path.exists(ppt_path):
            with open(ppt_path, "rb") as f:
                st.success("✅ Presentation ready!")
                st.download_button("📥 Download PPTX", f, file_name=os.path.basename(ppt_path))
        else:
            st.error("❌ Failed to generate presentation.")

# 🕓 Prompt History
st.sidebar.markdown("---")
st.sidebar.subheader("🕓 Prompt History")

history_path = "output/prompt_history.csv"
if os.path.exists(history_path):
    with open(history_path, "r", encoding="utf-8") as file:
        reader = list(csv.reader(file))[-5:]  # Last 5 prompts
        for row in reversed(reader):
            timestamp, past_prompt = row
            unique_key = f"{timestamp}_{uuid.uuid4().hex[:4]}"
            if st.sidebar.button(f"🔁 Topic: {past_prompt[:30]}...", key=unique_key):
                st.session_state["regenerate"] = past_prompt

# ♻️ Handle Regeneration
if "regenerate" in st.session_state:
    prompt = st.session_state.pop("regenerate")
    st.experimental_rerun()
