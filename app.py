"""Healthcare Knowledge & Operations Assistant."""

from __future__ import annotations

import hashlib
import io
import os
import time
from typing import Any

import streamlit as st
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter

from ui import render_area_cards, render_chat_section_label, render_hero, render_styles, render_topbar

load_dotenv()

AREAS = {
    "Healthcare policies": "healthcare_policies",
    "Medicine catalogue": "medicine_catalogue",
    "Shipment procedures": "shipment_procedures",
    "Order management": "order_management",
    "Customer documentation": "customer_documentation",
    "Operational SOPs": "operational_sops",
}
EMBEDDING_MODEL = os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")
CHAT_MODEL = os.getenv("OPENAI_MODEL", "gpt-6.2-sol")
CHUNK_SIZE = 1100
CHUNK_OVERLAP = 180

st.set_page_config(page_title="CareOps | Knowledge Assistant", page_icon="✳️", layout="wide")


def secret(name: str, default: str = "") -> str:
    try:
        return str(st.secrets.get(name, os.getenv(name, default)))
    except Exception:
        return os.getenv(name, default)


def clients():
    from openai import OpenAI
    from pinecone import Pinecone

    api_key, pinecone_key, index_name = secret("OPENAI_API_KEY"), secret("PINECONE_API_KEY"), secret("PINECONE_INDEX")
    if not api_key or not pinecone_key or not index_name:
        raise ValueError("Add OPENAI_API_KEY, PINECONE_API_KEY, and PINECONE_INDEX to .env or Streamlit secrets.")
    return OpenAI(api_key=api_key), Pinecone(api_key=pinecone_key).Index(index_name)


def extract_text(filename: str, data: bytes) -> str:
    suffix = filename.lower().rsplit(".", 1)[-1]
    if suffix in {"txt", "md", "csv"}:
        return data.decode("utf-8-sig", errors="replace")
    if suffix == "pdf":
        from pypdf import PdfReader

        return "\n".join(page.extract_text() or "" for page in PdfReader(io.BytesIO(data)).pages)
    if suffix == "docx":
        from docx import Document

        return "\n".join(p.text for p in Document(io.BytesIO(data)).paragraphs)
    raise ValueError("Supported formats are PDF, DOCX, TXT, Markdown, and CSV.")


def chunk_text(text: str, size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[str]:
    if not text.strip():
        return []
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=overlap,
    )
    return splitter.split_text(text)


def ingest(files: list[Any], area: str) -> tuple[int, int]:
    from langchain_core.documents import Document
    from langchain_openai import OpenAIEmbeddings
    from langchain_pinecone import PineconeVectorStore

    api_key = secret("OPENAI_API_KEY")
    pinecone_key = secret("PINECONE_API_KEY")
    index_name = secret("PINECONE_INDEX")
    if not api_key or not pinecone_key or not index_name:
        raise ValueError("Add OPENAI_API_KEY, PINECONE_API_KEY, and PINECONE_INDEX to .env or Streamlit secrets.")

    embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL, api_key=api_key)
    total, skipped = 0, 0
    for uploaded in files:
        try:
            text = extract_text(uploaded.name, uploaded.getvalue())
            chunks = chunk_text(text)
            if not chunks:
                skipped += 1
                continue
            uploaded_at = int(time.time())
            documents = [
                Document(
                    id=hashlib.sha256(f"{area}:{uploaded.name}:{number}".encode()).hexdigest()[:20],
                    page_content=chunk,
                    metadata={
                        "source": uploaded.name,
                        "area": area,
                        "chunk": number,
                        "uploaded_at": uploaded_at,
                    },
                )
                for number, chunk in enumerate(chunks)
            ]
            PineconeVectorStore.from_documents(
                documents,
                embeddings,
                index_name=index_name,
                namespace=area,
                pinecone_api_key=pinecone_key,
                batch_size=64,
            )
            total += len(documents)
        except Exception as exc:
            st.error(f"Could not ingest **{uploaded.name}**: {exc}")
    return total, skipped


def retrieve(question: str, areas: list[str], top_k: int) -> list[dict[str, Any]]:
    client, index = clients()
    vector = client.embeddings.create(model=EMBEDDING_MODEL, input=[question]).data[0].embedding
    matches = []
    for area in areas:
        result = index.query(vector=vector, top_k=top_k, include_metadata=True, namespace=area)
        for match in result.matches:
            if match.metadata:
                matches.append({**match.metadata, "score": match.score})
    return sorted(matches, key=lambda item: item.get("score", 0), reverse=True)[:top_k]


def answer(question: str, sources: list[dict[str, Any]]) -> str:
    from openai import OpenAI

    client, _ = clients()
    evidence = "\n\n".join(
        f"[Source {i} | {s['area']} | {s['source']} | chunk {s['chunk']}]\n{s['text']}"
        for i, s in enumerate(sources, 1)
    )
    response = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": "You are CareOps, a healthcare knowledge and operations assistant. Answer only from the supplied retrieved excerpts. Cite supporting excerpts inline as [Source 1]. If evidence is missing, say you could not find this in the indexed documents and suggest the right team or document to check. Never invent clinical advice, medicine directions, policy rules, delivery promises, or order status. For urgent symptoms, tell the person to contact emergency services or a licensed clinician. Protect personal health information: do not request unnecessary identifiers. Separate sourced facts from practical suggestions. Be clear and concise."},
            {"role": "user", "content": f"Question: {question}\n\nRetrieved excerpts:\n{evidence or '(No matching excerpts found.)'}"},
        ],
    )
    return response.choices[0].message.content or "I could not generate an answer from the available information."


render_styles()
render_topbar()

with st.sidebar:
    st.markdown("## Knowledge library")
    st.caption("Add trusted reference material to the matching collection.")
    area_label = st.selectbox("Knowledge area", list(AREAS))
    uploads = st.file_uploader("Choose documents", type=["pdf", "docx", "txt", "md", "csv"], accept_multiple_files=True)
    if st.button("Index documents", type="primary", use_container_width=True, disabled=not uploads):
        with st.spinner("Extracting, embedding, and indexing documents…"):
            count, skipped = ingest(uploads or [], AREAS[area_label])
        if count:
            st.success(f"Indexed {count} passages in {area_label}.")
        if skipped:
            st.warning(f"Skipped {skipped} empty document(s).")
    st.divider()
    st.markdown("#### Retrieval settings")
    top_k = st.slider("Evidence passages", 3, 10, 6)
    st.caption(f"Chat model: `{CHAT_MODEL}`\n\nEmbeddings: `{EMBEDDING_MODEL}`")
    st.divider()
    st.caption("Only upload approved, de-identified material. Indexing stores document text in your configured Pinecone index.")

render_hero()
render_area_cards()
render_chat_section_label()
area_filter = st.multiselect("Search in", list(AREAS), default=list(AREAS), label_visibility="collapsed", placeholder="Choose knowledge areas")
if "messages" not in st.session_state:
    st.session_state.messages = []
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            with st.expander(f"Sources ({len(message['sources'])})"):
                for i, source in enumerate(message["sources"], 1):
                    st.markdown(f"**[Source {i}] {source['source']}** · {source['area']} · passage {source['chunk']}")
                    st.caption(source["text"])

question = st.chat_input("Ask a question about a policy, medicine, order, or procedure…")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        try:
            selected = [AREAS[name] for name in area_filter]
            with st.spinner("Finding relevant guidance…"):
                passages = retrieve(question, selected, top_k) if selected else []
                reply = answer(question, passages)
            st.markdown(reply)
            if passages:
                with st.expander(f"Sources ({len(passages)})"):
                    for i, source in enumerate(passages, 1):
                        st.markdown(f"**[Source {i}] {source['source']}** · {source['area']} · passage {source['chunk']} · relevance {source['score']:.2f}")
                        st.caption(source["text"])
            st.session_state.messages.append({"role": "assistant", "content": reply, "sources": passages})
        except Exception as exc:
            st.error(str(exc))
            st.info("Check your API keys, Pinecone index, network access, and configured model name.")
