import streamlit as st

IMAGE_PATH = "selected_image.jpg" 

st.title("Show Phat:)")

if st.button("Phat Image"):
    try:
        st.image(IMAGE_PATH, caption="phat", use_column_width=True)
    except Exception as e:
        st.error(f"Error displaying image: {e}")
else:
    st.info("Click the button to see the image.")