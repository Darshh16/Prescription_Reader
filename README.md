# Prescription Reader & WhatsApp Sender

A Python-based desktop application that uses Optical Character Recognition (OCR) to extract text from prescription images and allows users to easily share the extracted information via WhatsApp.

![Python](https://img.shields.io/badge/python-v3.7+-blue.svg)
![OpenCV](https://img.shields.io/badge/opencv-4.0+-green.svg)
![Tesseract](https://img.shields.io/badge/tesseract-OCR-orange.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🌟 Features

- **📸 Image Upload**: Support for multiple image formats (JPG, PNG, BMP, TIFF)
- **🔍 OCR Text Extraction**: Advanced text recognition using Tesseract OCR
- **🔧 Image Preprocessing**: Automatic image enhancement for better OCR accuracy
- **📱 WhatsApp Integration**: Direct sharing via WhatsApp Web
- **📋 Copy to Clipboard**: Easy text copying functionality
- **🎨 User-friendly GUI**: Clean and intuitive interface
- **⚕️ Medical Text Optimized**: Configured for better recognition of medical terminology

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- Tesseract OCR installed on your system

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/prescription-reader.git
   cd PRESCRIPTION_READER
   ```

2. **Install required Python packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Tesseract OCR**

   **Windows:**
   - Download from [GitHub releases](https://github.com/tesseract-ocr/tesseract/releases)
   - Install and add to system PATH
   - Or use: `winget install UB-Mannheim.TesseractOCR`

   **Linux (Ubuntu/Debian):**
   ```bash
   sudo apt update
   sudo apt install tesseract-ocr
   ```

   **macOS:**
   ```bash
   brew install tesseract
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

## 📦 Dependencies

Create a `requirements.txt` file with:

```
opencv-python==4.8.1.78
pytesseract==0.3.10
Pillow==10.0.1
numpy==1.24.3
```

## 🖥️ Usage

### Step-by-Step Guide

1. **Launch the Application**
   ```bash
   python main.py
   ```

2. **Upload Prescription Image**
   - Click "📁 Select Prescription Image"
   - Choose your prescription image file
   - Supported formats: JPG, JPEG, PNG, BMP, TIFF

3. **Extract Text**
   - Click "🔍 Extract Text" to perform OCR
   - The app will automatically preprocess the image for better results
   - Extracted text will appear in the text area

4. **Edit Text (Optional)**
   - Review and edit the extracted text if needed
   - The text area is fully editable

5. **Share via WhatsApp**
   - Enter recipient's phone number (with country code, e.g., +91XXXXXXXXXX)
   - Click "📱 Send via WhatsApp"
   - WhatsApp Web will open with the message pre-filled

6. **Copy Text**
   - Click "📋 Copy Text" to copy the extracted text to clipboard

## 🛠️ Configuration

### Image Preprocessing Options

The app includes automatic image preprocessing which can be toggled:

- **Denoising**: Removes image noise
- **Adaptive Thresholding**: Improves text contrast
- **Morphological Operations**: Cleans up text edges

### OCR Optimization

The application is optimized for medical text recognition with:
- Custom character whitelist for medical terminology
- Page segmentation mode optimized for text blocks
- OCR Engine Mode set for best accuracy

## 📱 WhatsApp Integration

The app uses WhatsApp Web API to send messages:
- Requires active internet connection
- WhatsApp Web session must be active in browser
- Automatically formats message with prescription details

## 🔧 Troubleshooting

### Common Issues

**Tesseract Not Found Error:**
- Ensure Tesseract is installed and added to system PATH
- On Windows, typical installation path: `C:\Program Files\Tesseract-OCR`

**Poor OCR Results:**
- Ensure good image quality and lighting
- Try enabling image preprocessing
- Use images with clear, legible text
- Avoid blurry or low-resolution images

**WhatsApp Not Opening:**
- Check internet connection
- Ensure WhatsApp Web is accessible in your browser
- Verify phone number format (include country code)

### Error Messages

| Error | Solution |
|-------|----------|
| "No image selected" | Upload an image first |
| "Tesseract OCR is not installed" | Install Tesseract OCR |
| "Could not load image" | Check image file format and integrity |
| "No text could be extracted" | Try image preprocessing or use clearer image |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

### Code Style

- Follow PEP 8 guidelines
- Add comments for complex functions
- Keep functions focused and small

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) for the OCR engine
- [OpenCV](https://opencv.org/) for image processing
- [PIL/Pillow](https://pillow.readthedocs.io/) for image handling
- [Tkinter](https://docs.python.org/3/library/tkinter.html) for the GUI framework

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Troubleshooting](#-troubleshooting) section
2. Search existing [Issues](https://github.com/yourusername/prescription-reader/issues)
3. Create a new issue with detailed description

## 🔄 Version History

- **v1.0.0** - Initial release
  - Basic OCR functionality
  - WhatsApp integration
  - Image preprocessing
  - GUI interface

## 🚀 Future Enhancements

- [ ] Support for multiple languages
- [ ] Batch processing of multiple images
- [ ] Save extracted text to file
- [ ] Integration with other messaging platforms
- [ ] Mobile app version
- [ ] Cloud OCR service integration
- [ ] Prescription format templates

---

**⚠️ Disclaimer:** This application is for educational and convenience purposes only. Always verify extracted medical information with healthcare professionals. The accuracy of OCR depends on image quality and may not be 100% reliable for critical medical information.
