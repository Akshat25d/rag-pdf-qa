from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_docs(docs, chunk_size=1000, chunk_overlap=0):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,        # max characters per chunk
        chunk_overlap=chunk_overlap,  # characters shared with the next chunk
    )
    return splitter.split_documents(docs)