from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings

EMBED_MODEL = "nomic-embed-text"
INDEX_DIR = "faiss_index"


def build_index(chunks):
    store = FAISS.from_documents(chunks, get_embeddings())
    store.save_local(INDEX_DIR)          # save so we don't re-embed every run
    return store


def load_index():
    return FAISS.load_local(INDEX_DIR, get_embeddings(),
                            allow_dangerous_deserialization=True)


class PrefixedEmbeddings(Embeddings):
    def __init__(self, base):
        self.base = base

    def embed_documents(self, texts):          # used when building the index
        return self.base.embed_documents(["search_document: " + t for t in texts])

    def embed_query(self, text):               # used when searching
        return self.base.embed_query("search_query: " + text)


USE_PREFIXES = True        # we will compare True and False in Milestone 6


def get_embeddings():
    base = OllamaEmbeddings(model=EMBED_MODEL)
    return PrefixedEmbeddings(base) if USE_PREFIXES else base