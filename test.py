import re

# """
# Символьные классы

# \d - цифра(0-9)
# \w - буква, цифра или подчеркивание
# \s - пробел
# . любой символ
# \D - не цифры
# \W - не буква, цифра или подчеркивание
# \S - не пробел
# """

# text = 'Привет 123 мир'

# matches = re.findall(r'.', text)
# print(matches)

# a = 'Раз, Два. 12'

# c = re.findall(r'\d', a)
# print(c)
# c1 = re.findall(r'\D', a)
# print(c1)

# """
# Квантификаторы

# * - 0 или более повторов
# + - 1 или более повторов
# ? - 0 или 1 раз
# {n} - ровно n повторов
# {n,m} - от n до m повторов
# """

# a1 = 'Привет 999462!'

# c2 = re.findall(r'\d+', a1)
# print(c2)
# c3 = re.findall(r'\D*', a1)
# print(c3)
# c4 = re.findall(r'\d{3}', a1)
# print(c4)

# date = '29-11-2025'

# a = re.findall(r'(\d{2})-(\d{2})-(\d{4})', date)
# print(a)

# pattern = r'(?P<day>\d{2})-(?P<month>\d{2})-(?P<year>\d{4})'
# print(re.findall(pattern, date))

# """
# Якоря

# ^ - начало строки
# $ - конец строки
# """
# d = 'Hello world'
# print(re.findall(r'^\d+$', d))
# print(re.findall(r'^Hello world$', d))

''' Десятичная --- Двоичная '''

x = int(input('Введите число'))
if x >= 0:
    a = bin(x)
    print(a.translate({ord('b'): None}))



@bot.message_handler(['start'])
def start(message):
    bot.send_message(message.chat.id, 'Привет! Я бот, который умеет переводить числа в другие системы счисления(десятичная,двоичная,восьмеричная,шестнадцатеричная).')
    markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
    butt1=types.KeyboardButton('Десятичная')
    butt2=types.KeyboardButton('Двоичная')
    butt3=types.KeyboardButton('Восьмеричная')
    butt4=types.KeyboardButton('Шестнадцатеричная')
    markup.add(butt1,butt2,butt3,butt4)
    bot.send_message(message.chat.id, 'Выберите систему счисления.', reply_markup=markup)

@bot.message_handler(content_types='text')
def reply(message):
    if message.text == ('Десятичная'):
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        butt8=types.KeyboardButton('Из десятичной в двоичную')
        butt5=types.KeyboardButton('Из десятичной в восьмеричную')
        butt6=types.KeyboardButton('Из десятичной в шестнадцатеричную')
        markup.add(butt8,butt5,butt6)
        bot.send_message(message.chat.id, 'В какую истему счисления вы хотите перевести?', reply_markup=markup)
        bot.register_next_step_handler(message, binary)

    if message.text == ('Двоичная'):
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        butt7=types.KeyboardButton('Из двоичной в десятичную')
        butt5=types.KeyboardButton('Из двоичной в восьмеричную')
        butt6=types.KeyboardButton('Из двоичной в шестнадцатеричную')
        markup.add(butt7,butt5,butt6)
        bot.send_message(message.chat.id, 'В какую истему счисления вы хотите перевести?', reply_markup=markup)

    if message.text == ('Восьмеричная'):
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        butt7=types.KeyboardButton('Из восьмеричной в десятичную')
        butt8=types.KeyboardButton('Из восьмеричной в двоичную')
        butt6=types.KeyboardButton('Из восьмеричной в шестнадцатеричную')
        markup.add(butt7,butt8,butt6)
        bot.send_message(message.chat.id, 'В какую истему счисления вы хотите перевести?', reply_markup=markup)

    if message.text == ('Шестнадцатеричная'):
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        butt7=types.KeyboardButton('Из шестнадцатеричной в десятичную')
        butt8=types.KeyboardButton('Из шестнадцатеричной в двоичную')
        butt5=types.KeyboardButton('Из шестнадцатеричной в восьмеричную')
        markup.add(butt7,butt8,butt5)
        bot.send_message(message.chat.id, 'В какую истему счисления вы хотите перевести?', reply_markup=markup)

def binary(message):
    if message.text == ('Из десятичной в двоичную'):
        bot.send_message(message.chat.id, 'Введите целое число.')
        number = int(bin(message.text))
        bot.send_message(message.chat.id, f'Вот результат: {number.translate({ord('b'): None})}')
