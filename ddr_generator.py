import ollama
from prompts import DDR_PROMPT

def generate_ddr(inspection_text, thermal_text):

    prompt = DDR_PROMPT.format(
        inspection=inspection_text,
        thermal=thermal_text
    )

    response = ollama.chat(
        model='llama3',
        messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ]
    )

    return response['message']['content']
