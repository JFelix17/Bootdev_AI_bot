import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

def main():
    parser = argparse.ArgumentParser(description="AI Chatbot")
    parser.add_argument("user_input", type=str, help="User input for the bot")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get('OPENROUTER_API_KEY')
    if api_key is None:
        raise RuntimeError("key not found")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[{"role": "user", "content": args.user_input}],
    )
    if not response.usage:
        raise RuntimeError("API response not working")

    print("Response:")
    print("Prompt tokens:", response.usage.prompt_tokens)
    print("Response tokens:", response.usage.completion_tokens)
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
