from openai import OpenAI
from gtts import gTTS
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

while True:
    pergunta = input("Você: ")

    if pergunta.lower() == "sair":
        break

    resposta = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[
            {"role": "user", "content": pergunta}
        ]
    )

    reply = resposta.choices[0].message.content
    print("ChatGPT:", reply)

    tts = gTTS(reply, lang='pt')
    tts.save("resposta.mp3")
