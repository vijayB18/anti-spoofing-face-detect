import streamlit as st
import numpy as np
import cv2
from tensorflow.keras.models import load_model
from PIL import Image

MODEL_PATH = "models/model.h5"


st.set_page_config(page_title="Anti Spoofing Face Detector")

st.title("🛡️ Anti Spoofing Face Detector")
st.write("Upload an image to check whether the face is **REAL** or **FAKE**")

@st.cache_resource
def load_trained_model():
    return load_model(MODEL_PATH)

model = load_trained_model()

uploaded_file = st.file_uploader("Upload face image", type=["jpg", "png", "jpeg"])

def preprocess(img):
    img = cv2.resize(img, (224, 224))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)
    return img

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    img_array = np.array(image)
    img_array = preprocess(img_array)

    prediction = model.predict(img_array)[0][0]

    if prediction >= 0.5:
        st.success("✅ REAL FACE")
    else:
        st.error("❌ FAKE FACE")

    st.write(f"Confidence Score: **{prediction:.2f}**")
