from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def register() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Зарегистрироваться", callback_data="start_reg")]
    ])

def confirm() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Подтвердить", callback_data="confirm_reg")],
        [InlineKeyboardButton(text="Начать заново", callback_data="restart_reg")]
    ])