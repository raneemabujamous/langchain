# wiki_qa.py
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.retrievers import WikipediaRetriever
from langchain.chains import RetrievalQA

load_dotenv()  # reads .env with OPENAI_API_KEY=...

# 1) Build a retriever over Wikipedia
retriever = WikipediaRetriever(
    top_k_results=3,              # how many pages to fetch
    doc_content_chars_max=3000,   # how much text per page to keep
)
print("retriever:",retriever)
# 2) Your LLM
llm = ChatOpenAI(model="gpt-4o-mini")

# 3) Plug retriever into a QA chain
qa = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    chain_type="stuff",   # simple, effective for short contexts
    return_source_documents=True
)

# 4) Ask a question
question = "2023 Cricket World Cup"
out = qa.invoke({"query": question})
print("out:",out)
print("\nAnswer:\n", out["result"])
print("\nSources:")
for i, d in enumerate(out["source_documents"], 1):
    meta = d.metadata or {}
    print(f"{i}. {meta.get('title', 'Unknown Title')} — {meta.get('source', 'Wikipedia')}")
