import os
from dotenv import load_dotenv
import argparse
from prompts import system_prompt
from call_function import available_functions,call_function
import json
import sys

from openai import OpenAI

load_dotenv()

def call_model(args,client,messages):
    response = client.chat.completions.create(
            model="openrouter/free",
            messages = messages,
            tools=available_functions
        )
    
    message = response.choices[0].message
    messages.append(message)

    if message.tool_calls:
            for tool_call in message.tool_calls:
                function_args = json.loads(tool_call.function.arguments or "{}")
                print(f"Calling function: {tool_call.function.name} ({function_args})")
                result = call_function(tool_call)
    
                # print(result)
                content_item = result.get("content")
                if not content_item:
                    result["content"] = "Error: tool returned no output"
                    messages.append(result)
                if args.verbose:
                    print(f'-> {content_item}')
                messages.append({"role":"tool", "tool_call_id": tool_call.id, "content":content_item}) ## might need to fix tool_call.id
    else:
         print(f'printing output for tool calls ->> {message.tool_calls}')
         return {"remaining_tools":0, "content": response.choices[0].message.content}
    if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            if response.usage != None:
                prompt_tokens = response.usage.prompt_tokens
                answer_tokens = response.usage.completion_tokens
                print(f"Prompt tokens: {prompt_tokens}\nResponse tokens: {answer_tokens}")
            else:
                print("No Token Usage Found")
    return {"remaining_tools": len(message.tool_calls), 'content': "Tools still remain"}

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

    for _ in range(20): 
        response = call_model(args, client,messages)
        print(f'outputting response {response}')
        if response.get('remaining_tools') == 0:
            print(response.get('content'))
            return
    print(f"Error: Agent hit max iterations, please try again with a different prompt")
    sys.exit(1)



if __name__ == "__main__":
    main()
