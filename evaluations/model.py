#3

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from deepeval.models import DeepEvalBaseLLM
from pydantic import BaseModel
from typing import Optional

load_dotenv()


class GroqEvalModel(DeepEvalBaseLLM):

    def __init__(self):
        self.model = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0,
            max_retries=2
        )

    def load_model(self):
        return self.model

    def generate(
        self,
        prompt: str,
        schema: Optional[type[BaseModel]] = None
    ):
        if schema:
            structured_model = self.model.with_structured_output(
                schema,
                method="json_mode"
            )
            return structured_model.invoke(prompt)

        response = self.model.invoke(prompt)
        return response.content

    async def a_generate(
        self,
        prompt: str,
        schema: Optional[type[BaseModel]] = None
    ):
        if schema:
            structured_model = self.model.with_structured_output(
                schema,
                method="json_mode"
            )
            return await structured_model.ainvoke(prompt)

        response = await self.model.ainvoke(prompt)
        return response.content

    def get_model_name(self):
        return "Groq GPT OSS 20B"


eval_model = GroqEvalModel()
