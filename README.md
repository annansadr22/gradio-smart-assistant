# Gradio Gemini Smart Assistant

A simple, fast, and interactive smart assistant web application built with Python, Gradio, and the Google GenAI SDK. 

This application uses the `gemini-2.5-flash` model to provide quick answers to user prompts through a clean web interface.

## Prerequisites

- Python 3.x
- A Google Gemini API Key

## Setup & Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd gradio-gemini
   ```

2. **Set up a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API Key:**
   Create a `.env` file in the root directory and add your Gemini API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

## Running the Application

Execute the following command to start the app:

```bash
python app.py
```

The Gradio interface will launch in your default web browser (typically accessible at `http://127.0.0.1:7860`).

---

## Interface Screenshot

![Smart Assistant Interface](screenshot.png)
