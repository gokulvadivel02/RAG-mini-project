from langchain_text_splitters import RecursiveCharacterTextSplitter


class Chunker:
    """
    Chunker class responsible for splitting documents
    into smaller chunks for embedding.
    """

    def __init__(self):

        # create text splitter object
        self.splitter = RecursiveCharacterTextSplitter(

            chunk_size=500,
            chunk_overlap=100,

            separators=[
                "\n\n",
                "\n",
                ". ",
                " "
            ]
        )

    def split(self, documents):
        """
        Split documents into chunks
        """

        chunks = self.splitter.split_documents(documents)

        return chunks


# singleton instance
chunker_instance = Chunker()


def chunk_documents(documents):
    """
    helper function used by ingestion pipeline
    """

    return chunker_instance.split(documents)