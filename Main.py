def Main():
    import streamlit as st
    import tensorflow as tf
    import numpy as np

    from upload import app_page
    from Capture import run_page


    # Tensorflow Model Prediction
    def model_prediction(test_image):
        model = tf.keras.models.load_model('E:\FinalProject\models\modelv2.h5')
        image = tf.keras.preprocessing.image.load_img(test_image, target_size=(128, 128))
        input_arr = tf.keras.preprocessing.image.img_to_array(image)
        input_arr = np.array([input_arr])  # convert single image to batch
        predictions = model.predict(input_arr)
        return np.argmax(predictions)  # return index of max element


    # Sidebar
    st.sidebar.title("Dashboard")
    app_mode = st.sidebar.selectbox("Select Page", ["Home", "About",  "Upload Image", "Capture Image"])

    # Main Page
    if (app_mode == "Home"):
        st.header("Anti Spoofing Face Detector")
        image_path = "D:\FinalProject\data\images (1).jpg"
        st.image(image_path, use_column_width=True)
        st.markdown("""
        Welcome to the Anti Spoofing Detector! 🔍
    
        Our mission is to help in identifying face detection efficiently. Upload or capture an image  of a human, and our system will analyze it to detect if the face is fake or real. Together, let's protect our Privacy and keep the efficiency!
    
        ### How It Works
        1. *Upload Image:* Go to the *Upload Image or Capture Image* page and upload or capture an image of a Human to check the spoofing.
        2. *Analysis:* Our system will process the image using advanced algorithms to identify potential spoofing.
        3. *Results:* View the results and recommendations for further action.
    
        ### Why Choose Us?
        - *Accuracy:* Our system utilizes state-of-the-art machine learning techniques for accurate image detection.
        - *User-Friendly:* Simple and intuitive interface for seamless user experience.
        - *Fast and Efficient:* Receive results in seconds, allowing for quick decision-making.
    
        ### Get Started
        Click on the *Run or app* page in the sidebar to upload an image and experience the power of our Anti Spoofing Detector System!
    
        ### About Us
        Learn more about the project, our team, and our goals on the *About* page.
        """)

    # About Project
    elif (app_mode == "About"):
        st.header("About")
        st.markdown("""
                    #### About Dataset
                    This dataset is recreated using offline augmentation from the original dataset.The original dataset can be found on this github repo.
                    This dataset consists of about 2K rgb images of Humans which is categorized into 2 different classes.The total dataset is divided into 2034/2 ratio of training and validation set preserving the directory structure.
                    A new directory containing 370 test images is created later for prediction purpose.
                    #### Content
                    1. train (3041 images)
                    2. test (608 images)
                    3. validation (304 images)
    
                    """)

    # Prediction Page
    elif (app_mode == "Upload Image"):
        app_page()

    # Run Page
    elif (app_mode == "Capture Image"):
        run_page()