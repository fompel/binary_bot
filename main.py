import telebot
import re
from telebot import *

TOKEN = '8599725515:AAHOTFQLu5pbNraV-xE6JnfQZ_E19Bj1viw'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(
        types.KeyboardButton('Десятичная'),
        types.KeyboardButton('Двоичная'),
        types.KeyboardButton('Восьмеричная'),
        types.KeyboardButton('Шестнадцатеричная')
    )

    bot.send_message(
        message.chat.id,
        'Привет! Я бот, который переводит числа между системами счисления.',
        reply_markup=markup
    )


@bot.message_handler(content_types='text')
def reply(message):

    if message.text == 'Десятичная':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton('Из десятичной в двоичную'))
        markup.add(types.KeyboardButton('Из десятичной в восьмеричную'))
        markup.add(types.KeyboardButton('Из десятичной в шестнадцатеричную'))
        bot.send_message(
            message.chat.id,
            'Выберите направление перевода:',
            reply_markup=markup
        )
    elif message.text == 'Из десятичной в двоичную':
        bot.send_message(message.chat.id, 'Введите целое число:')
        bot.register_next_step_handler(message, decimal_to_binary)
    elif message.text == 'Из десятичной в восьмеричную':
        bot.send_message(message.chat.id, 'Введите целое число:')        
        bot.register_next_step_handler(message, decimal_to_octal)
    elif message.text == 'Из десятичной в шестнадцатеричную':
        bot.send_message(message.chat.id, 'Введите целое число:')
        bot.register_next_step_handler(message, decimal_to_hexadecimal)   



    elif message.text == 'Двоичная':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton('Из двоичной в десятичную'))
        markup.add(types.KeyboardButton('Из двоичной в восьмеричную'))
        markup.add(types.KeyboardButton('Из двоичной в шестнадцатеричную'))
        bot.send_message(
            message.chat.id,
            'Выберите направление перевода:',
            reply_markup=markup
        )
    elif message.text == 'Из двоичной в десятичную':
        bot.send_message(message.chat.id, 'Введите двоичное число:')
        bot.register_next_step_handler(message, binary_to_decimal)
    elif message.text == 'Из двоичной в восьмеричную':
        bot.send_message(message.chat.id, 'Введите двоичное число:')
        bot.register_next_step_handler(message, binary_to_octal)  
    elif message.text == 'Из двоичной в шестнадцатеричную':
        bot.send_message(message.chat.id, 'Введите двоичное число:')
        bot.register_next_step_handler(message, binary_to_hexadecimal) 


    elif message.text == 'Восьмеричная':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton('Из восьмеричной в десятичную'))
        markup.add(types.KeyboardButton('Из восьмеричной в двоичную'))
        markup.add(types.KeyboardButton('Из восьмеричной в шестнадцатеричную'))
        bot.send_message(
            message.chat.id,
            'Выберите направление перевода:',
            reply_markup=markup
        )
    elif message.text == 'Из восьмеричной в десятичную':
        bot.send_message(message.chat.id, 'Введите восьмеричное число:')
        bot.register_next_step_handler(message, octal_to_decimal)
    elif message.text == 'Из восьмеричной в двоичную':
        bot.send_message(message.chat.id, 'Введите восьмеричное число:')
        bot.register_next_step_handler(message, octal_to_binary)  
    elif message.text == 'Из восьмеричной в шестнадцатеричную':
        bot.send_message(message.chat.id, 'Введите восьмеричное число:')
        bot.register_next_step_handler(message, octal_to_hexadecimal)


    elif message.text == 'Шестнадцатеричная':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(types.KeyboardButton('Из шестнадцатеричной в десятичную'))
        markup.add(types.KeyboardButton('Из шестнадцатеричной в двоичную'))
        markup.add(types.KeyboardButton('Из Шестнадцатеричной в восьмеричную'))
        bot.send_message(
            message.chat.id,
            'Выберите направление перевода:',
            reply_markup=markup
        )
    elif message.text == 'Из шестнадцатеричной в десятичную':
        bot.send_message(message.chat.id, 'Введите шестнадцатеричное число:')
        bot.register_next_step_handler(message, hexadecimal_to_decimal)
    elif message.text == 'Из шестнадцатеричной в двоичную':
        bot.send_message(message.chat.id, 'Введите шестнадцатеричное число:')
        bot.register_next_step_handler(message, hexadecimal_to_binary)  
    elif message.text == 'Из Шестнадцатеричной в восьмеричную':
        bot.send_message(message.chat.id, 'Введите шестнадцатеричное число:')
        bot.register_next_step_handler(message, hexadecimal_to_octal)

    else:
        bot.send_message(message.chat.id, "Я не понял команду.")


def decimal_to_binary(message):
    try:
        number = int(message.text)
        result = bin(number)[2:]  # убираем 0b
        bot.send_message(message.chat.id, f'Результат: {result}')
    except ValueError:
        bot.send_message(message.chat.id, 'Введите корректное целое число!')

def decimal_to_octal(message):
    try:
        number = int(message.text)
        result = oct(number)[2:]
        bot.send_message(message.chat.id, f'Результат: {result}')    
    except ValueError:
        bot.send_message(message.chat.id, 'Введите корректное целое число!')    

def decimal_to_hexadecimal(message):
    try:
        number = int(message.text)
        result = hex(number)[2:]
        bot.send_message(message.chat.id, f'Результат: {result}')    
    except ValueError:
        bot.send_message(message.chat.id, 'Введите корректное целое число!') 

def binary_to_decimal(message):
    try:
        number = int(message.text, 2)
        bot.send_message(message.chat.id, f'Результат: {number}')    
    except ValueError:
        bot.send_message(message.chat.id, 'Введите корректное двоичное число!')         

def binary_to_octal(message):
    try:
        number = int(message.text, 2)
        result = oct(number)[2:]
        bot.send_message(message.chat.id, f'Результат: {result}')    
    except ValueError:
        bot.send_message(message.chat.id, 'Введите корректное двоичное число!') 

def binary_to_hexadecimal(message):
    try:
        number = int(message.text, 2)
        result = hex(number)[2:]
        bot.send_message(message.chat.id, f'Результат: {result}')    
    except ValueError:
        bot.send_message(message.chat.id, 'Введите корректное двоичное число!') 

def octal_to_decimal(message):
    try:
        number = int(message.text, 8)
        bot.send_message(message.chat.id, f'Результат: {number}')    
    except ValueError:
        bot.send_message(message.chat.id, 'Введите корректное восьмеричное число!')         

def octal_to_binary(message):
    try:
        number = int(message.text, 8)
        result = bin(number)[2:]
        bot.send_message(message.chat.id, f'Результат: {result}')    
    except ValueError:
        bot.send_message(message.chat.id, 'Введите корректное восьмеричное число!') 

def octal_to_hexadecimal(message):
    try:
        number = int(message.text, 8)
        result = hex(number)[2:]
        bot.send_message(message.chat.id, f'Результат: {result}')    
    except ValueError:
        bot.send_message(message.chat.id, 'Введите корректное восьмеричное число!') 

def hexadecimal_to_decimal(message):
    try:
        number = int(message.text, 16)
        bot.send_message(message.chat.id, f'Результат: {number}')    
    except ValueError:
        bot.send_message(message.chat.id, 'Введите корректное шестнадцатеричное число!')         

def hexadecimal_to_binary(message):
    try:
        number = int(message.text, 16)
        result = bin(number)[2:]
        bot.send_message(message.chat.id, f'Результат: {result}')    
    except ValueError:
        bot.send_message(message.chat.id, 'Введите корректное шестнадцатеричное число!') 

def hexadecimal_to_octal(message):
    try:
        number = int(message.text, 16)
        result = oct(number)[2:]
        bot.send_message(message.chat.id, f'Результат: {result}')    
    except ValueError:
        bot.send_message(message.chat.id, 'Введите корректное шестнадцатеричное число!') 

bot.infinity_polling()

