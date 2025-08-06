import streamlit as st
from utils import rag_utils
import torch

def generate_answer(model, tokenizer, context, question, max_new_tokens=256):
    # Limit context tokens to avoid overflow
    max_context_tokens = 700
    context_tokens = tokenizer.encode(context, add_special_tokens=False)
    if len(context_tokens) > max_context_tokens:
        context_tokens = context_tokens[:max_context_tokens]
        context = tokenizer.decode(context_tokens, skip_special_tokens=True)

    # Refined prompt for direct answers
    prompt = (
        f"Answer the question using only the context below. "
        f"If the answer is not present in the context, say 'I do not know.'\n\n"
        f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"
    )

    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1024).to(model.device)
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            temperature=0.3,  # Lower temperature for factual answers
            top_p=0.9,
            do_sample=True
        )
    answer = tokenizer.decode(outputs[0], skip_special_tokens=True)

    # Extract only the part after 'Answer:'
    if "Answer:" in answer:
        answer = answer.split("Answer:")[-1].strip()
    return answer

def run(model, tokenizer):
    st.title("📄 Document Q&A Assistant")

    if "doc_chunks" not in st.session_state:
        st.session_state.doc_chunks = None
        st.session_state.doc_index = None

    uploaded_file = st.file_uploader("Upload a PDF or TXT file", type=["pdf", "txt"])

    if uploaded_file:
        if st.button("Process Document"):
            with st.spinner("Processing document..."):
                if uploaded_file.type == "application/pdf":
                    text = rag_utils.extract_text_from_pdf(uploaded_file)
                else:
                    text = uploaded_file.read().decode("utf-8")

                chunks = rag_utils.chunk_text(text)
                index, _ = rag_utils.create_faiss_index(chunks)
                st.session_state.doc_chunks = chunks
                st.session_state.doc_index = index

            st.success("Document processed successfully!")

    if st.session_state.doc_chunks:
        query = st.text_input("Ask a question about the document:")
        if st.button("Get Answer") and query.strip():
            with st.spinner("Finding answer..."):
                top_chunks = rag_utils.search_faiss(st.session_state.doc_index, query, st.session_state.doc_chunks)
                context = "\n".join(top_chunks)
                answer = generate_answer(model, tokenizer, context, query)
                st.markdown(f"**Answer:** {answer}")
