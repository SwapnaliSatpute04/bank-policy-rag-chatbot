from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore

load_dotenv()

# 1. Load the PDF (one item per page)
pages = PyPDFLoader("data/bank_policy.pdf").load()

# 2. Split pages into small chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
chunks = splitter.split_documents(pages)

# 3. Embeddings turn text into numbers
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")

# 4. Store chunks in the vector store, then save it to a file
store = InMemoryVectorStore.from_documents(chunks, embeddings)
store.dump("vector_store.json")

print(f"Done. {len(pages)} pages -> {len(chunks)} chunks stored.")