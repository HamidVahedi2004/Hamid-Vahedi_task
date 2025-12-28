from aiogram import types, Dispatcher

async def Start_Command(message: types.Message):
    await message.answer("Hi,Well come")
    

async def echo_message(message: types.Message):
    await message.answer(f"you said {{message.text}}")
    
def register_handlers(dp: Dispatcher):
    dp.register_message_handler(Start_Command, commands=["start"])
    dp.register_message_handler(echo_message)