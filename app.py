import streamlit as st
import requests

st.set_page_config(page_title="SmartPrescript", layout="centered")

st.title("💊 SmartPrescript Assistant")
st.write("Upload a prescription image to extract and simplify details.")

uploaded_file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)

    if st.button("Process Prescription"):
        with st.spinner("Processing..."):

            files = {
                "file": (uploaded_file.name, uploaded_file.getvalue())
            }

            try:
                response = requests.post(
                    "http://127.0.0.1:5000/process",
                    files=files
                )

                if response.status_code == 200:
                    st.success("Processed Successfully!")
                    st.json(response.json())
                else:
                    st.error("Server Error")

            except Exception as e:
                st.error(f"Connection Error: {e}")