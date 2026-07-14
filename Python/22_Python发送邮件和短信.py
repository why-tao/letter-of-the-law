"""
    Python 通过名为smtplib的模块将这些操作简化成了SMTP_SSL对象，通过该对象的login和send_mail方法，就能够完成发送邮件的操作。
"""
import smtplib
from email.header import Header
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


# 创建邮件主体对象
email = MIMEMultipart()
# 设置发件人、收件人和主题
email['From'] = 'xxxxx@126.com'
email['To'] = 'xxxxxx@qq.com;zzzzzzz@1000phone.com'
email['Subject'] = Header('邮件主题', 'utf-8')
# 添加邮件正文内容
content = """邮件
正文
内容
"""
email.attach(MIMEText(content, 'plain', 'utf-8'))

# 创建SMTP_SSL对象（连接邮件服务器）
smtp_obj = smtplib.SMTP_SSL('smtp.126.com', 465)
# 通过用户名和授权码进行登录
smtp_obj.login('xxxxxxx@126.com', '邮件服务器的授权码')
# 发送邮件（发件人、收件人、邮件内容（字符串））
smtp_obj.sendmail(
    'xxxxxxx@126.com',
    ['xxxxxx@qq.com', 'zzzzzzzz@1000phone.com'],
    email.as_string()
)


"""
    如果要发送带有附件的邮件，只需要将附件的内容处理成 BASE64 编码，那么他就和普通的文本内容几乎没有区别。
    BASE64 是一种基于64个可打印字符来表示二进制的表示方法，常用于某些需要表示、传输、存储二进制数据的场合，电子邮件就是其中之一。
    Python标准库的 base64 模块提供了对 BASE64 编解码的支持。

    为了方便使用，封装成了函数。
"""
import smtplib
from email.header import Header
from email.mime.multipart import MIMEMultipart
from urllib.parse import quote


# 邮件服务器域名
EMAIL_HOST = 'smtp.126.com'
# 邮件服务端口（通常是465）
EMAIL_PORT = 465
# 登录邮件服务器的账号
EMAIL_USER = 'xxxxxxx@126.com'
# 开通SMTP服务的授权码
EMAIL_AUTH = '邮件服务器的授权码'



def send_email(*, from_user, to_user, subject='', content='', filenames=[]):
    """发送邮件
    :param from_user: 发件人
    :param to_user: 收件人，多个收件人用英文逗号进行分隔
    :subject: 邮件的主题
    :content: 邮件的正文内容
    :filenames: 附件要发送的文件路径
    """
    email = MIMEMultipart()
    email['Frome'] = from_user
    email['To'] = to_user
    email['Sbuject'] = subject

    message = MIMEMultipart(content, 'plain', 'utf-8')
    email.attach(message)
    for filename in filenames:
        with open(filename, 'rb')as file:
            pos = filename.rfind('/')
            display_filename = filename[pos + 1:] if pos >= 0 else filename
            display_filename = quote(display_filename)
            attachment = MIMEText(file.read(), 'base64', 'utf-8')
            attachment['content-type'] = 'application/octet-stream'
            attachment['content-disposition'] = f'attchment; filename="{display_filename}"'
            email.attach(attachment)
    smtp = smtplib.SMTP_SSL(EMAIL_HOST, EMAIL_PORT)
    smtp.login(EMAIL_USER, EMAIL_AUTH)
    smtp.sendmail(from_user, to_user.split(';'), email.as_string)

"""
    发送短信也是项目中常见的功能，网站的注册码、验证码、营销信息基本上都是通过短信来发送给用户的。
    发送短信需要三方平台的支持，下面我们以螺丝帽平台为例，为大家介绍如何用 Python 程序发送短信。
    注册账号和购买短信服务的细节我们不在这里进行赘述，大家可以咨询平台的客服。


"""
import random

import requests


def send_message_by_luosimao(tel, message):
    """发送短信（调用螺丝帽短信网关）"""
    resp = requests.post(
        url='http://sms-api.luosimao.com/v1/send.json',
        auth=('api', 'key-注册成功后平台分配的KEY'),
        data={
            'mobile': tel,
            'message': message
        },
        timeout=10,
        verify=False
    )
    return resp.json()


def gen_mobile_code(length=6):
    """生成指定长度的手机验证码"""
    return ''.join(random.choices('0123456789', k=length))


def main():
    code = gen_mobile_code()
    message = f'您的短信验证码是{code}，打死也不能告诉别人哟！【Python小课】'
    print(send_message_by_luosimao('13500112233', message))


if __name__ == '__main__':
    main()
