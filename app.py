from dotenv import load_dotenv
load_dotenv()


from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community. vectorstores import InMemoryVectorStore
import streamlit as st
from time import sleep

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")

if "vector_db" not in st.session_state:
    st.session_state.vector_db = None

if "messages" not in st.session_state:
    st.session_state.messages = []

def document_process(path):
    loader = PyPDFLoader(path)
    documents = loader.load()

    ## split documents into chunks
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(documents)

    ## create embeddings and vector store
    embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview")
    vector_store = InMemoryVectorStore.from_documents(chunks, embeddings)

    st.session_state.vector_db = vector_store
    st.session_state.document_uploaded = True


st.subheader("Document Q&A ChatBot - Ask Anything")

if "document_uploaded" not in st.session_state:
    st.session_state.document_uploaded = False

###document upload

if not st.session_state.document_uploaded:
    uploaded_file = st.file_uploader("Upload a PDF document", type="pdf")
    if uploaded_file is not None:
        with open("uploaded_document.pdf", "wb") as f:
            f.write(uploaded_file.getvalue())

        with st.spinner("Processing document..."):
            document_process("uploaded_document.pdf")

        st.markdown("Document processed successfully!")
        sleep(2)
        st.rerun()

if st.session_state.document_uploaded and st.session_state.vector_db:


    for message in st.session_state.messages:
        if message["role"] == "user":
            st.chat_message("user").markdown(message["content"])
        else:
            st.chat_message("AI").markdown(message["content"])

            
    query = st.chat_input("Ask a question about the document:")
    if query:

        st.session_state.messages.append({"role": "user", "content": query})

        st.chat_message("user").markdown(query)

        documents = st.session_state.vector_db.similarity_search(query=query, _k=2)
        context = ""
        for doc in documents:
            context = context + doc.page_content + "\n\n"

        prompt = f"""You are a helpful assistant and you should provide detailed and accurate answers based on the given context.\n\nContext: {context}\n\nQuestion: {query}"""
        answer = llm.invoke(prompt)


        st.session_state.messages.append({"role": "assistant", "content": answer.content})
        st.chat_message("AI").markdown(answer.content)
