Smartphone Showroom — Day 4 AI Agent
An educational customer-support agent built using the trainer's Day 4 architecture.
Features
- Fictional smartphone catalogue and sample price calculations.
- Opening-hours tool routes unknown timings to admin.
- Pydantic record validation and Google Sheets logging for pending enquiries.
- Conversation memory, error handling, execution trace, five structured-output examples and tool-name experiment.
Files
- Smartphone_Showroom_Day4.ipynb — Google Colab notebook
- tests.csv — planned test cases; actual results are generated in Colab
- README.md — project guide
Run in Google Colab
1. Open Google Colab and upload Smartphone_Showroom_Day4.ipynb.
2. Run the setup cell and enter your private Groq API key in the masked prompt.
3. Authenticate Google and open the printed demo sheet link.
4. Run subsequent cells in order. The test cell may save one fictional enquiry; avoid repeated runs if you do not want duplicate demo rows.
5. Download the generated tests.csv after reviewing the responses.
Architecture
Customer → LangChain agent (Groq openai/gpt-oss-20b) → get_price / is_open / log_request → Pydantic validation → Google Sheets → response.
Day 4 assignment
Build and test price and opening-hours tools, extract five messy customer messages using structured output, validate and log an explicit enquiry to Google Sheets, inspect execution traces, test invalid inputs and compare vague versus descriptive tool names.
GitHub
Upload the three files into a Day-4 folder. In Colab, use File → Save a copy in GitHub and select the option to include a Colab link. Clear private outputs and never commit API keys or personal customer data.
Demo limitations
All phone names and prices are fictional sample data for learning. Actual showroom hours, stock, specifications, warranty and delivery information are not supplied. Requests are pending admin review, not confirmed purchases, reservations, payments or deliveries. Each record covers one catalogue entry. Live Groq and Google Sheets calls require your own accounts and have not been executed here
