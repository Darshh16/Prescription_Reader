import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import cv2
import pytesseract
from PIL import Image, ImageTk
import numpy as np
import webbrowser
import urllib.parse
import os
import re

class PrescriptionReaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Prescription Reader")
        self.root.geometry("800x700")
        self.root.configure(bg="#f0f0f0")
        
        # Variables
        self.image_path = None
        self.extracted_text = ""
        
        # Setup GUI
        self.setup_gui()
        
        # Check tesseract installation
        self.check_tesseract()
    
    def check_tesseract(self):
        """Check if tesseract is installed and configured"""
        try:
            pytesseract.get_tesseract_version()
        except Exception as e:
            messagebox.showwarning(
                "Tesseract Not Found", 
                "Tesseract OCR is not installed or not in PATH.\n"
                "Please install Tesseract OCR:\n"
                "- Windows: Download from GitHub and add to PATH\n"
                "- Linux: sudo apt install tesseract-ocr\n"
                "- Mac: brew install tesseract"
            )
    
    def setup_gui(self):
        """Setup the graphical user interface"""
        # Title
        title_label = tk.Label(
            self.root, 
            text="Digital Prescription Reader", 
            font=("Arial", 16, "bold"),
            bg="#f0f0f0"
        )
        title_label.pack(pady=10)
        
        # Image frame
        image_frame = tk.Frame(self.root, bg="#f0f0f0")
        image_frame.pack(pady=10)
        
        self.image_label = tk.Label(
            image_frame, 
            text="No image selected", 
            width=40, 
            height=15,
            bg="white",
            relief="sunken"
        )
        self.image_label.pack(side=tk.LEFT, padx=10)
        
        # Buttons frame
        buttons_frame = tk.Frame(self.root, bg="#f0f0f0")
        buttons_frame.pack(pady=10)
        
        # Upload button
        upload_btn = tk.Button(
            buttons_frame,
            text="📁 Select Prescription Image",
            command=self.upload_image,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 12),
            padx=20,
            pady=5
        )
        upload_btn.pack(side=tk.LEFT, padx=5)
        
        # Extract text button
        extract_btn = tk.Button(
            buttons_frame,
            text="🔍 Extract Text",
            command=self.extract_text,
            bg="#2196F3",
            fg="white",
            font=("Arial", 12),
            padx=20,
            pady=5
        )
        extract_btn.pack(side=tk.LEFT, padx=5)
        
        # Preprocessing options frame
        preprocess_frame = tk.LabelFrame(self.root, text="Image Preprocessing", bg="#f0f0f0")
        preprocess_frame.pack(pady=10, padx=20, fill="x")
        
        self.preprocess_var = tk.BooleanVar(value=True)
        preprocess_check = tk.Checkbutton(
            preprocess_frame,
            text="Apply image preprocessing (recommended)",
            variable=self.preprocess_var,
            bg="#f0f0f0"
        )
        preprocess_check.pack(anchor="w", padx=10, pady=5)
        
        # Text display frame
        text_frame = tk.LabelFrame(self.root, text="Extracted Text", bg="#f0f0f0")
        text_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        self.text_area = scrolledtext.ScrolledText(
            text_frame,
            height=10,
            font=("Arial", 11),
            wrap=tk.WORD
        )
        self.text_area.pack(fill="both", expand=True, padx=10, pady=10)
        
        # WhatsApp frame
        whatsapp_frame = tk.Frame(self.root, bg="#f0f0f0")
        whatsapp_frame.pack(pady=10)
        
        # Phone number input
        phone_label = tk.Label(whatsapp_frame, text="Phone Number:", bg="#f0f0f0")
        phone_label.pack(side=tk.LEFT, padx=5)
        
        self.phone_entry = tk.Entry(whatsapp_frame, width=20, font=("Arial", 11))
        self.phone_entry.pack(side=tk.LEFT, padx=5)
        self.phone_entry.insert(0, "+91")  # Default country code for India
        
        # WhatsApp button
        whatsapp_btn = tk.Button(
            whatsapp_frame,
            text="📱 Send via WhatsApp",
            command=self.send_whatsapp,
            bg="#25D366",
            fg="white",
            font=("Arial", 12),
            padx=20,
            pady=5
        )
        whatsapp_btn.pack(side=tk.LEFT, padx=10)
        
        # Copy button
        copy_btn = tk.Button(
            whatsapp_frame,
            text="📋 Copy Text",
            command=self.copy_text,
            bg="#FF9800",
            fg="white",
            font=("Arial", 12),
            padx=20,
            pady=5
        )
        copy_btn.pack(side=tk.LEFT, padx=5)
    
    def upload_image(self):
        """Upload and display prescription image"""
        file_path = filedialog.askopenfilename(
            title="Select Prescription Image",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff *.tif"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            self.image_path = file_path
            self.display_image(file_path)
    
    def display_image(self, image_path):
        """Display the selected image in the GUI"""
        try:
            # Load and resize image for display
            image = Image.open(image_path)
            image.thumbnail((300, 300), Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage
            photo = ImageTk.PhotoImage(image)
            
            # Update label
            self.image_label.configure(image=photo, text="")
            self.image_label.image = photo  # Keep a reference
            
        except Exception as e:
            messagebox.showerror("Error", f"Could not load image: {str(e)}")
    
    def preprocess_image(self, image_path):
        """Preprocess image for better OCR results"""
        try:
            # Read image
            img = cv2.imread(image_path)
            
            # Convert to grayscale
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Apply denoising
            denoised = cv2.fastNlMeansDenoising(gray)
            
            # Apply adaptive thresholding
            thresh = cv2.adaptiveThreshold(
                denoised, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                cv2.THRESH_BINARY, 11, 2
            )
            
            # Morphological operations to clean up
            kernel = np.ones((1, 1), np.uint8)
            processed = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
            
            return processed
            
        except Exception as e:
            print(f"Preprocessing error: {e}")
            return cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    
    def extract_text(self):
        """Extract text from the prescription image using OCR"""
        if not self.image_path:
            messagebox.showwarning("No Image", "Please select an image first.")
            return
        
        try:
            # Show processing message
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.END, "Processing image... Please wait...")
            self.root.update()
            
            # Preprocess image if option is selected
            if self.preprocess_var.get():
                processed_img = self.preprocess_image(self.image_path)
                # Configure tesseract for better medical text recognition
                custom_config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789.,-/:() '
                text = pytesseract.image_to_string(processed_img, config=custom_config)
            else:
                # Use original image
                text = pytesseract.image_to_string(Image.open(self.image_path))
            
            # Clean up the extracted text
            text = self.clean_text(text)
            
            # Display extracted text
            self.text_area.delete(1.0, tk.END)
            if text.strip():
                self.text_area.insert(tk.END, text)
                self.extracted_text = text
            else:
                self.text_area.insert(tk.END, "No text could be extracted from the image. Try:\n"
                                            "- Using a clearer image\n"
                                            "- Ensuring good lighting\n"
                                            "- Checking if the text is legible")
                
        except Exception as e:
            messagebox.showerror("OCR Error", f"Could not extract text: {str(e)}")
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.END, "Error occurred during text extraction.")
    
    def clean_text(self, text):
        """Clean and format the extracted text"""
        # Remove extra whitespace and empty lines
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        
        # Join lines with proper spacing
        cleaned_text = '\n'.join(lines)
        
        # Fix common OCR errors in medical context
        replacements = {
            '|': 'I',
            '0': 'O',  # In medicine names, 0 might be O
            '@': 'a',
            '§': 's',
        }
        
        for old, new in replacements.items():
            cleaned_text = cleaned_text.replace(old, new)
        
        return cleaned_text
    
    def send_whatsapp(self):
        """Send extracted text via WhatsApp Web"""
        phone = self.phone_entry.get().strip()
        text = self.text_area.get(1.0, tk.END).strip()
        
        if not phone:
            messagebox.showwarning("Phone Required", "Please enter a phone number.")
            return
        
        if not text:
            messagebox.showwarning("No Text", "No text to send. Please extract text first.")
            return
        
        # Clean phone number (remove spaces, dashes, etc.)
        phone = re.sub(r'[^\d+]', '', phone)
        
        # Format message for WhatsApp
        message = f"Prescription Details:\n\n{text}\n\n*Sent via Prescription Reader App*"
        
        # Create WhatsApp Web URL
        whatsapp_url = f"https://wa.me/{phone}?text={urllib.parse.quote(message)}"
        
        try:
            webbrowser.open(whatsapp_url)
            messagebox.showinfo("Success", "WhatsApp Web opened in your browser!")
        except Exception as e:
            messagebox.showerror("Error", f"Could not open WhatsApp: {str(e)}")
    
    def copy_text(self):
        """Copy extracted text to clipboard"""
        text = self.text_area.get(1.0, tk.END).strip()
        
        if not text:
            messagebox.showwarning("No Text", "No text to copy. Please extract text first.")
            return
        
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        messagebox.showinfo("Copied", "Text copied to clipboard!")

def main():
    # Create the main window
    root = tk.Tk()
    
    # Create and run the app
    app = PrescriptionReaderApp(root)
    
    # Start the GUI event loop
    root.mainloop()

if __name__ == "__main__":
    main()