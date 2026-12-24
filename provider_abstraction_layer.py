'''
      PROVDER ABSTRACTION LAYER

'''

import os
from dotenv import load_dotenv
from openai import OpenAI
from google import genai
from anthropic import Anthropic
from groq import Groq

load_dotenv()

def get_response(provider, prompt):

    provider = provider.lower()

    if provider == "openai":

        api_key = os.getenv("OPENAI_API_KEY")
        model = os.getenv("OPENAI_MODEL")

        if not api_key or not model:
            raise ValueError(
                "OpenAI API key or model is missing."
            )

        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model=model,
            input=prompt
        )

        return response.output_text

    elif  provider == "gemini":

        api_key = os.getenv("GEMINI_API_KEY")
        model = os.getenv("GEMINI_MODEL")

        if not api_key or not model:
            raise ValueError(
                "Gemini API key or model is missing."
            )

        client = genai.Client(api_key=api_key)

        response = client.interactions.create(
            model=model,
            input=prompt
        )

        return response.output_text


    elif provider == "anthropic":

        api_key = os.getenv("ANTHROPIC_API_KEY")
        model = os.getenv("ANTHROPIC_MODEL")

        if not api_key or not model:
            raise ValueError(
                "Anthropic API key or model is missing."
            )

        client = Anthropic(api_key=api_key)

        response = client.messages.create(
            model=model,
            max_tokens=1000,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        text_pieces = []

        for block in response.content:
         if block.type == "text":
             text_pieces.append(block.text)

        return "\n".join(text_pieces)


    elif provider == "groq":

        api_key = os.getenv("GROQ_API_KEY")
        model = os.getenv("GROQ_MODEL")

        if not api_key or not model:
            raise ValueError(
                "Groq API key or model is missing."
            )

        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    else:

        raise ValueError(
            "Unsupported provider."
        )


        
