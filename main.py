import os
import time
import sys
import math
from dotenv import load_dotenv
from groq import Groq, RateLimitError, APIError, AuthenticationError, APIConnectionError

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

# запрос значения temperature
while True:
    try:
        temperature = float(input("Введите значение temperature от 0 до 2.0:\n"))

        if math.isfinite(temperature):
            if temperature > 2.0:
                print("Вы ввели слишком большое число, попробуйте снова")
            elif temperature < 0:
                print("Вы ввели слишком маленькое число, попробуйте снова")
            else:
                print(f"temperature установлена: {temperature}")
                break
        else:
            print("Вы ввели неверное значение, попробуйте снова")

    except ValueError:
        print("Введите, пожалуйста, число")
        continue

# запрос значения max_completion_tokens
while True:
    try:
        max_completion_tokens = int(input("Введите значение для max_completion_tokens не менее 10:\n"))

        if max_completion_tokens < 10:
            print("Вы ввели слишком маленькое число. Попробуйте снова.")
        else:
            break
    except ValueError:
        print("Введите, пожалуйста, число")
        continue

# разрешение на показ токенов
while True:

    answer_tokens = input("Показывать ли вам promt, completion и total tokens? (y/n)").lower()

    if answer_tokens == "y" or answer_tokens == "n":
        break
    else:
        print("Введите, пожалуйста, y/n")


# запрос значения system
system_message = input("system: ")

user_message = input("user: ")

conversation_history = [
    {"role": "system", "content": system_message}
]

while user_message != "exit":

    attempt_counter = 0

    conversation_history.append({"role": "user", "content": user_message})

    while True:

        if attempt_counter == 3:
            print("Превышено количество попыток")
            sys.exit()

        try:
            # отправка запроса
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=conversation_history,
                temperature=temperature,
                max_completion_tokens=max_completion_tokens
            )

            if answer_tokens == "y":
                usage = response.usage
                print("\nPrompt tokens:", usage.prompt_tokens)
                print("Completion tokens:",usage.completion_tokens)
                print("Total tokens:", usage.total_tokens)

            # извлечение текста из ответа
            answer_text = response.choices[0].message.content

            print("\nAssistant:", answer_text, "\n")

            conversation_history.append({"role": "assistant", "content": answer_text})

            user_message = input("user: ")

            break

        except AuthenticationError:
            print("Ошибка 401: Неверный API-ключ! Проверьте файл .env")
            sys.exit()

        except RateLimitError:
            print("Ошибка 429: Превышен лимит запросов. Подождите минуту")
            time.sleep(60)
            attempt_counter += 1
            continue

        except APIConnectionError:
            print("Проблема при установлении соединения. Повторите попытку")
            time.sleep(5)
            attempt_counter += 1
            continue

        except APIError as e:
            print(f"Ошибка API Groq: {e}")
            sys.exit()

        except Exception as e:
            print(f"Непредвиденная ошибка: {e}")
            sys.exit()
