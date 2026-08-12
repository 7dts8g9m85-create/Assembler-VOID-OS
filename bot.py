import os
import telebot

TOKEN = os.environ.get('BOT_TOKEN')
bot = telebot.TeleBot(TOKEN)

user_data = {}

def get_user_storage(user_id):
    if user_id not in user_data:
        user_data[user_id] = {'active_key': None, 'files': {}}
    return user_data[user_id]

def encrypt_text(text, key):
    encrypted = ""
    for i, char in enumerate(text):
        shift = int(key[i % 10])
        encrypted += chr(ord(char) + shift)
    return encrypted

def decrypt_text(text, key):
    decrypted = ""
    for i, char in enumerate(text):
        shift = int(key[i % 10])
        decrypted += chr(ord(char) - shift)
    return decrypted

@bot.message_handler(commands=['start', 'menu'])
def send_welcome(message):
    text = (
        "```text\n"
        "=====================================================\n"
        " SYSTEM NAME: Assembler VOID-OS (Telegram Edition)\n"
        " VERSION:     1.1 Alpha\n"
        " AUTHOR:      Golubev Enterprise (C) 2026\n"
        "=====================================================\n"
        "Welcome to Assembler VOID-OS 1.1 Alpha!\n\n"
        "ДОСТУПНЫЕ КОМАНДЫ:\n"
        "/key <10 цифр> - Установить 10-значный ключ шифрования\n"
        "/file_create <имя> <текст> - Создать зашифрованный файл\n"
        "/file_read <имя> - Прочитать файл\n"
        "/file_list - Список всех файлов в системе\n"
        "=====================================================\n"
        "```"
    )
    bot.send_message(message.chat.id, text, parse_mode="MarkdownV2")

@bot.message_handler(commands=['key'])
def set_key(message):
    storage = get_user_storage(message.from_user.id)
    args = message.text.split()
    if len(args) > 1 and len(args[1]) == 10 and args[1].isdigit():
        storage['active_key'] = args[1]
        bot.reply_to(message, f"
http://googleusercontent.com/immersive_entry_chip/0
http://googleusercontent.com/immersive_entry_chip/1
http://googleusercontent.com/immersive_entry_chip/2
http://googleusercontent.com/immersive_entry_chip/3
http://googleusercontent.com/immersive_entry_chip/4
http://googleusercontent.com/immersive_entry_chip/5
http://googleusercontent.com/immersive_entry_chip/6
http://googleusercontent.com/immersive_entry_chip/7

4. **Сохрани:**
   Нажми зелёную кнопку **`Commit changes...`** в правом верхнем углу (и подтверди в всплывающем окне).

Этот способ создаёт файл чисто с нуля, без всяких ошибок с тегами! Должно сработать сразу.
