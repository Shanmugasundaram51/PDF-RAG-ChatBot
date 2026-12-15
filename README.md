📄 PDF RAG Q&A Chatbot

An AI-powered chatbot that lets you chat with your PDF documents using Retrieval-Augmented Generation (RAG).

Upload a PDF, ask questions, and get intelligent, context-aware answers powered by Google Gemini, LangChain, and Streamlit.

✨ Features
📁 PDF Upload – Upload PDF documents directly through the application.
📖 Text Extraction – Extract document content using PyPDFLoader.
✂️ Text Chunking – Split documents into manageable chunks using LangChain.
🧠 Semantic Search – Retrieve relevant information using Google Gemini embeddings.
🤖 AI-Powered Answers – Generate contextual responses using Gemini 2.5 Flash.
💬 Chat Interface – Ask multiple questions and maintain conversation history.
⚡ Interactive UI – Simple and intuitive interface built with Streamlit.
🛠️ Tech Stack
Technology	Purpose
Python	Core programming language
Streamlit	Frontend and user interface
LangChain	RAG pipeline and document processing
Google Gemini 2.5 Flash	Large Language Model
Gemini Embeddings	Text embedding generation
PyPDFLoader	PDF text extraction
InMemoryVectorStore	Vector storage and retrieval
Python-dotenv	Environment variable management
🧠 RAG Workflow

The application follows a Retrieval-Augmented Generation workflow:

1. Document Upload

User uploads a PDF document.

2. Text Extraction

PyPDFLoader extracts text from the uploaded PDF.

3. Text Chunking

RecursiveCharacterTextSplitter divides the extracted text into smaller chunks.

4. Embedding Generation

Google Gemini Embeddings converts text chunks into vector representations.

5. Vector Storage

The embeddings are stored in an InMemoryVectorStore.

6. Semantic Retrieval

When a user asks a question, the vector store retrieves the most relevant document chunks.

7. Answer Generation

The retrieved context and user query are passed to Gemini 2.5 Flash.

8. Response

The chatbot generates a context-aware answer based on the retrieved document content.

📂 Project Structure
text
PDF-RAG-Chatbot/
│
├── app.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md

⚙️ Installation & Setup
1. Clone the Repository
bash
git clone https://github.com/your-username/your-repository-name.git

2. Navigate to the Project
bash
cd your-repository-name

3. Create a Virtual Environment
bash
python -m venv venv


Activate the environment:

Windows:

bash
venv\Scripts\activate


macOS / Linux:

bash
source venv/bin/activate

4. Install Dependencies
bash
pip install -r requirements.txt

5. Configure API Key

Create a .env file in the root directory.

Add your Google API key:

env
GOOGLE_API_KEY=your_google_api_key


Get your API key from Google AI Studio.

6. Run the Application
bash
streamlit run app.py


Open the local URL displayed in your terminal to access the chatbot.

📦 Requirements

Add the following dependencies to requirements.txt:

text
streamlit
python-dotenv
langchain
langchain-community
langchain-text-splitters
langchain-google-genai
pypdf

💡 Example Questions

After uploading a PDF, you can ask:

What is this document about?
Summarize the key points.
Explain the main concepts in simple terms.
What are the important findings?
Give me a summary of a specific topic.
🚀 Future Improvements
Support multiple PDF uploads.
Display source references and page numbers.
Integrate persistent vector databases such as FAISS or ChromaDB.
Improve conversational memory.
Support additional document formats such as DOCX and TXT.
Deploy the application online.
👨‍💻 Author

Your Name

If you find this project interesting, don't forget to ⭐ the repository!

<p align="center">
<b>Built with ❤️ using Python, LangChain, Google Gemini & Streamlit</b>
</p>
