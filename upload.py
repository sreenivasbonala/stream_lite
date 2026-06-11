import streamlit as st

def upload_sequence():

    uploaded_file = st.file_uploader(
        "Upload FASTA File",
        type=["fasta", "fa", "txt"]
    )

    if uploaded_file:

        content = uploaded_file.read().decode("utf-8")

        sequence = "".join(
            line.strip()
            for line in content.splitlines()
            if not line.startswith(">")
        )

        return sequence.upper()

    return None