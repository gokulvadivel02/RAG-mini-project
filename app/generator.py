from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
class Generator:
    """
    Handles LLM response generation
    """

    def __init__(self):

        # connect to OpenRouter API
        self.client = OpenAI(

            base_url="https://openrouter.ai/api/v1",

            api_key=os.getenv("OPENROUTER_API_KEY")
        )

        self.model = os.getenv("MODEL_NAME")

    def generate(self, query: str, context: str):

        prompt = f"""
You are an AI assistant.

Use the following context to answer the question.

If the answer is not in the context, say:
"The answer is not available in the provided documents."

Context:
{context}

Question:
{query}
"""

        response = self.client.chat.completions.create(

            model=self.model,

            messages=[
                {"role": "user", "content": prompt}
            ],

            temperature=0,

            max_tokens=300
        )

        return response.choices[0].message.content