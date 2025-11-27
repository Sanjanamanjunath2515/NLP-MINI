import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import pytesseract

# Set the path to Tesseract executable
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def upload_image():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp")]
    )

    if not file_path:
        return

    global img
    img = Image.open(file_path)

    img_resized = img.resize((350, 350))
    tk_img = ImageTk.PhotoImage(img_resized)
    image_label.config(image=tk_img)
    image_label.image = tk_img

    text_output.delete("1.0", tk.END)
    text_output.insert(tk.END, "Image uploaded. Click Extract Text.")

def extract_text():
    if img is None:
        text_output.insert(tk.END, "\nPlease upload an image first!")
        return

    text = pytesseract.image_to_string(img)
    text_output.delete("1.0", tk.END)
    text_output.insert(tk.END, text)

app = tk.Tk()
app.title("Image Text Extractor (OCR)")
app.geometry("900x500")

img = None

upload_btn = tk.Button(app, text="Upload Image", command=upload_image, font=("Arial", 12))
upload_btn.pack(pady=10)

extract_btn = tk.Button(app, text="Extract Text", command=extract_text, font=("Arial", 12))
extract_btn.pack(pady=10)

image_label = tk.Label(app)
image_label.pack(side="left", padx=20)

text_output = tk.Text(app, width=40, height=20, font=("Arial", 12))
text_output.pack(side="right", padx=20)

app.mainloop()
