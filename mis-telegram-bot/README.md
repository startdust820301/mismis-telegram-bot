# 米斯助手 Telegram Bot

星尘专属的AI助手Telegram Bot，让你随时随地与米斯交流！

## 🚀 快速开始

### 第一步：创建Telegram Bot
1. 打开Telegram，搜索 **@BotFather**
2. 发送 `/newbot`
3. 按照提示：
   - Bot名称：`米斯助手` (显示名称)
   - Bot用户名：`mis_assistant_bot` (必须以bot结尾)
4. 复制得到的 **API Token**，格式如：`1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`

### 第二步：一键部署到Vercel（推荐）

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/yourusername/mis-telegram-bot)

**部署时设置环境变量：**
- `TELEGRAM_BOT_TOKEN`: 你刚才获取的API Token
- `HERMES_AGENT_URL`: `https://hermes-agent.yourdomain.com` (可选，如果需要连接Hermes Agent)

### 第三步：设置Webhook
部署完成后，访问：
```
https://你的应用.vercel.app/setWebhook
```
或运行：
```bash
curl https://你的应用.vercel.app/setWebhook
```

### 第四步：开始使用！
1. 在Telegram搜索你的bot用户名（如：@mis_assistant_bot）
2. 发送 `/start` 开始对话
3. 输入任何问题，米斯会回复你！

## 📁 项目结构

```
mis-telegram-bot/
├── app.py              # 主应用文件
├── requirements.txt    # Python依赖
├── vercel.json        # Vercel部署配置
├── README.md          # 说明文档
└── bot_guide.md       # 详细创建指南
```

## 🔧 本地开发

```bash
# 克隆项目
git clone https://github.com/yourusername/mis-telegram-bot.git
cd mis-telegram-bot

# 安装依赖
pip install -r requirements.txt

# 设置环境变量
export TELEGRAM_BOT_TOKEN="你的bot_token"

# 运行本地服务器
python app.py
```

## 🌐 环境变量

| 变量名 | 说明 | 必需 |
|--------|------|------|
| `TELEGRAM_BOT_TOKEN` | Telegram Bot API Token | ✅ |
| `PORT` | 服务器端口（默认：3000） | ❌ |
| `WEBHOOK_URL` | Webhook URL（Vercel自动设置） | ❌ |

## 🤖 Bot功能

- ✅ 文字对话
- ✅ 上下文记忆（可选）
- ✅ 多轮对话
- ✅ 文件处理（未来扩展）
- ✅ 图片识别（未来扩展）

## 🛠️ 技术栈

- **Python 3.8+**
- **Flask** - Web框架
- **pyTelegramBotAPI** - Telegram Bot库
- **Vercel** - 无服务器部署

## 📞 支持与帮助

遇到问题？请：
1. 检查Token是否正确
2. 确认Webhook设置成功
3. 查看Vercel日志
4. 提交Issue到GitHub

## 📄 许可证

MIT License - 自由使用和修改