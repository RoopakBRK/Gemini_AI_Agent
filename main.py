import os 
import sys
from google import genai
from dotenv import load_dotenv
from google.genai import types
from functions.get_files_info import get_files_info

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key= api_key) 
    
    if len(sys.argv) < 2:
        print("I need a prompt!")
        sys.exit(1)
    
    prompt = sys.argv[1]

    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]    

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages
    )
    print(response.text)

    verbose_flag = False
    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        verbose_flag = True
    

    if response.text == None:
        print("Malformed prompt!")
        return
    

    if verbose_flag:
        print(f"The User Prompt: ", {prompt})
        print(f"Usage of Prompt Token: {response.usage_metadata.prompt_token_count}")
        print(f"Usage of response tokens: {response.usage_metadata.candidates_token_count}")

print(get_files_info("calculator"))