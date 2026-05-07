import google.generativeai as genai
import os
from dotenv import load_dotenv
from PIL import Image
import json

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def process_image(filepath):
    try:
        image = Image.open(filepath)

        prompt = """
You are a medical assistant.

1. Extract all text from this prescription.
2. Convert it into JSON format with:
   - medicine_name
   - dosage
   - frequency
3. Provide a simple explanation in plain English.

Return ONLY valid JSON.
"""

        response = model.generate_content([prompt, image])

        text = response.text.strip()

        try:
            data = json.loads(text)
        except:
            data = {"raw_output": text}

        return data

    except Exception as e:
        return {"error": str(e)}