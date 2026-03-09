import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


def get_llm() -> ChatOpenAI:
    """Create a ChatOpenAI instance pointing to the local vLLM server."""
    return ChatOpenAI(
        base_url=os.getenv("MODEL_BASE_URL", "http://localhost:8000/v1"),
        model=os.getenv("MODEL_NAME", "Qwen/Qwen2.5-Coder-32B-Instruct"),
        api_key="not-needed",
        temperature=0,
    )


if __name__ == "__main__":
    llm = get_llm()
    response = llm.invoke("Hello, who are you?")
    print(response.content)
