import vectorstore
from langchain_community.vectorstores import FAISS
from loader import load_pdf
from splitter import split_docs
from evaluate import hit_rate

PDF_PATH = "data/nimbus_labs_employee_handbook.pdf"
CONFIGS = [(300, 50), (500, 100), (800, 150), (1000, 200), (1500, 200)]

docs = load_pdf(PDF_PATH)
print("prefix | size/overlap | chunks | k=1   k=2   k=3")

for use_prefix in (True, False):
    vectorstore.USE_PREFIXES = use_prefix           # flips the switch we built
    for size, overlap in CONFIGS:
        chunks = split_docs(docs, size, overlap)
        store = FAISS.from_documents(chunks, vectorstore.get_embeddings())
        rates = [hit_rate(store, k) for k in (1, 2, 3)]
        print(f"{str(use_prefix):6} | {size:>4}/{overlap:<3}     | {len(chunks):>3}    | "
              + "   ".join(f"{r:.0%}" for r in rates))