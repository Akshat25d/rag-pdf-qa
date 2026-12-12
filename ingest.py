from loader import load_pdf
from splitter import split_docs
from vectorstore import build_index

PDF_PATH = "data/nimbus_labs_employee_handbook.pdf"


def main(chunk_size=1000, chunk_overlap=200):
    docs = load_pdf(PDF_PATH)
    chunks = split_docs(docs, chunk_size, chunk_overlap)
    build_index(chunks)
    print(f"Indexed {len(chunks)} chunks from {len(docs)} pages")


if __name__ == "__main__":      # runs only when you start this file directly
    main(500,100)