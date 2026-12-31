
import streamlit as st
from PIL import Image, ImageEnhance
import io

st.set_page_config(page_title="AI Smart Camera", layout="wide")

st.title("AI SMART CAMERA UPGRADE")
st.subheader("Professional Photo Enhancement")

uploaded = st.file_uploader(
    "Upload Your Photo",
    type=["jpg", "jpeg", "png"]
)

if uploaded:
    original = Image.open(uploaded).convert("RGB")

    st.sidebar.header("Photo Editing")

    brightness = st.sidebar.slider("Brightness", 0.5, 2.0, 1.0)
    contrast = st.sidebar.slider("Contrast", 0.5, 2.0, 1.0)
    color = st.sidebar.slider("Color", 0.0, 2.0, 1.0)
    sharpness = st.sidebar.slider("Sharpness", 0.0, 3.0, 1.0)

    edited = ImageEnhance.Brightness(original).enhance(brightness)
    edited = ImageEnhance.Contrast(edited).enhance(contrast)
    edited = ImageEnhance.Color(edited).enhance(color)
    edited = ImageEnhance.Sharpness(edited).enhance(sharpness)

    col1, col2 = st.columns(2)

    with col1:
        st.image(original, caption="Original Photo", use_container_width=True)

    with col2:
        st.image(edited, caption="Edited Photo", use_container_width=True)

    buffer = io.BytesIO()
    edited.save(buffer, format="JPEG", quality=95)

    st.download_button(
        "Download Edited Photo",
        data=buffer.getvalue(),
        file_name="AI_Smart_Camera.jpg",
        mime="image/jpeg"
    )
else:
    st.info("Please upload a photo to start editing.")
