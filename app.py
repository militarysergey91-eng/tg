from flask import Flask, jsonify
import threading
import os
import logging
from bot import dp, executor

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

def run_bot():
    """Запускает polling бота в отдельном потоке"""
    executor.start_polling(dp, skip_updates=True)

@app.route('/')
def index():
    return jsonify({"status": "alive", "service": "Telegram Bot"})

@app.route('/health')
def health():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    # Запускаем бота в фоновом потоке
    bot_thread = threading.Thread(target=run_bot)
    bot_thread.daemon = True  # поток завершится при завершении основного процесса
    bot_thread.start()
    
    # Запускаем Flask-сервер (Render требует, чтобы приложение слушало порт)
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False, use_reloader=False)