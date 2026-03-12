from langchain_huggingface import HuggingFaceEmbeddings


class EmbeddingModel:
    """
    Embedding model wrapper
    """

    def __init__(self):

        self.model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

    def get(self):

        return self.model


# singleton instance
embedding_model = EmbeddingModel()