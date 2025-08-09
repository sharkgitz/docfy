from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import SentenceTransformerEmbeddings

# Load PDF document
loader = PyPDFLoader("docs/policy.pdf")
documents = loader.load()

# Create embeddings with SentenceTransformer
embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

# Build FAISS index
db = FAISS.from_documents(documents, embeddings)

# Save index locally
db.save_local("faiss_index")
print("✅ FAISS index saved.")
