# StoryGen - AI Image to Story Generator

StoryGen is a web application that takes an image as input, understands its content using AI, and generates a creative story based on what's in the image. The generated story can be downloaded as a PDF.

---

## Features

- Upload any image and get a story generated strictly based on its content
- Choose from multiple genres: Cinematic, Thriller, Romantic, Children's Story, Motivational, Dark Fantasy
- Download the generated story as a formatted PDF
- Powered by BLIP-large for image understanding and TinyLlama for story generation

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend | FastAPI |
| Image Captioning | BLIP-large (Salesforce) |
| Story Generation | TinyLlama-1.1B-Chat |
| PDF Generation | ReportLab |
| Frontend | HTML, CSS, JavaScript |

---

## Project Structure

```
StoryGen/
├── main.py              # FastAPI backend, API endpoints
├── story_pipeline.py    # Image captioning + story generation logic
├── templates/
│   └── index.html       # Frontend UI
├── static/
│   └── style.css        # Styling
├── assets/              # Sample test images
├── uploads/             # Uploaded images (auto-created)
├── pdfs/                # Generated PDFs (auto-created)
└── requirements.txt     # Python dependencies
```

---

## Installation

**1. Clone the repository**
```bash
git clone https://github.com/AkshayaSakthi/Story-Gen.git
cd Story-Gen
```

**2. Install dependencies**
```bash
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install transformers pillow fastapi uvicorn python-multipart reportlab werkzeug accelerate
```

**3. Run the app**
```bash
uvicorn main:app --reload
```

**4. Open your browser**
```
http://127.0.0.1:8000
```

> **Note:** On first run, the app will download BLIP-large (~1.8GB) and TinyLlama (~2GB) models automatically. This is a one-time download.

---

## Usage

1. Open the app in your browser
2. Upload an image (jpg, png, etc.)
3. Select a genre
4. Click **Generate Story** and wait 1-2 minutes
5. Click **Download PDF** to save the story

---

## How It Works

1. **Image Captioning** — BLIP-large analyzes the uploaded image and generates a detailed description using multiple prompts
2. **Story Generation** — TinyLlama uses the image description to write a creative story strictly based on the image content
3. **PDF Export** — The story is formatted and exported as a downloadable A4 PDF using ReportLab
