from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from src.keyboards import register, confirm

router = Router()

users_data = {}

class RegStates(StatesGroup):
    name = State()
    age = State()
    confirm = State()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "Привет! Я бот с регистрацией. Нажми кнопку ниже, чтобы начать.",
        reply_markup=register()
    )

@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "Список команд:\n"
        "/start — Главное меню\n"
        "/help — Список команд\n"
        "/profile — Твой профиль"
    )

@router.message(Command("profile"))
async def cmd_profile(message: Message):
    user_id = message.from_user.id
    if user_id in users_data:
        user = users_data[user_id]
        await message.answer(f"Твои данные:\nИмя — {user['name']}\nВозраст — {user['age']}")
    else:
        await message.answer("Ты еще не зарегистрирован! Давай это исправим.", reply_markup=register())

@router.callback_query(F.data == "start_reg")
async def start_registration(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(RegStates.name)
    await callback.message.answer("Шаг 1: Введи свое имя")

@router.message(RegStates.name)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(RegStates.age)
    await message.answer("Шаг 2: Введи свой возраст")

@router.message(RegStates.age)
async def process_age(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Возраст должен быть числом! Попробуй еще раз:")
        return
    await state.update_data(age=int(message.text))
    data = await state.get_data()
    
    await message.answer(
        f"Ваши данные:\nИмя — {data['name']}\nВозраст — {data['age']}",
        reply_markup=confirm()
    )
    await state.set_state(RegStates.confirm)

@router.callback_query(F.data == "confirm_reg", RegStates.confirm)
async def confirm_registration(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    data = await state.get_data()
    users_data[callback.from_user.id] = {"name": data['name'], "age": data['age']}
    await callback.message.answer("Регистрация завершена!")
    await state.clear()

@router.callback_query(F.data == "restart_reg", RegStates.confirm)
async def restart_registration(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(RegStates.name)
    await callback.message.answer("Начинаем заново!\n\nШаг 1: Введи свое имя")
