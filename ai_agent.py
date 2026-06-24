import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
import time
load_dotenv() 


GOOGLE_API_KEY = os.environ.get("GEMINI_API_KEY")
def ask_gemini(prompt_text):
    for attempt in range(3):
        try:
            print(f"🤖 Gemini is thinking... (Attempt {attempt + 1}/3)")
            
            client = genai.Client(
                api_key=GOOGLE_API_KEY,
                http_options={
                    'api_version': 'v1beta',
                    'base_url': 'https://generativelanguage.googleapis.com'
                }
            )
            
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt_text,
            )
            return response.text 
            
        except Exception as e:
            if "503" in str(e) and attempt < 2:
                print("⚠️ Server is busy. Retrying in 2 seconds...")
                time.sleep(2)
                continue
            return f"❌ Error: {str(e)}"

if __name__ == "__main__":
    from arabic_reshaper import reshape
    from bidi.algorithm import get_display

    my_question = "سلام جمنای! اگر بالاخره صدای من رو از توی پایتون می‌شنوی، بگو سلام مهسا!"
    answer = ask_gemini(my_question)
    
    print("\n--- Gemini's Response ---")
    reshaped_text = reshape(answer)
    bidi_text = get_display(reshaped_text)
    print(bidi_text)