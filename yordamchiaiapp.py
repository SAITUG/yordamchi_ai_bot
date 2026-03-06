# api_key = 'dQmgb52ELKEsfWKYHxtbUFyfJ15PbFHk'
TOKEN = '8603127593:AAFGbeD-kzrKh5PWh_ajozyQCGaRnMxHURs'
import asyncio
from mistralai import Mistral
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

api_key = 'dQmgb52ELKEsfWKYHxtbUFyfJ15PbFHk'

dp = Dispatcher()

client = Mistral(api_key=api_key)

# Har bir user uchun chat tarix
user_memory = {}


def ai_compiler(user_id, user_content):

    # Agar user birinchi marta yozsa
    if user_id not in user_memory:
        user_memory[user_id] = [
            {
                "role": "system",
                "content": "Your name is Yordamchi AI. You were created by SAITUG. Answer users in Uzbek language."
            }
        ]

    # user xabarini qo'shamiz
    user_memory[user_id].append(
        {
            "role": "user",
            "content": user_content
        }
    )

    response = client.chat.complete(
        model="mistral-large-latest",
        messages=user_memory[user_id]
    )

    answer = response.choices[0].message.content

    # AI javobini ham tarixga qo'shamiz
    user_memory[user_id].append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # Chat juda uzun bo‘lib ketmasligi uchun
    user_memory[user_id] = user_memory[user_id][-12:]

    return answer


# /start komandasi
@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Salom!\n\n"
        "Men Yordamchi AI botman.\n"
        "Menga savol yozing.\n"
        "Suniy intelekt SAITUG tomonidan sinovda !!!"
        "Ushbu botda markdownlar o'cmay qolgan bo'lishi mumkin !!!"
    )


# /clear komandasi
@dp.message(Command("clear"))
async def clear_chat(message: Message):
    user_id = message.from_user.id

    if user_id in user_memory:
        del user_memory[user_id]

    await message.answer("Chat tarixi tozalandi ✅")


# Oddiy xabarlar
@dp.message()
async def chat_ai(message: Message):

    user_id = message.from_user.id
    text = message.text
    answer = ai_compiler(user_id, text)

    await message.answer(answer)


# Botni ishga tushirish
async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())