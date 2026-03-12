import sys
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_chroma import Chroma

from ingest.chunking import chunk_documents
from ingest.embeddings import embedding_model


CHROMA_PATH = "database/chroma_db"
COLLECTION_NAME = "rag_collection"


class PDFIngester:
    """
    Handles PDF ingestion pipeline
    """

    def __init__(self):

        # load embedding model
        self.embedding_model = embedding_model.get()

        # connect to vector database
        self.vector_db = Chroma(

            persist_directory=CHROMA_PATH,

            collection_name=COLLECTION_NAME,

            embedding_function=self.embedding_model
        )

    def load_pdf(self, pdf_path):
        """
        Load PDF file
        """

        loader = PyPDFLoader(pdf_path)

        documents = loader.load()

        return documents

    def process(self, pdf_path):
        """
        Complete ingestion pipeline
        """

        print("Loading PDF...")

        documents = self.load_pdf(pdf_path)

        print("Chunking documents...")

        chunks = chunk_documents(documents)

        print("Storing in ChromaDB...")

        self.vector_db.add_documents(chunks)

        print("Ingestion completed successfully.")


def ingest(pdf_path):
    """
    CLI entry function
    """

    if not Path(pdf_path).exists():

        print("File not found:", pdf_path)

        return

    ingester = PDFIngester()

    ingester.process(pdf_path)


if __name__ == "__main__":

    if len(sys.argv) < 2:

        print("Usage: python -m ingest.ingest_pdf <pdf_path>")

    else:

        ingest(sys.argv[1])