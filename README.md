 #🩺 SmartPrescript AI: Full-Stack Prescription Analyzer
 
##🚀 Overview
SmartPrescript AI is a full-stack, multimodal Generative AI application designed to decode complex, handwritten medical prescriptions. By leveraging advanced Vision LLMs, the app extracts crucial medication data and translates confusing medical abbreviations into simple, plain English instructions to prevent patient dosage errors.

##✨ Key Features
Multimodal OCR: Users can upload images of messy, handwritten prescriptions or dense lab reports.
Jargon Translation: Automatically decodes complex medical abbreviations (e.g., "Stat", "OD", "TDS") into easy-to-understand language.
Structured AI Processing: Utilizes Gemini 2.5 Flash's native JSON configuration to guarantee perfectly structured data extraction every time.
Secure Patient Database: Automatically logs all processed prescriptions into a local SQLite database, viewable via a dynamic, searchable administrative dashboard.
Modern UI/UX: Features a custom "Dark Mode Glassmorphism" frontend with Lottie animations and dynamic state loading.


##🛠️ The Tech Stack
Frontend User Interface: Streamlit (with injected Custom CSS & Streamlit-Lottie)
Backend API Bridge: Flask (Python)
Generative AI Engine: Google Gemini 2.5 Flash (Multimodal Vision)
Database & Analytics: SQLite & Pandas


##🧠 How It Works
The user uploads an image via the Streamlit frontend.
The image is securely routed via HTTP POST request to the Flask backend.
Flask communicates with the Gemini API, prompting it to perform OCR and structure the output into a strict JSON schema.
The backend permanently logs the extracted data (Medicine, Dosage, Frequency, Translation) into the SQLite database with an exact timestamp.
The parsed data is sent back to the frontend and displayed in an interactive dashboard.
Built as a functional prototype exploring the intersection of full-stack web development and Generative AI.
