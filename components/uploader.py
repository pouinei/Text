"""Document upload handling"""
import streamlit as st
from pathlib import Path
import PyPDF2


def upload_document(uploaded_file):
    """
    Handle document upload and extract text
    
    Args:
        uploaded_file: Streamlit UploadedFile object
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        file_ext = Path(uploaded_file.name).suffix.lower()
        
        if file_ext == ".txt":
            text = uploaded_file.read().decode("utf-8")
        
        elif file_ext == ".pdf":
            pdf_reader = PyPDF2.PdfReader(uploaded_file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
        
        elif file_ext in [".docx", ".doc"]:
            try:
                from docx import Document
                doc = Document(uploaded_file)
                text = "\n".join([para.text for para in doc.paragraphs])
            except ImportError:
                st.error("python-docx not installed. Please install it to read Word files.")
                return False
        
        else:
            st.error(f"Unsupported file type: {file_ext}")
            return False
        
        # Save to session state
        st.session_state.document = text
        st.session_state.document_name = uploaded_file.name
        return True
    
    except Exception as e:
        st.error(f"Error uploading document: {str(e)}")
        return False
