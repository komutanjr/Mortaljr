import telebot
import time
import threading

# Bot token
bot = telebot.TeleBot("8524119821:AAHWSPXyGAoTvvo9TE_PAVF-4D52m6TLaFs")

# Mesaj
MESSAGE = "KOMUTAN ÜSTAD1 Y4N4B1L1N YØK İN4TL4S AN4N4 SOL KR4SE ÇAK1C4M XD !  ^+"

# Aktif spam durumu
is_spamming = False
current_chat_id = None

def spam_message():
    """Mesajı gönderme döngüsü"""
    global is_spamming
    
    counter = 0
    while is_spamming:
        try:
            bot.send_message(current_chat_id, MESSAGE)
            counter += 1
            print(f"📤