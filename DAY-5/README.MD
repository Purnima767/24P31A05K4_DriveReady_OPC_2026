Smartphone Showroom — Day 5 RAG Assistant
An educational PDF question-answering assistant following the supplied Day 5 workflow.
Features
- Compares all-MiniLM-L6-v2 and all-mpnet-base-v2 embedding models.
- Uploads a PDF and extracts text with PyMuPDF.
- Uses Tesseract OCR when a page has no extractable text.
- Splits extracted text into 500-character chunks with 100-character overlap.
- Generates normalized embeddings using Sentence Transformers.
- Stores vectors in a FAISS inner-product index and retrieves the top 3 relevant chunks.
- Sends retrieved PDF context to Groq (openai/gpt-oss-20b) for grounded answers.
- Includes test questions and an interactive chatbot.
Files
- Smartphone_Showroom_Day5_RAG.ipynb — Google Colab notebook
- Smartphone_Showroom_Knowledge.pdf — sample knowledge PDF to upload
Run in Google Colab
1. Open Google Colab.
2. Upload and open Smartphone_Showroom_Day5_RAG.ipynb.
3. Run each cell in order.
4. When prompted, upload Smartphone_Showroom_Knowledge.pdf or your own business knowledge PDF.
5. Enter your Groq API key in the masked prompt when requested.
6. Run the test questions, then use the interactive chatbot cell.
Architecture
PDF → PyMuPDF text extraction / Tesseract OCR fallback → text chunks → Sentence Transformers embeddings → FAISS similarity search → top 3 context chunks → Groq LLM → answer with chunk references.
Day 5 assignment
1. Compare the two embedding models and inspect their vector dimensions.
2. Upload a PDF and extract its text, using OCR for image-only pages.
3. Split the text into overlapping chunks.
4. Generate embeddings and store them in FAISS.
5. Retrieve the three most relevant chunks for a question.
6. Ask Groq to answer only from the retrieved PDF context.
7. Test questions whose answers are present and absent from the PDF.
8. Try your own questions using the interactive chatbot.
GitHub
Place the notebook, README and sample PDF in your Day-5 folder. In Colab, use File → Save a copy in GitHub if you want to save the notebook directly. Do not commit API keys, private documents or personal data.
Limitations
The included PDF contains fictional sample smartphone catalogue prices and does not provide verified stock, specifications, warranty, delivery, store address, contact details or opening hours. The assistant must say when an answer is not available in the PDF. It does not access live business systems, confirm purchases or create bookings. Groq calls require your own API key; live execution has not been performed here.Smartphone Showroom — Day 5 RAG Assistant
An educational PDF question-answering assistant following the supplied Day 5 workflow.
Features
- Compares all-MiniLM-L6-v2 and all-mpnet-base-v2 embedding models.
- Uploads a PDF and extracts text with PyMuPDF.
- Uses Tesseract OCR when a page has no extractable text.
- Splits extracted text into 500-character chunks with 100-character overlap.
- Generates normalized embeddings using Sentence Transformers.
- Stores vectors in a FAISS inner-product index and retrieves the top 3 relevant chunks.
- Sends retrieved PDF context to Groq (openai/gpt-oss-20b) for grounded answers.
- Includes test questions and an interactive chatbot.
Files
- Smartphone_Showroom_Day5_RAG.ipynb — Google Colab notebook
- Smartphone_Showroom_Knowledge.pdf — sample knowledge PDF to upload
Run in Google Colab
1. Open Google Colab.
2. Upload and open Smartphone_Showroom_Day5_RAG.ipynb.
3. Run each cell in order.
4. When prompted, upload Smartphone_Showroom_Knowledge.pdf or your own business knowledge PDF.
5. Enter your Groq API key in the masked prompt when requested.
6. Run the test questions, then use the interactive chatbot cell.
Architecture
PDF → PyMuPDF text extraction / Tesseract OCR fallback → text chunks → Sentence Transformers embeddings → FAISS similarity search → top 3 context chunks → Groq LLM → answer with chunk references.
Day 5 assignment
1. Compare the two embedding models and inspect their vector dimensions.
2. Upload a PDF and extract its text, using OCR for image-only pages.
3. Split the text into overlapping chunks.
4. Generate embeddings and store them in FAISS.
5. Retrieve the three most relevant chunks for a question.
6. Ask Groq to answer only from the retrieved PDF context.
7. Test questions whose answers are present and absent from the PDF.
8. Try your own questions using the interactive chatbot.
GitHub
Place the notebook, README and sample PDF in your Day-5 folder. In Colab, use File → Save a copy in GitHub if you want to save the notebook directly. Do not commit API keys, private documents or personal data.
Limitations
The included PDF contains fictional sample smartphone catalogue prices and does not provide verified stock, specifications, warranty, delivery, store address, contact details or opening hours. The assistant must say when an answer is not available in the PDF. It does not access live business systems, confirm purchases or create bookings. Groq calls require your own API key; live execution has not been performed here.
