from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from app.query_rewriter import QueryRewriter


CHROMA_PATH = "database/chroma_db"
COLLECTION_NAME = "rag_collection"
TOP_K = 3


class Retriever:

    def __init__(self):

        self.embedding_model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.db = Chroma(
            persist_directory=CHROMA_PATH,
            collection_name=COLLECTION_NAME,
            embedding_function=self.embedding_model
        )

        self.rewriter = QueryRewriter()

    def retrieve(self, query: str):

        expanded_queries = self.rewriter.rewrite(query)

        all_docs = []

        for q in expanded_queries:

            docs = self.db.similarity_search(q, k=TOP_K)

            all_docs.extend(docs)

        contexts = []

        seen = set()

        for doc in all_docs:

            text = doc.page_content

            if text not in seen:

                seen.add(text)

                contexts.append(text)

        return contexts[:3]