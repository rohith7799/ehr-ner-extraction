import streamlit as st
from transformers import pipeline, AutoTokenizer, AutoModelForTokenClassification

# Load NER model (biomedical domain)
@st.cache_resource
def load_model():
    tokenizer = AutoTokenizer.from_pretrained("judithrosell/PubMedBERT_BC5CDR_NER_new", model_max_length=512)
    model = AutoModelForTokenClassification.from_pretrained("judithrosell/PubMedBERT_BC5CDR_NER_new")
    return pipeline("ner", model=model, tokenizer=tokenizer, aggregation_strategy="none")

ner_pipeline = load_model()

# ---------- Cleaning Function ----------
def cleaning(x):
    a = []
    for i in x[0].split(','):
        if '#' in i:
            i = i.replace('#', '')
            i = i.replace(' ', '')
        a.append(i.strip())
    return ', '.join(set(a))

# Streamlit UI
st.title("🩺 Biomedical NER: Disease & Drug Extractor")
st.markdown("Enter an **EHR transcript** below, and the model will extract **diseases** and **drugs**.")

# User input (give it a unique key)
text = st.text_area("Paste EHR Transcript Here:", height=250, key="ehr_input")

if st.button("Extract Entities", key="extract_btn"):
    if text.strip():
        result = ner_pipeline(text)

        # ---------- Disease extraction ----------
        diseases = []
        for entity in result:
            if entity["entity"] == "B-Disease":
                diseases.append(entity["word"])
            elif entity["entity"] == "I-Disease" and diseases:
                diseases[-1] += f" {entity['word']}"
        if diseases:
            diseases_cleaned = cleaning([', '.join(diseases)])
        else:
            diseases_cleaned = ""

        # ---------- Chemical/Drug extraction ----------
        chemicals = []
        for entity in result:
            if entity["entity"] == "B-Chemical":
                chemicals.append(entity["word"])
            elif entity["entity"] == "I-Chemical" and chemicals:
                chemicals[-1] += f" {entity['word']}"
        if chemicals:
            chemicals_cleaned = cleaning([', '.join(chemicals)])
        else:
            chemicals_cleaned = ""

        # ---------- Display results ----------
        st.subheader("🦠 Diseases Found:")
        if diseases_cleaned:
            st.write(diseases_cleaned)
        else:
            st.write("No diseases detected.")

        st.subheader("💊 Drugs / Chemicals Found:")
        if chemicals_cleaned:
            st.write(chemicals_cleaned)
        else:
            st.write("No drugs detected.")

        # ---------- Extra button to show raw full entities ----------
        if st.button("Show Full Extracted Entities (BIO format)", key="show_entities_btn"):
            st.json(result)

    else:
        st.warning("Please enter some text first.")
