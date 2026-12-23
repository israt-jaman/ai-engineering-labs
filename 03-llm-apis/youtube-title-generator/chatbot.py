from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

def open_file(file_path):
    with open(file_path, "r") as file:
        return file.read()
    
def write_file(file_path, content):
    with open(file_path, "w") as file:
        file.write(content)

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"]
)

system_path = os.path.join("prompts", "system.txt")
query_path = os.path.join("prompts", "query.txt")

system = open_file(system_path)
query = open_file(query_path)

response = client.responses.create(
    model="openai/gpt-oss-20b",
    instructions=system,
    input=query
)

write_to = os.path.join("responses", "titles.txt")
write_file(write_to, response.output_text)

print(response.output_text)