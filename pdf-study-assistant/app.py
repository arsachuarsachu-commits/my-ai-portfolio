import streamlit as st
from pypdf import PdfReader
import re

st.set_page_config(
    page_title="AI PDF Study Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 PDF Study Assistant")
st.caption("Turn a PDF into readable notes and revision flashcards.")

def extract_pdf_text(uploaded_file):
    reader = PdfReader(uploaded_file)
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    return "\n".join(pages).strip()

def split_sentences(text):
    cleaned = re.sub(r"\s+", " ", text)
    parts = re.split(r"(?<=[.!?])\s+", cleaned)
    return [part.strip() for part in parts if len(part.strip()) >= 35]

uploaded_file = st.file_uploader("Upload a text-based PDF", type=["pdf"])

if uploaded_file:
    try:
        with st.spinner("Reading your PDF..."):
            full_text = extract_pdf_text(uploaded_file)

        if not full_text:
            st.error("No selectable text was found. This PDF may be scanned; OCR is not included in this version.")
            st.stop()

        sentences = split_sentences(full_text)
        st.success(f"PDF processed. Extracted {len(full_text):,} characters.")

        notes_tab, cards_tab, text_tab = st.tabs(
            ["📖 Study Notes", "🗂️ Flashcards", "📄 Extracted Text"]
        )

        with notes_tab:
            st.subheader("Key points from the document")
            if sentences:
                for number, sentence in enumerate(sentences[:40], start=1):
                    st.markdown(f"**{number}.** {sentence}")
            else:
                st.info("Not enough sentence text was found to create notes.")

            st.download_button(
                "Download notes as TXT",
                data="\n\n".join(sentences[:40]),
                file_name="study_notes.txt",
                mime="text/plain"
            )

        with cards_tab:
            if sentences:
                if "card_index" not in st.session_state:
                    st.session_state.card_index = 0

                index = st.session_state.card_index % len(sentences)
                st.caption(f"Card {index + 1} of {len(sentences)}")
                st.markdown("### Review this point")
                st.info(sentences[index])

                col1, col2 = st.columns(2)
                with col1:
                    if st.button("⬅ Previous", use_container_width=True):
                        st.session_state.card_index = (index - 1) % len(sentences)
                        st.rerun()
                with col2:
                    if st.button("Next ➡", use_container_width=True):
                        st.session_state.card_index = (index + 1) % len(sentences)
                        st.rerun()
            else:
                st.info("No flashcards available for this PDF.")

        with text_tab:
            st.text_area("Extracted PDF text", full_text, height=450)

    except Exception as error:
        st.error(f"Could not read this PDF: {error}")
else:
    st.info("Choose a PDF above to begin.")
    st.markdown(
        "This starter version extracts text and organizes it into revision points. "
        "It does not call a generative-AI model yet."
    )
