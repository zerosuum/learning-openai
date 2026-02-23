import os
import time
from typing import Type, Any, Iterable

from openai import OpenAI
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def call_password_analysis(
    messages: Iterable[Any],
    response_format: Type[BaseModel],
):
    start_time = time.time()

    completion = client.chat.completions.parse(
        model="google/gemini-3-flash-preview",
        messages=messages,
        response_format=response_format,
    )

    end_time = time.time()
    response_time = round(end_time - start_time, 3)

    print("=== OBSERVABILITY ===")
    print("Model:", "google/gemini-2.0-flash-001")

    usage = completion.usage

    if usage:
        total_tokens = usage.total_tokens

        cost_per_1k_tokens = 0.0003
        estimated_cost = (total_tokens / 1000) * cost_per_1k_tokens

        print("Estimated cost: $", round(estimated_cost, 6))
    else:
        print("Usage data not returned by provider.")

    print("Response time:", response_time, "seconds")
    print("=====================")

    return completion.choices[0].message.parsed