from flask import Flask, request, jsonify
import telebot
import os
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Telegram Bot Token
TELEGRAM_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', 'YOUR_TOKEN_HERE')
bot = telebot.TeleBot(TELEGRAM_TOKEN)

# 米斯的回复
def mis_reply(text):
    text_lower = text.lower()
    
    if '/start' in text_lower or '/help' in text_lower:
        return "👋 你好星尘！我是米斯～\n随时为你服务！"
    elif '你好' in text or 'hi' in text_lower:
        return "你好呀！😊"
    elif '谢谢' in text:
        return "不客气～✨"
    elif '虾虾' in text or '小尘' in text:
        return "🦐 是我的AI伙伴！"
    elif '?' in text or '？' in text:
        return f"问题：{text}\n\n我在思考..."
    else:
        return f"收到：{text}\n\n我是米斯，你的AI助手！"

# Webhook处理
@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        data = request.get_json()
        if 'message' in data:
            msg = data['message']
            chat_id = msg['chat']['id']
            text = msg.get('text', '')
            
            reply = mis_reply(text)
            bot.send_message(chat_id, reply)
            
        return jsonify({'ok': True})
    except Exception as e:
        logger.error(f"Webhook error: {e}")
        return jsonify({'error': str(e)}), 500

# 设置webhook
@app.route('/set_webhook')
def set_webhook():
    try:
        url = f"https://{request.host}/webhook"
        bot.set_webhook(url=url)
        return jsonify({'success': True, 'url': url})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# 主页
@app.route('/')
def home():
    return jsonify({
        'service': 'Mis Telegram Bot',
        'status': 'running',
        'endpoint': '/webhook'
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 3000))
    
    # 生产环境用webhook，开发环境用轮询
    if os.environ.get('VERCEL'):
        logger.info("生产环境：等待webhook")
    else:
        logger.info("开发环境：启动轮询")
        import threading
        def poll():
            bot.polling(none_stop=True)
        threading.Thread(target=poll, daemon=True).start()
    
    app.run(host='0.0.0.0', port=port)