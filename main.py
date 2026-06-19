import asyncio

import speech_recognition as sr
from openai import OpenAI
from dotenv import load_dotenv
from openai.helpers import LocalAudioPlayer
from openai import AsyncOpenAI

load_dotenv()

client = OpenAI()

async_client = AsyncOpenAI()


async def tts(speech:str):
    async with async_client.audio.speech.with_streaming_response.create(
        model="gpt-4o-mini-tts",
        voice="coral",
        input="Today is a wonderful day to build something people love!",
        instructions="Speak in a cheerful and positive tone.",
        response_format="pcm",
    ) as response:
        await LocalAudioPlayer().play(response)


def main():
    r = sr.Recognizer()   

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)

        r.pause_threshold = 2

        print("speak somthing :")
        audio = r.listen(source)

        print("Proccesing somthing ....")
        stt = r.recognize_google(audio)

        print("You said :", stt)

        SYSTEM_PROMPT =f""""

        You are a professional AI voice agent.
        You can convert user text into speech and response back in the speech.
        Respond in a short, natural, human-like conversational style.
        Keep replies clear, friendly, and concise.
        Speak like a real assistant in voice agent.
        """

        response = client.chat.completions.create(

            model="gpt-4.1-mini", 
            messages=[
            
            {"role": "user", "content":SYSTEM_PROMPT},
            {"role": "user" , "content": stt}
            
            ]
        )

        print("AI response is ",response.choices[0].message.content)
        asyncio.run(tts(speech=response.choices[0].message.content))

main()