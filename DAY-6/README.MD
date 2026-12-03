Day 6 — Smartphone Showroom AI Assistant
Workflows, Planning and LangGraph
This project extends the Day 5 Smartphone Showroom PDF Retrieval-Augmented Generation (RAG) assistant. It uses a LangGraph workflow to classify customer messages and route them to the correct branch.
Features
- Upload a Smartphone Showroom knowledge PDF from Day 5.
- Extract text from PDF pages using PyMuPDF.
- Use Tesseract OCR when a page has no extractable text.
- Split extracted text into overlapping chunks.
- Generate embeddings with all-MiniLM-L6-v2.
- Store and search vectors with FAISS.
- Use Groq through LangChain's ChatGroq.
- Classify messages into FAQ, order, or other intents.
- Route messages through a LangGraph conditional workflow.
- Use a focused FAQ agent for PDF-grounded answers.
- Use a focused request agent for purchase enquiries and store-demo requests.
- Save complete requests to a local JSONL file as pending demo records.
- Display the LangGraph workflow and save test execution traces.
Workflow
Customer message
      |
      v
Intent classifier
      |
      +---- FAQ ----> FAQ agent ----> PDF / FAISS retrieval ----> Answer
      |
      +---- Order --> Request agent -> Collect required details -> Local demo log
      |
      +---- Other -------------------------------> Welcome response
Project files
Smartphone_Showroom_Day6/
├── Smartphone_Showroom_Day6_LangGraph.ipynb
└── README.md
Requirements
The notebook installs its Python dependencies in Google Colab:
- pymupdf
- sentence-transformers
- faiss-cpu
- numpy
- groq
- pytesseract
- pillow
- langgraph
- langchain
- langchain-groq
It also installs the Tesseract OCR executable.
How to run
1. Download or clone this repository.
2. Open Smartphone_Showroom_Day6_LangGraph.ipynb in Google Colab.
3. Run the installation cell.
4. Upload your Day 5 Smartphone Showroom knowledge PDF when prompted.
5. Configure GROQ_API_KEY in Colab Secrets, or enter it securely when prompted.
6. Run the notebook cells from top to bottom.
7. Review the generated LangGraph diagram and branch test results.
8. Run the optional interactive chatbot cell to try your own questions.
Local demo request file
When a complete purchase enquiry or store-demo request is submitted, the notebook appends it to:

smartphone_demo_requests.jsonl

Each record contains the customer name, phone model, preferred date, request type, and status. The status is demo_pending.
Safety and limitations
- Use only a PDF you are allowed to upload.
- Never commit API keys or secrets to GitHub.
- The FAQ agent should answer only from retrieved PDF content. If information is missing, it should say that it is not available in the uploaded PDF.
- Product details and prices are not independently verified or live.
- Requests are saved locally for educational demonstration only.
- A saved request is not a confirmed purchase, payment, stock reservation, or appointment.
- No live API execution or test results are claimed by this repository. Run the notebook in your own environment to verify it.
