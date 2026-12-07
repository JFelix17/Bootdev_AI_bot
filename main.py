import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

def main():
    parser = argparse.ArgumentParser(description="AI Chatbot")
    parser.add_argument("user_input", type=str, help="User input for the bot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages=[{"role": "user", "content": args.user_input}]

    load_dotenv()
    api_key = os.environ.get('OPENROUTER_API_KEY')
    if api_key is None:
        raise RuntimeError("key not found")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    generate_content(client, messages, args.verbose, args.user_input)

def generate_content(client: OpenAI, messages: list, verbose: bool, user_inputs) -> None:
    response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    )
    if not response.usage:
        raise RuntimeError("API response not working")
    print("Response:")
    if verbose:
        print("User prompt:", user_inputs)
        print("Prompt tokens:", response.usage.prompt_tokens)
        print("Response tokens:", response.usage.completion_tokens)
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
