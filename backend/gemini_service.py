import os
from google import genai
from prompt_templates import MASTER_PROMPT, RETRY_PROMPT

client = None

def init_gemini():
    global client
    if client is None:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not set")
        client = genai.Client(api_key=api_key)
    return client

async def generate_code(prompt: str) -> str:
    c = init_gemini()
    full_prompt = f"{MASTER_PROMPT}\n\nUser Request: {prompt}"
    response = c.models.generate_content(
        model='gemini-3.1-flash-lite',
        contents=full_prompt
    )
    
    # Extract code from response
    text = response.text
    if "```python" in text:
        code = text.split("```python")[1].split("```")[0]
    elif "```" in text:
        code = text.split("```")[1].split("```")[0]
    else:
        code = text
        
    return code.strip()

async def refine_code(prompt: str, error: str, code: str) -> str:
    c = init_gemini()
    full_prompt = RETRY_PROMPT.format(error=error, code=code)
    response = c.models.generate_content(
        model='gemini-3.1-flash-lite',
        contents=full_prompt
    )
    
    # Extract code from response
    text = response.text
    if "```python" in text:
        code = text.split("```python")[1].split("```")[0]
    elif "```" in text:
        code = text.split("```")[1].split("```")[0]
    else:
        code = text
        
    return code.strip()
