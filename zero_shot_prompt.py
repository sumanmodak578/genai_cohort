from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

response = client.chat.completions.create(
    model='gpt-4',
    messages=[{'role': 'user', 'content':'what is greater 9.8 or 9.11?'}] #Zero shot prompting
)

print(response.choices[0].message.content)