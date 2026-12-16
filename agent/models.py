
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    max_retries=2
)

# Separate model for structured JSON output
structured_model = model.with_structured_output(
    method="json_mode",
    schema=None
)
