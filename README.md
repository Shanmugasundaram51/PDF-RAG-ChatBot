📄 PDF RAG Q&A Chatbot

An AI-powered PDF Question & Answer Chatbot built using Retrieval-Augmented Generation (RAG), LangChain, Google Gemini, and Streamlit.

This application allows users to upload a PDF document and ask questions about its content. It retrieves the most relevant information from the uploaded document using vector embeddings and generates accurate, context-aware responses using Google's Gemini LLM.

🚀 Features
PDF Upload: Upload PDF documents directly through the Streamlit interface.
Document Processing: Extracts text from PDFs using LangChain's PyPDFLoader.
Text Chunking: Splits documents into smaller chunks using RecursiveCharacterTextSplitter.
Semantic Search: Uses Google Gemini embeddings to find relevant document content.
RAG-based Question Answering: Generates responses based on retrieved document context.
Conversational Interface: Maintains chat history throughout the session.
Interactive UI: Simple and user-friendly interface built with Streamlit.
🛠️ Tech Stack
Technology	Purpose
Python	Core programming language
Streamlit	Web application interface
LangChain	RAG pipeline and document processing
Google Gemini 2.5 Flash	LLM for generating answers
Gemini Embeddings	Text embedding generation
PyPDFLoader	PDF text extraction
InMemoryVectorStore	Vector storage and similarity search
python-dotenv	Environment variable management
🧠 How It Works

The project follows a Retrieval-Augmented Generation (RAG) workflow.

Upload PDF: The user uploads a PDF document through the Streamlit application.
Text Extraction: PyPDFLoader extracts text from the PDF.
Text Splitting: The extracted text is divided into smaller chunks using a recursive character text splitter.
Embedding Generation: Google Gemini embedding models convert text chunks into vector representations.
Vector Storage: The generated embeddings are stored in an in-memory vector store.
User Query: The user asks a question related to the uploaded PDF.
Similarity Search: The vector store retrieves the most relevant chunks based on semantic similarity.
Answer Generation: The retrieved context and user question are passed to Gemini 2.5 Flash.
Response: The chatbot generates and displays a context-aware answer.
📂 Project Structure
text
PDF-RAG-Chatbot/
│
├── app.py                  # Main Streamlit application
├── .env                    # API key configuration
├── .gitignore              # Files excluded from Git
├── requirements.txt         # Project dependencies
└── README.md               # Project documentation

⚙️ Installation & Setup
1. Clone the Repository
bash
git clone https://github.com/your-username/your-repository-name.git

2. Navigate to the Project Directory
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

5. Configure Google API Key

Create a .env file in the project root directory:

env
GOOGLE_API_KEY=your_google_api_key


Get your API key from Google AI Studio.

6. Run the Application
bash
streamlit run app.py


The application will open in your browser.

📦 Dependencies

You can create a requirements.txt file with the following packages:

text
streamlit
python-dotenv
langchain
langchain-community
langchain-text-splitters
langchain-google-genai
pypdf

🔍 Example Use Case

Imagine uploading a research paper, technical documentation, or an educational PDF.

You can ask questions such as:

What is the main objective of this document?
Summarize the key concepts discussed.
Explain a particular topic in simple terms.
What are the important findings mentioned in the document?
Compare two concepts discussed in the PDF.

The chatbot retrieves relevant information from the uploaded document and uses it to generate answers.

🔮 Future Enhancements
Support multiple PDF uploads.
Add source citations with page numbers.
Implement persistent vector storage using FAISS or ChromaDB.
Improve conversational memory.
Add support for DOCX and TXT files.
Deploy the application using Streamlit Community Cloud.
👨‍💻 Author

Your Name

If you find this project useful, consider giving the repository a ⭐ on GitHub!

Built with Python, LangChain, Google Gemini, and Streamlit.
