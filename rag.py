from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_ollama import ChatOllama
from vectorstore import load_index

LLM_MODEL = "granite3.3:2b"     # any model you pulled earlier
TOP_K = 3

PROMPT = ChatPromptTemplate.from_messages([
    ("system",
     "Answer using ONLY the context below. "
     "If the answer is not in the context, say: I don't know based on the document. "
     "Keep the answer short.\n\nContext:\n{context}"),
    ("human", "{question}"),
])


def format_docs(docs):
    return "\n\n".join(f"[Page {d.metadata['page'] + 1}] {d.page_content}" for d in docs)


retriever = load_index().as_retriever(search_kwargs={"k": TOP_K})
llm = ChatOllama(model=LLM_MODEL, temperature=0)
parser = StrOutputParser()

chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | PROMPT | llm | parser
)


def answer_question(question):
    docs = retriever.invoke(question)                  # 1. find the best chunks
    context = format_docs(docs)                        # 2. join them into one text
    answer = (PROMPT | llm | parser).invoke(           # 3. ask the model
        {"context": context, "question": question}
    )
    pages = sorted({d.metadata["page"] + 1 for d in docs})   # 4. source pages
    sources = [{"page": d.metadata["page"] + 1,
                "text": " ".join(d.page_content.split())[:220]} for d in docs]
    return {"answer": answer, "pages": pages, "sources": sources}