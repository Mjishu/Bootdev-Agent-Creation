import os
from dotenv import load_dotenv
import argparse
from prompts import system_prompt
from call_function import available_functions,call_function
import json

from openai import OpenAI

load_dotenv()

def main():
    api_key = os.environ.get("OPENROUTER_API_KEY")
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

    parser = argparse.ArgumentParser(description="ChatBot")
    parser.add_argument("user_prompt",type=str,help="User Prompt")
    parser.add_argument("--verbose", action="store_true",help="Enable Verbose Output")
    args = parser.parse_args()

    messages = [
        {
        "role":"system",
        "content": system_prompt
        },
        {"role": "user", "content": args.user_prompt},
]

    response = client.chat.completions.create(
        model="openrouter/free",
        messages = messages,
        tools=available_functions
    )

    message = response.choices[0].message

    if message.tool_calls:
        for tool_call in message.tool_calls:
            function_args = json.loads(tool_call.function.arguments or "{}")
            #print(f"Calling function: {tool_call.function.name} ({function_args})")
            result = call_function(tool_call)
            if not result.content:
                return f'Error: got an empty result returned!'
            if args.verbose:
                print(f'-> {result('content')}')

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        if response.usage != None:
            prompt_tokens = response.usage.prompt_tokens
            answer_tokens = response.usage.completion_tokens
            print(f"Prompt tokens: {prompt_tokens}\nResponse tokens: {answer_tokens}")
        else:
            print("No Token Usage Found")
    print(message.content)



if __name__ == "__main__":
    main()
