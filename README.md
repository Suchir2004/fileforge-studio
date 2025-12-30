# FileForge Studio 🛠️
> *Master Your Files. No Cloud Required.*
"Don't just save files. Forge them."

"The Ultimate Tool for Digital Craftsmanship."

### Step 1: Create the File

1. Go to `D:\PROJECT\`.
2. Create a new file named **`README.md`** (make sure the extension is `.md`, not `.txt`).
3. Open it with Notepad (or VS Code) and paste the code below.

### Step 2: The Content (Copy & Paste)

```markdown
# FileForge Studio 🛠️

**FileForge Studio** is a powerful, local-first web application for processing images and documents. Built with **Flask** and **TailwindCSS**, it provides a professional interface for converting, resizing, filtering, and merging files without relying on external cloud services.

## ✨ Features

### 🖼️ Image Studio
* **Format Conversion:** Convert between JPG, PNG, WEBP, and PDF.
* **Advanced Cropping:** Interactive, visual cropping tool using *Cropper.js*.
* **Filters:** Apply Grayscale, Blur, and Sharpen effects instantly.
* **Smart Resizing:** High-quality resizing with aspect ratio preservation.
* **Batch Merging:** Combine multiple images into a single PDF file.

### 📄 Document Hub
* **PDF to Word:** Convert PDF documents into editable `.docx` files.
* **Word to PDF:** Convert `.docx` files back to professional PDFs (Requires MS Word on Windows).

## 🚀 Technology Stack
* **Backend:** Python 3.11+, Flask
* **Frontend:** HTML5, TailwindCSS (CDN), HTMX (for SPA-like feel)
* **Processing:** Pillow (Images), PDF2Docx, Docx2PDF, Img2PDF
* **UI Libraries:** Cropper.js, FontAwesome

## 🛠️ Installation & Setup

Follow these steps to run the studio locally on your machine.

### Prerequisites
* Python 3.10 or higher (Python 3.11 Recommended)
* Microsoft Word (Only required for DOCX -> PDF conversion)

### 1. Clone the Repository
```bash
git clone [https://github.com/Suchir2004/fileforge-studio.git](https://github.com/Suchir2004/fileforge-studio.git)
cd fileforge-studio

```

### 2. Create a Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate

```

### 3. Install Dependencies

```bash
pip install -r requirements.txt

```

### 4. Run the Application

```bash
python run.py

```

Open your browser and navigate to: `http://127.0.0.1:5000`

## 📂 Project Structure

```
fileforge-studio/
├── app/
│   ├── converters/      # Logic for Image/Doc processing
│   ├── static/          # Uploads & Processed files
│   ├── templates/       # HTML Frontend
│   ├── __init__.py      # App Factory
│   └── routes.py        # Controller Logic
├── config.py            # Configuration settings
├── run.py               # Entry point
└── requirements.txt     # Python dependencies

```

## 📝 License

This project is open-source and available for personal and educational use.

```

### Step 3: Push it to GitHub
Once you have saved the file, go back to your terminal (`D:\PROJECT\`) and run these three commands to upload it:

```bash
git add README.md
git commit -m "Add project documentation"
git push

```

Now, refresh your GitHub repository page. You will see the beautiful documentation displayed right on the front page!
