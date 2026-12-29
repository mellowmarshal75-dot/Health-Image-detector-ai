import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
from PIL import Image

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-3.8-flash")

st.set_page_config(page_title="Health Image AI")

st.title("🏥 AI Health Image Analyzer")
st.write("Upload an image for an AI-powered visual health analysis.")

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", width=350)

    if st.button("Analyze Image"):
        with st.spinner("AI is analyzing your image..."):
            try:
                prompt = """
                Describe the visible features in this image.
                If it appears to show a medical concern, explain
                possible observations in simple language.
                Do not diagnose a disease or claim certainty.
                Recommend consulting a qualified healthcare
                professional for medical assessment.
                """

                response = model.generate_content([prompt, image])

                st.subheader("AI Analysis")
                st.write(response.text)

                st.warning(
                    "This is an educational AI demonstration, "
                    "not a medical diagnosis."
                )

            except Exception as e:
                st.error(f"Error: {e}")