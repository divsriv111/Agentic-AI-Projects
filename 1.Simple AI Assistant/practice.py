from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = OpenAI(api_key=os.getenv('API_KEY'))
message_arr: list[ChatCompletionMessageParam] = [{
    "role": 'system',
    'content': 'you are a helpful assistant'
}]

user_input = ''

print('>> AI: Hi! how can I help you? (press /bye to exit)')

while user_input != '/bye':
    user_input = input(">> User: ")

    message_arr.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model=os.getenv('MODEL') or 'gpt-6-luna', messages=message_arr)
    print(f">> AI: {response.choices[0].message.content}\n")

    message_arr.append(
        {"role": "assistant", "content": response.choices[0].message.content})

print('exiting...bye')
