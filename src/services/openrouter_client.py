
from dotenv import load_dotenv
from openai import OpenAI
import os
import httpx


load_dotenv()


def get_client():

    openrouter_key = os.getenv("OPENROUTER_API_KEY")
    if not openrouter_key:
        raise ValueError(
            "未找到OPENROUTER_API_KEY"
        )

    return  OpenAI(
            api_key=openrouter_key,
            base_url="https://openrouter.ai/api/v1",
            http_client=httpx.Client(trust_env=False)
    )

