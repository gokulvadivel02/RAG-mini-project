from app.retriever import Retriever
from app.generator import Generator


class RAGPipeline:
    """
    Complete RAG pipeline
    """

    def __init__(self):

        self.retriever = Retriever()

        self.generator = Generator()

    def ask(self, query: str):

        print("\nRetrieving context...")

        context = self.retriever.retrieve(query)
        print(context)

        print("\nGenerating answer...")

        answer = self.generator.generate(query, context)
        print(answer)

        return answer


rag = RAGPipeline()


def ask(query: str):

    return rag.ask(query)


