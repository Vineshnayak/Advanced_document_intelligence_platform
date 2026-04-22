import os
import json
import base64
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def generate_image_title_dscrpt(image_path):
    # Initialize Groq client
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    
    try:
        base64_image = encode_image(image_path)
        
        # Prepare the message for the Groq Vision model
        # Using llama-3.2-11b-vision-preview for image analysis
        messages = [
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": '''analyze this image, give me title and description in json format, description should be short like this
         {
         "title":"title of image",
         "description":"short description of image"
         }'''
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        }
                    }
                ]
            }
        ]
        
        chat_completion = client.chat.completions.create(
            messages=messages,
            model="llama-3.2-11b-vision-preview",
            temperature=1,
            max_tokens=1024,
            top_p=1,
            stream=False,
        )
        
        response_text = chat_completion.choices[0].message.content
        
        # Clean the response
        json_str = response_text.replace('```json', '').replace('```', '').strip()
        
        # Parse with detailed error info
        result = json.loads(json_str)
        return {
            "title": result.get("title", "Untitled"),
            "description": result.get("description", "No description"),
        }
        
    except json.JSONDecodeError as e:
        print(f"JSON Error: {e}\nResponse was: {response_text}")
        return {
            "title": "Untitled",
            "description": "No description available",
            "error": f"Invalid JSON: {str(e)}",
            "raw_response": response_text
        }
    except Exception as e:
        print(f"Error calling Groq API: {e}")
        return {
            "title": "Untitled",
            "description": "No response from API",
            "error": str(e)
        }

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        print(generate_image_title_dscrpt(sys.argv[1]))
