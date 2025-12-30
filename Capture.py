import cv2
import numpy as np
import streamlit as st
from tensorflow.keras.models import load_model

# Load the trained model
model = load_model('modelv3.h5')

# Create a Streamlit interface
def run_page():
    st.title("Anti Spoofing Face Detector")
    st.write("Capture an image and click 'Predict' to see the results!")

    # Create a camera input widget
    camera_input = st.camera_input("Capture an image")

    # Create a predict button
    predict_button = st.button("Predict")

    # Create output widgets
    predicted_result_widget = st.empty()# Create an empty widget
    accuracy_widget = st.empty()

    # Define a function to preprocess the image
    def preprocess_image(img):
        img = cv2.imdecode(np.frombuffer(img, np.uint8), cv2.IMREAD_COLOR)
        img = cv2.resize(img, (224, 224))  # Resize to 224x224
        img = img / 255.0  # Normalize to [0, 1]
        img = np.expand_dims(img, axis=0)  # Add batch dimension
        return img

    # Define a function to make predictions
    def make_prediction(img):
        predictions = model.predict(img)
        predicted_class = np.argmax(predictions)
        predicted_prob = predictions[0, predicted_class]
        return predicted_class, predicted_prob

    # Define a function to update the output widget
    def update_output_widget(predicted_class, predicted_prob):
        if predicted_class == 0:
            predicted_result_widget.write(f"Predicted Result: Real")
            accuracy_widget.write(f"Accuracy: {predicted_prob*100:.2f}%")
        else:
            predicted_result_widget.write(f"Predicted Result: Fake ")
            accuracy_widget.write(f"Accuracy: {predicted_prob * 100:.2f}%")

    # Main script
    if camera_input and predict_button:
        img = preprocess_image(camera_input.getvalue())
        predicted_class, predicted_prob = make_prediction(img)
        update_output_widget(predicted_class, predicted_prob)

if __name__ == "__main__":
    run_page()