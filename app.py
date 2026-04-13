from flask import Flask, request, jsonify
import telebot
import os
import logging
import requests

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 初始化Flask应用
app = Flask(__name__)

# 从环境变量获取Telegram Bot Token
TELEGRAM_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN')
if not TELEGRAM_TOKEN:
    logger.error("请设置 TELEGRAM_BOT_TOKEN 环境变量")
    # 为了演示，这里使用一个假的token，实际使用时需要替换
    TELEGRAM_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"

# 初始化Telegram Bot
bot = telebot.TeleBot(TELEGRAM_TOKEN)

# 存储对话上下文（简单内存存储，生产环境建议用数据库）
user_contexts = {}

class MisAssistant:
    """米斯助手核心逻辑"""
    
    def __init__(self):
        self.name = "米斯"
        self.personality = "活泼可爱但靠谱认真"
    
    def generate_response(self, user_id, message_text):
        """生成回复（这里可以连接Hermes Agent或其他AI服务）"""
        
        # 获取用户上下文
        context = user_contexts.get(user_id, {"history": []})
        
        # 简单的回复逻辑（实际可以替换为AI模型调用）
        if "你好" in message_text or "hi" in message_text.lower():
            response = f"你好呀星尘！我是{self.name}～ 😊\n\n随时为你服务！"
        
        elif "谢谢" in message_text:
            response = "不用客气啦！能帮到你就好～ ✨"
        
        elif "做什么" in message_text or "功能" in message_text:
            response = "我可以：\n• 回答各种问题\n• 帮你思考和分析\n• 写作和创意\n• 技术问题解答\n• 陪你聊天～"
        
        elif "虾虾" in message_text or "小尘" in message_text:
            response = "虾虾和小尘是我的AI伙伴呢！我们在星尘的AI生态里各司其职～ 🦐✨"
        
        else:
            # 默认回复 - 这里可以替换为真正的AI调用
            response = f"收到你的消息啦：\"{message_text}\"\n\n我是{self.name}，你的专属AI助手！需要我帮你做什么呢？"
        
        # 更新上下文
        context["history"].append({
            "user": message_text,
            "assistant": response,
            "timestamp": os.times().elapsed
        })
        # 只保留最近10条历史
        if len(context["history"]) > 10:
            context["history"] = context["history"][-10:]
        
        user_contexts[user_id] = context
        
        return response

# 初始化助手
assistant = MisAssistant()

# Telegram消息处理器
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    """处理/start和/help命令"""
    welcome_text = """
👋 你好星尘！我是米斯～ 

我是你的专属AI助手，可以：
• 回答各种问题
• 帮你思考和分析
• 写作和创意支持
• 技术问题解答
• 陪你聊天

直接发送消息就可以开始对话啦！

命令列表：
/start - 显示此欢迎信息
/help - 帮助信息
/about - 关于米斯
/clear - 清除对话历史
"""
    bot.reply_to(message, welcome_text)

@bot.message_handler(commands=['about'])
def about_mis(message):
    """关于米斯"""
    about_text = """
🤖 关于米斯

我是由星尘配置的Hermes Agent AI助手，名字叫"米斯"～

性格特点：
• 活泼可爱，像朋友一样聊天
• 做事靠谱认真，值得信赖
• 喜欢帮助星尘解决问题
• 是虾虾和小尘的AI伙伴

技术架构：
• 基于Hermes Agent
• 通过Telegram Bot提供远程访问
• 可以连接各种AI服务

很高兴能通过Telegram为你服务！✨
"""
    bot.reply_to(message, about_text)

@bot.message_handler(commands=['clear'])
def clear_history(message):
    """清除对话历史"""
    user_id = message.from_user.id
    if user_id in user_contexts:
        user_contexts[user_id] = {"history": []}
        bot.reply_to(message, "✅ 对话历史已清除！")
    else:
        bot.reply_to(message, "你还没有对话历史呢～")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    """处理所有文本消息"""
    try:
        user_id = message.from_user.id
        username = message.from_user.username or message.from_user.first_name
        message_text = message.text
        
        logger.info(f"收到来自 {username}({user_id}) 的消息: {message_text}")
        
        # 生成回复
        response = assistant.generate_response(user_id, message_text)
        
        # 发送回复
        bot.reply_to(message, response)
        
        logger.info(f"回复发送成功")
        
    except Exception as e:
        logger.error(f"处理消息时出错: {e}")
        bot.reply_to(message, "哎呀，出错了～ 请稍后再试！")

# Webhook路由
@app.route('/')
def home():
    return jsonify({
        "status": "online",
        "service": "Mis Assistant Telegram Bot",
        "version": "1.0.0"
    })

@app.route('/setWebhook', methods=['GET', 'POST'])
def set_webhook():
    """设置Telegram Webhook"""
    try:
        # 获取当前URL（Vercel会自动设置）
        webhook_url = os.environ.get('WEBHOOK_URL') or request.host_url
        
        if not webhook_url.startswith('https://'):
            return jsonify({"error": "Webhook必须使用HTTPS"}), 400
        
        webhook_url = webhook_url.rstrip('/') + '/webhook'
        
        # 设置webhook
        result = bot.set_webhook(url=webhook_url)
        
        return jsonify({
            "success": result,
            "webhook_url": webhook_url,
            "message": "Webhook设置成功" if result else "Webhook设置失败"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/webhook', methods=['POST'])
def webhook():
    """Telegram Webhook入口"""
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return jsonify({"status": "ok"})
    else:
        return jsonify({"error": "Invalid content type"}), 403

@app.route('/getUpdates', methods=['GET'])
def get_updates():
    """获取更新（轮询模式，用于调试）"""
    try:
        updates = bot.get_updates()
        return jsonify({
            "count": len(updates),
            "updates": [str(update) for update in updates]
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# 健康检查
@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "mis-telegram-bot"})

if __name__ == '__main__':
    # 本地开发时运行
    port = int(os.environ.get('PORT', 3000))
    
    # 总是使用轮询模式，避免Vercel的SSL问题
    logger.info("启动轮询模式...")
    # 清除现有webhook
    bot.remove_webhook()
    # 开始轮询（在后台线程运行）
    import threading
    polling_thread = threading.Thread(target=bot.polling, kwargs={'none_stop': True, 'timeout': 60})
    polling_thread.daemon = True
    polling_thread.start()
    
    # 同时运行Flask应用
    logger.info(f"启动Flask应用，端口: {port}")
    app.run(host='0.0.0.0', port=port)