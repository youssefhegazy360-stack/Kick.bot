import os
import random
import json
import urllib.request

CHANNEL_NAME = "TMSAHFF"
TOKEN = os.environ.get('ACCOUNT_TOKEN')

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

def get_channel_info():
    try:
        url = f"https://kick.com/api/v2/channels/{CHANNEL_NAME}"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            is_live = data.get('livestream') is not None
            chatroom_id = data.get('chatroom', {}).get('id')
            return is_live, chatroom_id
    except Exception as e:
        print(f"خطأ في جلب بيانات القناة: {e}")
        return False, None

def send_message(chatroom_id, msg):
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

is_live, chatroom_id = get_channel_info()

if is_live and chatroom_id:
    msg = random.choice(MESSAGES)
    print(f"القناة فاتحة لايف! جاري إرسال: {msg}")
    send_message(chatroom_id, msg)
else:
    print("القناة مش فاتحة لايف حالياً.")
