from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.llms import HuggingFacePipeline
from transformers import pipeline

app = FastAPI()

class QueryRequest(BaseModel):
    documents: str
    questions: list[str]

# Initialize embeddings and load FAISS index with safe deserialization flag
embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)

# Setup your huggingface pipeline and llm
hf_pipeline = pipeline(
    "text2text-generation",
    model="google/flan-t5-base",
    device=-1  # CPU; use device=0 if you have a CUDA GPU
)
llm = HuggingFacePipeline(pipeline=hf_pipeline)

# Create your QA chain or however you combine LLM and FAISS (example)
from langchain.chains import RetrievalQA
qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=db.as_retriever())

@app.post("/hackrx/run")
async def hackrx_run(req: QueryRequest):
    try:
        question = req.questions[0]
        answer = qa_chain.invoke({"query": question})
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
