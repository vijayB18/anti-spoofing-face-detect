import streamlit as st
from tensorflow.keras.models import load_model
from PIL import Image, ImageOps
import cv2
import numpy as np

# Load the trained model
model = load_model('D:\FinalProject\models\modelv2.h5')

# Create a Streamlit interface
st.set_page_config(page_title="Image Detector", page_icon=":camera:", initial_sidebar_state="auto")

# Add a title and a subheader
def app_page():
    st.title("Anti Spoofing Face Detector")
    st.subheader("Upload an image to detect its class")

    # Add a file uploader
    uploaded_file = st.file_uploader("Choose an image file", type=["jpg", "png"])

    # Add a function to import and predict the image
    def import_and_predict(image_data, model):
        try:
            # Load image data from uploaded file
            image = Image.open(image_data)
            image_data = np.array(image)

            print("Image data shape:", image_data.shape)
            print("Image data type:", image_data.dtype)

            size = (224, 224)  # example resize dimensions
            image_data = cv2.resize(image_data, size, interpolation=cv2.INTER_AREA)

            img = np.asarray(image_data)
            img_reshape = img[np.newaxis,...]
            prediction = model.predict(img_reshape, batch_size=1)
            return prediction
        except Exception as e:
            print("Error:", e)
            return None

    # Add a button to trigger the prediction
    if st.button("Predict"):
        if uploaded_file is not None:
            image = Image.open(uploaded_file)
            st.image(image, use_column_width=True)
            predictions = import_and_predict(uploaded_file, model)
            if predictions is not None:
                class_names = ['Real', 'Fake']
                predicted_class = class_names[np.argmax(predictions)]
                accuracy = np.max(predictions) * 100
                if predicted_class == 'Real':
                    st.write("The image is Real!")
                else:
                    st.write("The image is Fake!")
                st.write("Predicted Class:", predicted_class)
                st.write("Accuracy:", str(accuracy) + "%")
            else:
                st.write("The given image is invalid. Please provide a valid image.")
        else:
            st.write("Please upload an image file")

# Run the app
if __name__ == "__main__":
    app_page()