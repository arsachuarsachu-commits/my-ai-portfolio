# PDF Study Assistant

A Streamlit application that extracts text from an uploaded PDF and organizes it into revision points and flashcards.

## Features
- Upload a text-based PDF
- Extract selectable PDF text
- Display sentence-based study points
- Browse flashcards
- Download study notes as a TXT file

## Run locally
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   python -m streamlit run app.py
   ```

## Deployment on Streamlit Community Cloud
1. Sign in at https://share.streamlit.io/ using GitHub.
2. Create an app and select this repository.
3. Set the app file path to `pdf-study-assistant/app.py`.
4. Deploy. Streamlit will provide the public app URL.

## Current limitations
- This starter version uses sentence extraction, not a generative AI model.
- Scanned/image-only PDFs need OCR, which is not included.
- Sentence-based notes may include less important sentences; verify notes against the original PDF.
