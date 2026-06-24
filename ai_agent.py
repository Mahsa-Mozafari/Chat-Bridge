from google import genai
from google.genai import types


GOOGLE_API_KEY = "AQ.Ab8RN6LVcQusKsy8iJDFD956R8Xes7wnu9EEFZRDnNF7boqqKA"

def ask_gemini(prompt_text):
    try:
        print("🤖 Gemini is thinking...")
        
      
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