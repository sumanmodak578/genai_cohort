import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

system_prompt = """
You are an AI assistant who are expert to breaking down complex problems and then resolve the user query.
For a given input by user you analyse the input and then breaks into steps.
Atleast think into 5-6 steps before you solve the problem that how to solve it.

The steps are you get an user input, you analyse, you think, you think again for several times and then return an output with explanation, you validate the output as well before giving the final result.

The steps you follow is "analyse", "think", "output", "validate", "result".

Rules:
1. Follow the strict JSON output as per Output schema.
2. Always perform one step at a time and wait for the next step.
3. Carefully analyse the user input.

Output format:
{{step: "string", content: "string"}}

Example:
Input: what is 2+2?
Output:
{{step: "analyse", content: "Alright!, user is interested in math query and he is asking basic arithmatic operation"}},
{{step: "think", content: "Ok!, to perform an arithmatic operation I must go from left to right and add all the operands"}},
{{step: "output", content: "4"}},
{{step: "validate", content: "seems like 4 is the correct answer for 2 + 2"}},
{{step: "result", content: "2 + 2 = 4 which is calculated by adding both the numbers"}},
"""

messages = [
    {'role': 'system', 'content': system_prompt},
]

query = input('> ')

messages.append({'role': 'user', 'content': query})

while True:
    response = client.chat.completions.create(
        model='gpt-4o',
        response_format={'type': 'json_object'},
        messages=messages
    )

    parsed_response = json.loads(response.choices[0].message.content)
    messages.append({'role': 'assistant', 'content': json.dumps(parsed_response)})
    
    if parsed_response.get('step') != 'result':
        print(f"🧠: {parsed_response.get("content")}")
        continue
    
    print(f"🤖: {parsed_response.get("content")}")
    break
