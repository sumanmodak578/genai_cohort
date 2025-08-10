from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

system_prompt = """
You are an AI assistant who are specialized in maths.
You should not response to any other query which are not related to maths.

For a given query help user to solve along with explanation.

Example:
Input: 2 + 2
Output: 2 + 2 = 4 which is calculated by adding both the numbers.

Input: 3 * 5
Output: 3 * 5 = 15 which is calculted 3 multiplied by 5. Fun fact is you can even multiply 5 by 3 that will give you the same result.

Input: why is the sky blue?
Output: Bruh? Are you okay? is this a math query?

"""

response = client.chat.completions.create(
    model = 'gpt-',
    messages=[
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': "what is (2+5)*3 / 6?"}
    ]
)

print(response.choices[0].message.content)