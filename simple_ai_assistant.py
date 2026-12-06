from tools import TOOLS, FUNCTIONS_NAME_TO_FUNCTION
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
import os
import json
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
)

messages: list[ChatCompletionMessageParam] = []

MAX_STEPS = 5

messages.append(
    {
        "role": "system",
        "content": "You are a helpful assistant that can use tools to answer questions. If you need to use a tool, call it using the tool's name and provide the necessary arguments.",
    }
)
while True:
    user_input = input("\nYOU: ")

    if user_input in ["exit", "bye", "goodbye"]:
        break

    messages.append({"role": "user", "content": user_input})

    # chained tool calls
    for step in range(MAX_STEPS):
        response = client.chat.completions.create(
            model="qwen/qwen3.8-27b",
            messages=messages,
            tools=TOOLS,
        )

        msg = response.choices[0].message

        if not msg.tool_calls:
            break

        messages.append(msg)

        for tool_call in msg.tool_calls:
            func_name = tool_call.function.name
            func_args = {}
            try:
                func_args = json.loads(tool_call.function.arguments)
                tool_function = FUNCTIONS_NAME_TO_FUNCTION[func_name]
                result = tool_function(**func_args)
            except Exception as e:
                result = (
                    f"Error calling tool {func_name} with arguments {func_args}: {e}"
                )

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(result),
                }
            )
    else:
        fallback_msg = "I have reached the maximum number of steps and cannot provide a complete answer."
        messages.append(
            {
                "role": "assistant",
                "content": fallback_msg,
            }
        )
        print(f"\nAI: {fallback_msg}")
        continue

    messages.append(
        {
            "role": "assistant",
            "content": msg.content,
        }
    )

    print(f"\nAI: {msg.content}")
