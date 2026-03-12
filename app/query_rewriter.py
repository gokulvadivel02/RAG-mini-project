class QueryRewriter:
    """
    Expands a user query into multiple similar queries
    """

    def rewrite(self, query: str):

        queries = [

            query,

            f"What is the history of {query}?",

            f"Explain {query}",

            f"Definition of {query}",

            f"Detailed explanation of {query}"

        ]

        return queries