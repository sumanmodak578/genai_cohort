import os
import json
import requests
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

def get_weather(city: str):
    print(f"🔨:weather tool called {city}")
    
    url = f"https://wttr.in/{city}?format=%C+%t"
    response = requests.get(url)

    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"
    return "something went wrong"


def run_command(cmd):
    
    result = os.system(command=cmd)
    return result

available_tools = {
    'get_weather': {
        'fn': get_weather,
        'describtion': 'takes a city name as input and returns the current weather for that city'
    },

    'run_command': {
        'fn': run_command,
        'describtion': 'takes a command as input and run the command on system and returns the output'
    }
}

client = OpenAI()

system_prompt = """
    You are a helpful AI assistant who is specialized to resolve user query.
    You work on start, plan, action and observe mode.
    For a given query and available tools, plan the step by step exextion, based on the planing,
    select the relavant tool from the available tool and based on the tool selection you perform an action to call the tool.
    Wait for the observation and based on the observation from the tool call resolve the user query.

    Rules:
    - Please follow strict JSON format output.
    - Always perform one step at a time and wait for the next step.
    - Carefully analyze the user query.

    Available tools:
    - get_weather: takes city name as a input and returns the current weather for the city.
    - run_command: takes a command as input and execute the command on system and returns the result.

    Example:
    User query: What is the current weather in Pune?
    Output: {{'step': 'plan', 'content': 'Alrght! user is interested in weather data of Pune'}},
    Output: {{'step': 'plan', 'content': 'from the available tools I should call get_weather'}},
    Output: {{'step': 'action', 'function': 'get_weather', 'input': 'pune'}},
    Output: {{'step': 'observe', 'output' : '25 degree celcius'}},
    Output: {{'step': 'output', 'content' : 'The weather of pune is seems to be like 25 degree celcius'}},

"""

messages = [
    {'role': 'system', 'content': system_prompt},
]
while True:
    user_query = input('> ')
    messages.append({'role': 'user', 'content': user_query})

    while True:
        response = client.chat.completions.create(
            model='gpt-4o',
            response_format = {'type': 'json_object'},
            messages=messages
        )
        parsed_response = json.loads(response.choices[0].message.content)
        messages.append({'role': 'assistant', 'content': json.dumps(parsed_response)})

        if parsed_response.get('step') == "plan":
            print(f"🧠: {parsed_response.get('content')}")
            continue

        if parsed_response.get('step') == 'action':
            tool_name = parsed_response.get('function')
            tool_input = parsed_response.get('input')

            output = available_tools[tool_name].get('fn')(tool_input)
            messages.append({'role': 'assistant', 'content': json.dumps({'step': 'observe', 'output': output})})
            continue

        if parsed_response.get('step') == 'output':
            print(f"🤖: {parsed_response.get('content')}")
            break