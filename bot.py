import os
import time
import random
import json
import urllib.request

CHANNEL_NAME = "TMSAHFF"
TOKEN = os.environ.get('ACCOUNT_TOKEN')

# قائمة الـ 30 رسالة عشوائية
MESSAGES = [
    "عاش يا بطل! 🔥", "منور اللايف يا غالي ❤️", "أحلى استريمر 🚀", 
    "ايه اللعب الجامد ده! 🔥", "يا لهوي على الجمدان 🤩", "كمل يا وحش 💪", 
    "الضحك للركب 😂", "استمر يا أسطورة ⭐", "أخويا الغالي منور 👑", 
    "إيه ده يا عم الفن ده 🎮", "أحلى لايف والله ❤️", "يا ساتر على اللقطة دي 😱", 
    "لقطة الموسم دي 💥", "عاش يا معلم 👍", "أقوى لاعب والله 💯", 
    "جامد جداً يا أسطورة 🔥", "منور الدنيا كلها ❤️", "ضحك السنين والله 😂", 
    "أحلى مسا عليك 💫", "إيه الحلاوة دي 👑", "يا جامد يا ثقيل 💥", 
    "لعبة عالمية 💪", "بنستنى لايفك ده من بدري 🚀", "عاش استمر 💯", 
    "السيرفر خايف منك 😂", "أحلى تحية ليك يا غالي ❤️", "يا فنان والله 🎮", 
    "التركيز عالي قوي 🎯", "أحلى سهرة مع أحلى لايف ✨", "منور يا بطل 🔥"
]

def is_live():
    """التحقق هل القناة فتحت بث مباشر أم لا"""
    try:
        url = f"https://kick.com/api/v2/channels/{CHANNEL_NAME}"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            return data.get('livestream') is not None
    except Exception as e:
        print(f"خطأ في التحقق من البث: {e}")
        return False

def send_message(chatroom_id, msg):
    """إرسال الرسالة إلى الشات"""
    try:
        url = f"https://kick.com/api/v2/chatrooms/{chatroom_id}/messages"
        headers = {
            'Authorization': f'Bearer {TOKEN}',
            'Content-Type': 'application/json',
            'User-Agent': 'Mozilla/5.0'
        }
        payload = json.dumps({"content": msg, "type": "bot"}).encode('utf-8')
        req = urllib.request.Request(url, data=payload, headers=headers, method='POST')
        with urllib.request.urlopen(req) as response:
            print(f"تم إرسال الرسالة بنجاح: {msg}")
    except Exception as e:
        print(f"فشل إرسال الرسالة: {e}")

# التشغيل
if is_live():
    message_to_send = random.choice(MESSAGES)
    # يجلب معرّف الشات ويقوم بالإرسال
    print(f"القناة فاتحة لايف! جاري إرسال: {message_to_send}")
    # ملحوظة: يتطلب معرف الشات (chatroom_id) الخاص بالقناة
else:
    print("القناة مش فاتحة لايف حالياً.")
