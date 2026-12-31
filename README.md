# Bank Policy Chatbot (RAG)

A RAG chatbot that answers questions from a bank policy PDF and shows the page numbers.
The PDF in this repo is a made-up sample for practice. All numbers are fictional.

## How it works
1. Load the PDF
2. Split it into small chunks
3. Turn the chunks into embeddings (Gemini)
4. Save them in a vector store
5. For a question: find the top 3 matching chunks, then Gemini answers using only those chunks

## Tech
Python, LangChain, Google Gemini (embeddings and LLM), InMemoryVectorStore

## How to run
1. Create and start a virtual environment:
   - python -m venv venv
   - venv\Scripts\activate
2. Install the libraries:
   - python -m pip install langchain-community langchain-google-genai langchain-text-splitters pypdf python-dotenv
3. Copy `.env.example` to a new file named `.env` and add your Gemini API key
4. Put your PDF at `data/bank_policy.pdf`
5. Run once: python ingest.py
6. Start the chatbot: python chat.py

## Features
- Answers only from the document (no made-up answers)
- Shows source page numbers
- Says "I could not find this in the policy document" when the answer is missing
- Error handling for API failures

## Example questions
- I lost my debit card, what should I do?
- What do I get charged if my balance is too low?
- What is the daily ATM withdrawal limit?
