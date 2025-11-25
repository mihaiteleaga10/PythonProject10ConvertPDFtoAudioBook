# PDF to Audiobook Python Script (Stable Version)

import PyPDF2
import pyttsx3
from tkinter import Tk, filedialog

# Initialize text-to-speech engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Choose voice (0=male, 1=female depending on system)
engine.setProperty('rate', 150)  # Speed of speech

# Open file dialog to select PDF
root = Tk()
root.withdraw()  # Hide the main window
file_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])

if file_path:
    pdf_file = open(file_path, 'rb')
    reader = PyPDF2.PdfReader(pdf_file)
    text = ''

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:  # Avoid errors on pages with no text
            text += page_text + '\n'

    pdf_file.close()

    if text.strip():
        print("Starting audiobook...")
        engine.say(text)
        engine.runAndWait()
    else:
        print("No readable text found in the PDF.")
else:
    print("No PDF file selected.")
