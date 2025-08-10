from google import genai
from google.genai import types

# Only run this block for Gemini Developer API
client = genai.Client(api_key='AIzaSyDeArIcmjmjUlNbaIhipHfHPIv5ZTdDzpE')

file = client.files.upload(file=r'C:\Users\suman\Desktop\GENAI_Cohort\Files\a11.txt')
response = client.models.generate_content(
    model='gemini-2.0-flash-001',
    contents=['Could you summarize this file?', file]
)
print(response.text)