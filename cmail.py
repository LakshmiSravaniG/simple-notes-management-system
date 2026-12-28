import smtplib
from email.message import EmailMessage


def sendmail(to, subject, body):
    server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
    server.login('lsravanig@gmail.com', 'poho dodm qftl zdpl')
    msg = EmailMessage()
    msg['FROM'] = 'lsravanig@gmail.com'
    msg['SUBJECT'] = subject
    msg['TO'] = to
    msg.set_content(body)
    server.send_message(msg)
    server.close()
