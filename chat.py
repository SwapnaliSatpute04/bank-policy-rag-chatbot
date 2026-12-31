from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
db = InMemoryVectorStore.load("vector_store.json", embeddings)
retriever = db.as_retriever(search_kwargs={"k": 3})   # top 3 chunks

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.2)

prompt = ChatPromptTemplate.from_template(
    """You are a bank policy assistant.
Answer ONLY using the context below.
If the answer is not in the context, say:
"I could not find this in the policy document."

Context:
{context}

Question: {question}"""
)

chain = prompt | llm | StrOutputParser()

def format_docs(docs):
    return "\n\n".join(d.page_content for d in docs)

while True:
    question = input("You: ")
    if question.lower() in ("exit", "quit"):
        break
    try:
        docs = retriever.invoke(question)
        answer = chain.invoke({"context": format_docs(docs), "question": question})
        print("Bot:", answer)
        pages = sorted({d.metadata.get("page", 0) + 1 for d in docs})
        print("Sources: pages", pages)
    except Exception as e:
        print("Error:", e)