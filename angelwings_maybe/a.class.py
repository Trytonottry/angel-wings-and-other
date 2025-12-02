# декоднул @allahdec.
import smtplib  # декоднул @allahdec.
from email.mime.text import MIMEText  # декоднул @allahdec.
from email.mime.multipart import MIMEMultipart  # декоднул @allahdec.
import time  # декоднул @allahdec.
from fake_useragent import UserAgent  # декоднул @allahdec.
import os  # декоднул @allahdec.
import colored  # декоднул @allahdec.
from pystyle import *  # декоднул @allahdec.
from termcolor import colored  # декоднул @allahdec.

senders = """
nevorovatt1@gmail.com: ored uvqn mlvs menp
nevorovatt2@gmail.com: rrtj gafh wchj rkhb
nevorovatt3@gmail.com: mtcy jxwl nghm
xxhowsq@gmail.com: fcmm adeq oato gjon
cotiktyn@gmail.com: rhko oxey zpio nmsr
arinacringe@gmail.com: jkwa ewdm vjpe mgxo
vinnieflood0@gmail.com: blpx uyyk izjt bihj
specevoid@gmail.com: zgiz ebkz lgld ohxe
trevorzxasuniga214@gmail.com: egnr eucw jvxg jatq
dellapreston50@gmail.com: qoit huon rzsd eewo
neilfdhioley765@gmail.com: rgco uwiy qrdc gvqh
samuelmnjassey32@gmail.com: lgct cjiw nufr zxjg
allisonikse1922@gmail.com: tozo xrzu qndn mwuq
IvanKarma2000@gmail.com: irlr cggo xksq tlbb
misha28272727@gmail.com: kgwq xvkg jycc ibkm
edittendo0@gmail.com: mzdl lrmx puyq epur
shshsbsbsbwbwvw@gmail.com: jqrx qivo qxjy jejt
Ivan27727272hwhs@gmail.com: ozcu edfd gmgk rkqg
dlyabravla655@gmail.com: kprn ihvr bgia vdys
dlatt6677@gmail.com: usun ruef otzx zcrh
editt1345@gmail.com: hezf xuel hzvz jzur
usppaullewis171@gmail.com: lpiy xqwi apmc xzmv
ftkgeorgeanderson367@gmail.com: okut ecjk hstl nucy
nieedwardbrown533@gmail.com: wvig utku ovjk appd
h56400139@gmail.com: byrl egno xguy ksvf
den.kotelnikov220@gmail.com: xprw tftm lldy ranp
trevorzxasuniga214@gmail.com: egnr eucw jvxg jatq
dellapreston50@gmail.com: qoit huon rzsd eewo
neilfdhioley765@gmail.com: rgco uwiy qrdc gvqh
hhzcharlesbaker201@gmail.com: mcxq vzgm quxy smhh
samuelmnjassey32@gmail.com: lgct cjiw nufr zxjg
allisonikse1922@gmail.com: tozo xrzu qndn mwuq
corysnja1996@gmail.com: pfjk ocbf augx cgiy
maddietrdk1999@gmail.com: rhqb ssiz csar cvot
misha28272727@gmail.com: kgwq xvkg jycc ibkm
dlyabravla655@gmail.com: kprn ihvr bgia vdys
dlatt6677@gmail.com: usun ruef otzx zcrh
Ivan27727272hwhs@gmail.com: ozcu edfd gmgk rkqg
segapro72@gmail.com: ubmq pbrt ujqy orhf
kurokopotok@gmail.com: pxww ewut uffz ufpu
kalievutub@gmail.com: jlwb otxo mppi jvdh
snosakka07@gmail.com: yiro khva gafc lujr
pashageimazahist@gmail.com: edzp fxeq dkww wyyc
snosertg@gmail.com: xlvl yckq xxpd cidh
krabiksigma7@gmail.com: kpkh jyzz zifi umxe
qstkennethadams388@gmail.com: itpz jkrh mtwp escx
usppaullewis171@gmail.com: lpiy xqwi apmc xzmv
ftkgeorgeanderson367@gmail.com: okut ecjk hstl nucy
nieedwardbrown533@gmail.com: wvig utku ovjk appd
h56400139@gmail.com: byrl egno xguy ksvf
den.kotelnikov220@gmail.com: xprw tftm lldy ranp
trevorzxasuniga214@gmail.com: egnr eucw jvxg jatq
dellapreston50@gmail.com: qoit huon rzsd eewo
neilfdhioley765@gmail.com: rgco uwiy qrdc gvqh
hhzcharlesbaker201@gmail.com: mcxq vzgm quxy smhh
samuelmnjassey32@gmail.com: lgct cjiw nufr zxjg
allisonikse1922@gmail.com: tozo xrzu qndn mwuq
corysnja1996@gmail.com: pfjk ocbf augx cgiy
maddietrdk1999@gmail.com: rhqb ssiz csar cvot
sg7548110@gmail.com: qrei amdm xkpb jhrv
dlatt7055@gmail.com: tpzd nxle odaw uqwf


"""

receivers = ['sms@telegram.org', 'corp@telegram.org', 'corona@telegram.org', 'ton@telegram.org', 'ca@telegram.org', 'http@telegram.org', 'recovery@telegram.org', 'marketing@telegram.org', 'api_support@telegram.org', 'enquiries@telegram.org', 'me@telegram.org', '125support@telegram.org', 'ask@telegram.org', 'shyam@telegram.org', 'Stickers@telegram.org', 'vadim@telegram.org', 'ir@telegram.org', 'perekopsky@telegram.org', 'germany@telegram.org', 'hyman@telegram.org', 'qa@telegram.org', 'pavel@telegram.org', 'durov@telegram.org', 'elies@telegram.org', 'ceo@telegram.org', 'mr@telegram.org', 'levlam@telegram.org', 'alex@telegram.org', 'dmca@telegram.org', 'abuse@telegram.org', 'sticker@telegram.org', 'stopCA@telegram.org ', 'recover@telegram.org', 'security@telegram.org', 'spam@telegram.org', 'marta@telegram.org', 'info@telegram.org', 'support@telegram.org', 'security@telegram.org']

banner = """
                ╔════════════════════════════╗
                ║  [1] > Delete Account
                ║  [2] > Delete Channel
                ║  [3] > Delete Bot
                ║   [q] > Exit
                ╚════════════════════════════╝
"""


def menu():  # декоднул @allahdec.
    Write.Print(banner, Colors.white_to_red, interval=0.0000001)
    choice = Write.Input('                      ╚══ select; ', Colors.white_to_red)
    return choice  # декоднул @allahdec.

def send_email(receiver, sendere, senderp, subject, body):  # декоднул @allahdec.
        try:  # декоднул @allahdec.
            msg = MIMEMultipart()
            msg['From'] = sendere
            msg['To'] = receiver
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain'))
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(sendere, senderp)
            server.sendmail(sendere, receiver, msg.as_string())
            time.sleep(3)
            server.quit()
            return True  # декоднул @allahdec.
        except Exception as e:  # декоднул @allahdec.
          return False  # декоднул @allahdec.

banner1 = """
                ╔════════════════════════════╗
                ║  [1] > Spam
                ║  [2] > Personal info
                ║  [3] > Trolling
                ║  [4] > Premium
                ║  [5] > Virtual Number
                ║   [q] > Exit
                ╚════════════════════════════╝
"""
banner2 = """
                ╔════════════════════════════╗
                ║  [1] > Personal Info
                ║  [2] > Animal k!
                ║  [3] > Cp
                ║  [4] > Price
                ║   [q] > Exit
                ╚════════════════════════════╝
"""
banner3 = """
                ╔════════════════════════════╗
                ║  [1] > Osint
                ║   [q] > Exit
                ╚════════════════════════════╝
"""

def main():  # декоднул @allahdec.
    choice = menu()
    if choice == '1':  # декоднул @allahdec.
        Write.Print(banner1, Colors.white_to_red, interval=0.0000001)
        comp_choice = input('╚══ select; ')
        if comp_choice in ('1', '2', '3'):  # декоднул @allahdec.
            username = input('@username: ')
            id = input('Telegram ID: ')
            chat_link = input('Chat link: ')
            violation_link = input('Violation Link: ')
            comp_texts = {
                '1': f'Здравствуйте, уважаемая поддержка. На вашей платформе я нашел пользователя который отправляет много ненужных сообщений - СПАМ. Его юзернейм - {username}, его айди - {id}, ссылка на чат - {chat_link}, ссылка на нарушения - {violation_link}. Пожалуйста примите меры по отношению к данному пользователю.',
                '2': f'Здравствуйте, уважаемая поддержка, на вашей платформе я нашел пользователя, который распространяет чужие данные без их согласия. его юзернейм - {username}, его айди - {id}, ссылка на чат - {chat_link}, ссылка на нарушение/нарушения - {violation_link}. Пожалуйста примите меры по отношению к данному пользователю путем блокировки его акккаунта.',
                '3': f'Здравствуйте, уважаемая поддержка телеграм. Я нашел пользователя который открыто выражается нецензурной лексикой и спамит в чатах. его юзернейм - {username}, его айди - {id}, ссылка на чат - {chat_link}, ссылка на нарушение/нарушения - {violation_link}. Пожалуйста примите меры по отношению к данному пользователю путем блокировки его акккаунта.'
            }
            for i in range(999999):  # декоднул @allahdec.
                for line in senders.strip().split('\n'):  # декоднул @allahdec.
                    sender_email, sender_password = line.split(': ')
                    sender_email = sender_email.strip()
                    sender_password = sender_password.strip()
                    for receiver in receivers:  # декоднул @allahdec.
                        comp_text = comp_texts[comp_choice]
                        comp_body = comp_text.format(username=username.strip(), id=id.strip(), chat_link=chat_link.strip(), violation_link=violation_link.strip())
                        if send_email(receiver, sender_email, sender_password, 'Жалоба на аккаунт телеграм', comp_body):  # декоднул @allahdec.
                            print(colored(f'Sended to {receiver} from {sender_email}!', 'green'))
                        else:  # декоднул @allahdec.
                            print(colored(f'Not sended to {receiver} from {sender_email}!', 'red'))
                        time.sleep(5)
            return None  # декоднул @allahdec.
        elif comp_choice == 'asdxzcxzxqwdqd':  # декоднул @allahdec.
            username = input('@username: ')
            id = input('Telegram id: ')
            comp_texts = {
                '4': f'Здравствуйте, уважаемая поддержка. Я случайно перешел по фишинговой ссылке и утерял доступ к своему аккаунту. Его юзернейм - {username}, его айди - {id}. Пожалуйста удалите аккаунт или обнулите сессии'
            }
            for i in range(999999):  # декоднул @allahdec.
                for line in senders.strip().split('\n'):  # декоднул @allahdec.
                    sender_email, sender_password = line.split(': ')
                    sender_email = sender_email.strip()
                    sender_password = sender_password.strip()
                    for receiver in receivers:  # декоднул @allahdec.
                        comp_text = comp_texts[comp_choice]
                        comp_body = comp_text.format(username=username.strip(), id=id.strip())
                        if send_email(receiver, sender_email, sender_password, 'Я утерял свой аккаунт в телеграм', comp_body):  # декоднул @allahdec.
                            print(colored(f'Sended to {receiver} from {sender_email}!', 'green'))
                        else:  # декоднул @allahdec.
                            print(colored(f'Not Sended to {receiver} from {sender_email}!', 'red'))

            return None  # декоднул @allahdec.
        elif comp_choice in ('5', '4'):  # декоднул @allahdec.
          username = input('username: ')
          id = input('Telegram Id: ')
          comp_texts = {
              '5': f'Добрый день поддержка Telegram!Аккаунт {username} , {id} использует виртуальный номер купленный на сайте по активации номеров. Отношения к номеру он не имеет, номер никак к нему не относиться.Прошу разберитесь с этим. Заранее спасибо!',
              '4':f'Добрый день поддержка Telegram! Аккаунт {username} {id} приобрёл премиум в вашем мессенджере чтобы рассылать спам-сообщения и обходить ограничения Telegram.Прошу проверить данную жалобу и принять меры!',
             }
          for i in range(999999):  # декоднул @allahdec.
            for line in senders.strip().split('\n'):  # декоднул @allahdec.
                    sender_email, sender_password = line.split(': ')
                    sender_email = sender_email.strip()
                    sender_password = sender_password.strip()
                    for receiver in receivers:  # декоднул @allahdec.
                        comp_text = comp_texts[comp_choice]
                        comp_body = comp_text.format(username=username.strip(), id = id.strip())
                        if send_email(receiver, sender_email, sender_password, 'Жалоба на пользователя телеграм', comp_body):  # декоднул @allahdec.
                            print(colored(f'Sended to {receiver} from {sender_email}!', 'green'))
                        else:  # декоднул @allahdec.
                            print(colored(f'Not Sended to {receiver} from {sender_email}!', 'red'))

          return None  # декоднул @allahdec.
        return None  # декоднул @allahdec.
    elif choice == '2':  # декоднул @allahdec.
        Write.Print(banner2, Colors.white_to_red, interval=0.0000001)
        ch_choice = input('╚══ select; ')
        if ch_choice in ('1', '2', '3', '4'):  # декоднул @allahdec.
            channel_link = input('Channel Link: ')
            channel_violation = input('Violation Link: ')
            comp_texts = {
                '1': f'Здравствуйте, уважаемая поддержка телеграм. На вашей платформе я нашел канал, который распространяет личные данные невинных людей. Ссылка на канал - {channel_link}, сслыки на нарушения - {channel_violation}. Пожалуйста заблокируйте данный канал.',
                '2': f'Здравствуйте, уважаемая поддержка телеграма. На вашей платформе я нашел канал который распространяет жестокое обращение с животными. Ссылка на канал - {channel_link}, сслыки на нарушения - {channel_violation}. Пожалуйста заблокируйте данный канал.',
                '3': f'Здравствуйте, уважаемая поддержка телеграма. На вашей платформе я нашел канал который распространяет порнографию с участием несовершеннолетних. Ссылка на канал - {channel_link}, сслыки на нарушения - {channel_violation}. Пожалуйста заблокируйте данный канал.',
                  '4': f'Здравствуйте,уважаемый модератор телеграмм,хочу пожаловаться вам на канал,который продает услуги доксинга, сваттинга. Ссылка на телеграмм канал:{channel_link} Ссылка на нарушение:{channel_violation} Просьба заблокировать данный канал.'

            }
            for i in range(999999):  # декоднул @allahdec.
                for line in senders.strip().split('\n'):  # декоднул @allahdec.
                    sender_email, sender_password = line.split(': ')
                    sender_email = sender_email.strip()
                    sender_password = sender_password.strip()
                    for receiver in receivers:  # декоднул @allahdec.
                        comp_text = comp_texts[ch_choice]
                        comp_body = comp_text.format(channel_link=channel_link.strip(), channel_violation=channel_violation.strip())
                        if send_email(receiver, sender_email, sender_password, 'Жалоба на телеграм канал', comp_body):  # декоднул @allahdec.
                            print(colored(f'Sended to {receiver} from {sender_email}!', 'green'))
                        else:  # декоднул @allahdec.
                            print(colored(f'Not Sended to {receiver} from {sender_email}!', 'red'))

            return None  # декоднул @allahdec.
        return None  # декоднул @allahdec.
    elif choice == '3':  # декоднул @allahdec.
        Write.Print(banner3, Colors.white_to_red, interval=0.0000001)
        bot_ch = input('╚══ select; ')
        if bot_ch == '1':  # декоднул @allahdec.
          bot_user = input('@username: ')
          comp_texts = {
                '1': f'Здравствуйте, уважаемая поддержка телеграм. На вашей платформе я нашел бота, который осуществляет поиск по личным данным ваших пользователей. Ссылка на бота - {bot_user}. Пожалуйста разберитесь и заблокируйте данного бота.'
           }
          for i in range(999999):  # декоднул @allahdec.
            for line in senders.strip().split('\n'):  # декоднул @allahdec.
                    sender_email, sender_password = line.split(': ')
                    sender_email = sender_email.strip()
                    sender_password = sender_password.strip()
                    for receiver in receivers:  # декоднул @allahdec.
                        comp_text = comp_texts[bot_ch]
                        comp_body = comp_text.format(bot_user = bot_user.strip())
                        if send_email(receiver, sender_email, sender_password, 'Жалоба на бота телеграм', comp_body):  # декоднул @allahdec.
                            print(colored(f'Sended to {receiver} from {sender_email}!', 'green'))
                        else:  # декоднул @allahdec.
                            print(colored(f'Not Sended to {receiver} from {sender_email}!', 'red'))

          return None  # декоднул @allahdec.
        return None  # декоднул @allahdec.
    elif choice == 'q':  # декоднул @allahdec.
      print('Exiting to main menu...')
      os.system('python angelwings.py')
      return None  # декоднул @allahdec.
    else:  # декоднул @allahdec.
        print(colored('Unknown argument', 'red'))
        os.system('python angelwings.py')
        return None  # декоднул @allahdec.

if __name__ == '__main__':  # декоднул @allahdec.
    main()