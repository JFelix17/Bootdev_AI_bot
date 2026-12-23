import os
import argparse
import sys
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function

def main():
    parser = argparse.ArgumentParser(description="AI Chatbot")
    parser.add_argument("user_input", type=str, help="User input for the bot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_input}
    ]

    load_dotenv()
    api_key = os.environ.get('OPENROUTER_API_KEY')
    if api_key is None:
        raise RuntimeError("key not found")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    for _ in range(20):
        response_content = generate_content(client, messages, args.verbose, args.user_input)
        if response_content is not None:
            print(response_content)
            break
    else:
        print("Agent did not reach final response, max attempts reached")
        sys.exit(1)

def generate_content(client: OpenAI, messages: list, verbose: bool, user_inputs) -> str | None:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    message = response.choices[0].message
    messages.append(message)

    if not response.usage:
        raise RuntimeError("API response not working")
    if verbose:
        print("User prompt:", user_inputs)
        print("Prompt tokens:", response.usage.prompt_tokens)
        print("Response tokens:", response.usage.completion_tokens)

    if message.tool_calls:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, verbose)
            messages.append(result_message)
            if verbose:
                print(f"-> {result_message['content']}")
    else:
        return message.content


if __name__ == "__main__":
    main()
