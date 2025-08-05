# import os
# from dotenv import load_dotenv
# from langchain_community.document_loaders import PyPDFLoader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain.embeddings import OpenAIEmbeddings
# from langchain.vectorstores import FAISS
# from langchain.chains import RetrievalQA
# from langchain.llms import OpenAI

# load_dotenv()

# def create_vector_db():
#     loader = PyPDFLoader("C:/Users/DELL/Downloads/upma.pdf") # Replace with your data loader
#     documents = loader.load()
#     text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
#     chunks = text_splitter.split_documents(documents)
#     embeddings = OpenAIEmbeddings(openai_api_key=os.getenv("OPENAI_API_KEY"))
#     vector_db = FAISS.from_documents(chunks, embeddings)
#     return vector_db

# vector_db = create_vector_db()


# def create_rag_chain():
#     llm = OpenAI(openai_api_key=os.getenv("OPENAI_API_KEY"))
#     retriever = vector_db.as_retriever()
#     qa_chain = RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever)
#     return qa_chain
    
# rag_chain = create_rag_chain()


import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA

load_dotenv()

def create_vector_db():
    loader = PyPDFLoader("C:/Users/DELL/Downloads/CASE_STUDY_1(NSO)F.pdf")
    docs = loader.load()
    chunks = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200).split_documents(docs)
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    return FAISS.from_documents(chunks, embeddings)

vector_db = create_vector_db()

def create_rag_chain():
    llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash",temperature=0.7)
    retriever = vector_db.as_retriever()
    return RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever)

rag_chain = create_rag_chain()

