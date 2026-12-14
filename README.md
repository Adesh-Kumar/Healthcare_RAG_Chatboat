# CareOps — Healthcare Knowledge & Operations Assistant

A Streamlit RAG application for answering questions from your organization's approved healthcare policy and operations documents. Knowledge is kept in six separate Pinecone namespaces: healthcare policies, medicine catalogue, shipment procedures, order management, customer documentation, and operational SOPs.

## Requirements

- Python 3.10+
- An OpenAI API key with access to the configured chat and embedding models
- A Pinecone API key and an existing dense Pinecone index

The default embedding model is `text-embedding-3-small`, which produces 1,536-dimensional vectors. Create the Pinecone index with dimension **1536** and metric **cosine**. The default chat model is the requested `gpt-6.2-sol`; set `OPENAI_MODEL` to a model enabled for your API account if that model name is unavailable to it.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Fill in `.env`, then start the application:

```powershell
streamlit run app.py
```

You can instead define the same keys in `.streamlit/secrets.toml`:

```toml
OPENAI_API_KEY = "..."
OPENAI_MODEL = "gpt-6.2-sol"
OPENAI_EMBEDDING_MODEL = "text-embedding-3-small"
PINECONE_API_KEY = "..."
PINECONE_INDEX = "healthcare-knowledge"
```

## Add knowledge

Choose a knowledge area in the sidebar and upload PDF, DOCX, TXT, Markdown, or CSV files. The app extracts text, creates overlapping chunks, embeds them with OpenAI, and upserts passages to the corresponding Pinecone namespace. Re-uploading the same filename replaces the same chunk IDs where chunk counts overlap; remove an old file's vectors from Pinecone when its chunk count decreases or when retiring a source.

Ask questions in the main chat and narrow retrieval to one or more areas. Answers must use retrieved excerpts, include source citations, and say when the indexed material does not establish an answer. Retrieval and chat requests are sent to OpenAI; extracted text and embeddings are sent to Pinecone.

The `knowledge_base/` directory contains one public-source reference document per area. These are general U.S.-focused reference materials, not your organization's approved policies or live order/catalogue data. Review them for your jurisdiction and workflows, add your approved internal rules and contacts, then upload the relevant documents to the matching area before relying on the assistant for operations.

## Operational notes

- Upload approved, de-identified reference material only. This starter app is not a HIPAA compliance control or an EHR/order-status integration.
- The answer model does not look up live orders, inventory, coverage, or shipment tracking; index approved reference documents for those subjects.
- Protect `.env`, API keys, and the Pinecone index with your organization's access controls and retention policy.
- Review model availability and Pinecone index configuration in your deployment environment before launching to staff or customers.
