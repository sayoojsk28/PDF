import streamlit as st
import requests


st.set_page_config(page_title="TXT/DOCX to pdf converter")

st.title("TXT/DOCX to PDF CONVERTER")

uploaded_file=st.file_uploader("Upload TXT or DOCX file",type=["txt","docx"])

if uploaded_file is not None:
    st.success("File Uploaded:" + uploaded_file.name)

if st.button("Convert to PDF"):
    url= "http://127.0.0.1:8000/SentDocx"

    files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                uploaded_file.type
            )
        }
    
    response = requests.post(url, files=files)

    if response.status_code == 200:

        st.success("PDF Ready!")

        pdf_name = uploaded_file.name.rsplit(".", 1)[0] + ".pdf"

        st.download_button(
            label=" Download PDF",
            data=response.content,
            file_name=pdf_name,
            mime="application/pdf"
            )

    else:
        st.error("Error: " + response.text)