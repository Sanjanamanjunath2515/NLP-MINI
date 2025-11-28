📌 Project Title

Text Extraction from Image using OCR and NLP


---

📖 Project Description

This project is a Python-based desktop application that extracts text from images using Tesseract OCR.
The user can upload an image through a simple GUI developed using Tkinter, and the extracted text is displayed instantly.
It demonstrates the integration of Computer Vision (OCR) and Natural Language Processing (NLP) to automate text retrieval from images such as scanned documents, printed pages, and photos.

This tool helps convert non-editable images into editable digital text.


---

⚙️ Installation Instructions

✔ Step 1: Install Python

Download and install Python from:
https://www.python.org/

Ensure “Add Python to PATH” is checked.


---

✔ Step 2: Install Required Python Libraries

Open VS Code Terminal or Command Prompt inside your project folder and run:

pip install pillow
pip install pytesseract
pip install tk


---

✔ Step 3: Install Tesseract OCR Engine

Download from:
https://github.com/UB-Mannheim/tesseract/wiki

Install it and note the installation path (example):

C:\Program Files\Tesseract-OCR\tesseract.exe


---

✔ Step 4: Configure Tesseract Path in Code

In your Python file:

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


---

▶️ How to Run the Project

1. Open your project folder in VS Code.


2. Create a file named main.py.


3. Paste the project code into the file.


4. Open terminal and run:



python main.py

5. A GUI window will open.


6. Click Upload Image → select an image.


7. Click Extract Text → extracted text will appear on the right.




---

📦 Modules Explanation

1. Tkinter (GUI Module)

Creates application window

Provides buttons (Upload, Extract)

Displays image using Label

Shows extracted text using Text widget


2. Pillow (PIL) (Image Processing Module)

Opens and resizes images

Converts them to formats suitable for OCR

Displays images inside GUI


3. pytesseract (OCR Module)

Connects Python to the Tesseract OCR engine

Converts image pixels → text

Extracts readable text from uploaded images


4. Tesseract OCR Engine

Actual backend engine for character recognition

Scans images and detects text

Supports multiple languages



---

⭐ Features

Simple and user-friendly GUI

Upload any image (JPG, PNG, JPEG, BMP)

Displays image preview

Extracts text instantly

Supports basic NLP pipeline

No internet required


📊 Future Enhancements

Handwritten text extraction

Support for multiple languages

Image preprocessing to improve accuracy

Export text as PDF or Word

Batch processing (multiple images at once)

Add translation / summarization using NLP



---

🎯 Summary

This project demonstrates how OCR and NLP can be combined to automate text extraction from images using Python.
It is simple to run, light-weight, and showcases a practical real-world use case for document digitization.
