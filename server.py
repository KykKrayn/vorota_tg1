from flask import Flask, request, jsonify
from flask_cors import CORS
import requests, os

app = Flask(__name__)
CORS(app)  # ✅ разрешает запросы с внешних сайтов

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

@app.route('/send', methods=['POST'])
def send():
    data = request.get_json()
    name = data.get('name')
    phone = data.get('phone')

    if not name or not phone:
        return jsonify({'error': 'Поля обязательны'}), 400

    text = f"📩 Новая заявка:\n👤 Имя: {name}\n📞 Телефон: {phone}"

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    r = requests.post(url, data={'chat_id': CHAT_ID, 'text': text})

    if r.status_code == 200:
        return jsonify({'status': 'ok'})
    else:
        return jsonify({'error': 'Ошибка Telegram'}), 500

if __name__ == '__main__':
    app.run()