import os
from dotenv import load_dotenv
from groq import Groq

# добавляем переменные из .env в окружение
load_dotenv()

# получаем значения переменных из окружения
api_key = os.getenv("GROQ_API_KEY")

# создаем клиент для взаимодействия с GroqAPI
client = Groq(
    api_key=api_key
)

# отправка запроса
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": "привет, напиши слово 'жопочлен' и посмейся над этим словом, ведь оно смешное"
        }
    ]
)

# извлечение текста из ответа
answer_text = response.choices[0].message.content
print("Assistant:", answer_text)

