# декоднул @allahdec.
import string  # декоднул @allahdec.
import smtplib  # декоднул @allahdec.
from email.mime.text import MIMEText  # декоднул @allahdec.
from email.mime.multipart import MIMEMultipart  # декоднул @allahdec.
import requests  # декоднул @allahdec.
import time  # декоднул @allahdec.
import random  # декоднул @allahdec.
from fake_useragent import UserAgent  # декоднул @allahdec.
from datetime import datetime  # декоднул @allahdec.
import platform  # декоднул @allahdec.
import socket  # декоднул @allahdec.
import colorama  # декоднул @allahdec.
import os  # декоднул @allahdec.
import base64  # декоднул @allahdec.
import itertools  # декоднул @allahdec.
from threading import Thread  # декоднул @allahdec.
green = colorama.Fore.LIGHTGREEN_EX
senders = {
    "leha.savichev.85@mail.ru": "gFPHskx63aEzN6tAjgMt",
    "vasina.darya.2000@mail.ru": "Ly7s96Fs5Q4UNRjVHVMk",
    "milana.nikitina.2006@mail.ru": "8RqjzVxG5ezQxxiPqWbG",
    "anna-volkova-1987-volkova@mail.ru": "HhgGgSVC4Usq3kuneDze",
    "alya.andriyevskikh@mail.ru": "yk4AqeNrggudH9X943yu",
    "darina.naraykina@mail.ru": "EUXWUR8Vfz0vmg6AE2RU",
    "danil.shutenko.82@mail.ru": "DqLsXiz8i0xfXSN30APh",
    "vitya.mzhelskiy.03@mail.ru": "JLL0FrbYQhhXedgXY6v9",
    "brashnikov012@mail.ru": "rq5r2J9ALsCHmg7HdM6p",
    "viktoro111@mail.ru": "KZQDvvivuGgc0esmA2S0",
    "daryia017@mail.ru": "G0ERbunCY6eUpnhpdAUw",
    "andreevma075@mail.ru": "BRkjGfau16hUmzw3ZhZ5",
    "kydishkun001@mail.ru": "bs9XdzHV3i9mTKfNeTyv",
    "shkil120@mail.ru": "ufkpr7dLX4n6dmyXuvWk",
    "raterov911@mail.ru": "M00a9DRwXqafxS0sxfwd"
}

recievers = {
    "support@telegram.org",
    "dmca@telegram.org",
    "security@telegram.org",
    "sms@telegram.org",
    "info@telegram.org",
    "marta@telegram.org",
    "spam@telegram.org",
    "alex@telegram.org",
    "abuse@telegram.org",
    "pavel@telegram.org",
    "durov@telegram.org",
    "elies@telegram.org",
    "ceo@telegram.org",
    "mr@telegram.org",
    "levlam@telegram.org",
    "perekopsky@telegram.org",
    "recover@telegram.org",
    "germany@telegram.org",
    "hyman@telegram.org",
    "qa@telegram.org",
    "Stickers@telegram.org",
    "ir@telegram.org",
    "vadim@telegram.org",
    "shyam@telegram.org",
    "stopca@telegram.org",
    "support@telegram.org",
    "ask@telegram.org",
    "125support@telegram.org",
    "me@telegram.org",
    "enquiries@telegram.org",
    "api_support@telegram.org",
    "marketing@telegram.org",
    "ca@telegram.org",
    "recovery@telegram.org",
    "http@telegram.org",
    "corp@telegram.org",
    "corona@telegram.org",
    "ton@telegram.org",
    "sticker@telegram.org"}


def clear():  # декоднул @allahdec.
    osname = platform.system()
    if osname == "Windows":  # декоднул @allahdec.
        os.system('cls')
    else:  # декоднул @allahdec.
        os.system('clear')


def send_email(receiver, sender_email, sender_password, subject, body):  # декоднул @allahdec.
    for sender_email, sender_password in senders.items():  # декоднул @allahdec.
        try:  # декоднул @allahdec.
            msg = MIMEMultipart()
            msg['From'] = sender_email
            msg['To'] = receiver
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain'))
            server = smtplib.SMTP('smtp.mail.ru', 587)
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, receiver, msg.as_string())
            time.sleep(3)
            server.quit()
            return True  # декоднул @allahdec.
        except Exception as e:  # декоднул @allahdec.
            continue  # декоднул @allahdec.
    return False  # декоднул @allahdec.


def handle_complaint(senders, receivers):  # декоднул @allahdec.
    total_emails = len(senders) * len(receivers)
    sent_emails = 0


unban = green + """
╔═══ Got banned for?
[1] Doxxing
[2] Trolling"""
print(unban)
complaint_choice = input(green + "╚══ select; ")

if complaint_choice in ["1", "2"]:  # декоднул @allahdec.
    clear()
    number = input(green + "      ╚══ number; ")
    complaint_texts = {
        "1":
        f"Здравствуйте мой аккаунт с номером: " + number + "был взломан и некое время находился в руках тех кто его взломал и недавно я смог востановить доступ к данному аккаунту но на нем имеется блокировка и я не могу в него войсти, просьба разблокировать аккаунт",
        "2":
        f"Здравствуйте мой аккаунт с номером: " + number + "был взломан и некое время находился в руках тех кто его взломал и недавно я смог востановить доступ к данному аккаунту но на нем имеется блокировка и я не могу в него войсти, просьба разблокировать аккаунт"}


    for _ in range(len(senders) * len(recievers)):  # декоднул @allahdec.
        sender_email, sender_password = random.choice(list(senders.items()))
        receiver_email = random.choice(list(recievers))
        complaint_text = complaint_texts[complaint_choice]
        complaint_body = complaint_text.format(
            number=number.strip())
        send_email(receiver_email, sender_email, sender_password,
                   "Взлом telegram аккаунта", complaint_body)
        print(green + "[!] Sent")
        sent_email = 0
else:  # декоднул @allahdec.
    input(
        green +
        "[!] Произошла ошибка, перепроверьте вводимые данные и нажмите ENTER для возврата в главное меню\n"
    )
    clear()
    os.system("python main.py")
if __name__ == "__main__":  # декоднул @allahdec.
    handle_complaint(senders, recievers)