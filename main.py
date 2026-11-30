import os
from dotenv import load_dotenv
from groq import Groq

# добавляем переменные из .env в окружение
load_dotenv()

# получаем значения переменных из окружения
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY не найден в файле .env")

# создаем клиент для взаимодействия с GroqAPI
client = Groq(
    api_key=api_key
)

system_message = input("system: ")

user_message = input("user: ")

conversation_history = [
    {"role": "system", "content": system_message}
]

while user_message != "exit":

    conversation_history.append({"role": "user", "content": user_message})

    # отправка запроса
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=conversation_history
    )

    # извлечение текста из ответа
    answer_text = response.choices[0].message.content
    print("Assistant:", answer_text)

    conversation_history.append({"role": "assistant", "content": answer_text})

    user_message = input("user: ")

