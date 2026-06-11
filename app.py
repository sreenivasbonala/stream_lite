import streamlit as st
from upload import upload_sequence
from bioinfo import sequence_length, nucleotide_counts
from gc_content import calculate_gc

st.set_page_config(
    page_title="Bioinformatics Dashboard",
    layout="wide"
)

st.title("🧬 Bioinformatics Dashboard")

sequence = upload_sequence()

if sequence:

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Sequence Length", sequence_length(sequence))

    with col2:
        st.metric("GC Content (%)", f"{calculate_gc(sequence):.2f}")

    st.subheader("Nucleotide Counts")
    st.json(nucleotide_counts(sequence))
else:
    st.info("Upload a FASTA file to begin.")