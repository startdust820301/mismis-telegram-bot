# 米斯助手Telegram Bot - 快速部署脚本

这个脚本帮助你快速部署米斯助手Telegram Bot到Vercel。

## 使用方法

### 方法1：一键部署（推荐）
直接访问：https://vercel.com/new/clone?repository-url=https://github.com/stardust-sample/mis-telegram-bot

### 方法2：本地测试
```bash
# 克隆仓库
git clone https://github.com/stardust-sample/mis-telegram-bot.git
cd mis-telegram-bot

# 安装依赖
pip install -r requirements.txt

# 设置环境变量
export TELEGRAM_BOT_TOKEN="你的bot_token"

# 运行本地服务器
python app.py
```

## 环境变量说明

| 变量名 | 说明 | 必需 | 示例 |
|--------|------|------|------|
| `TELEGRAM_BOT_TOKEN` | Telegram Bot API Token | ✅ | `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz` |
| `PORT` | 服务器端口 | ❌ | `3000` |
| `ENV` | 环境变量 | ❌ | `production` |

## 部署到其他平台

### Railway
```bash
railway up
```

### Heroku
```bash
heroku create mis-assistant-bot
heroku config:set TELEGRAM_BOT_TOKEN=你的token
git push heroku main
```

### PythonAnywhere
1. 上传所有文件
2. 设置虚拟环境
3. 配置Web App

## 测试Webhook
部署后访问：
- `https://你的应用.vercel.app/setWebhook` - 设置webhook
- `https://你的应用.vercel.app/health` - 健康检查
- `https://你的应用.vercel.app/` - 主页

## 更新日志
- v1.0.0: 初始版本，基础对话功能
- 计划功能：图片处理、文件上传、AI模型集成