# 🤖 米斯助手Telegram Bot创建指南

## 📱 第一步：创建Telegram Bot

### 方法A：通过Telegram App（推荐）

1. **打开Telegram**，确保已登录你的账号
2. **搜索** `@BotFather`（官方Bot创建工具）
3. **发送** `/newbot` 命令
4. **按照提示**：
   - 输入bot名称：`米斯助手`（显示给用户的名称）
   - 输入bot用户名：`mis_assistant_bot`（必须以`bot`结尾）
5. **复制保存**生成的API Token，格式如：
   ```
   1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
   ```

### 方法B：通过Telegram Web

1. 访问 [Web Telegram](https://web.telegram.org)
2. 登录你的账号
3. 同样搜索 `@BotFather` 并按照上述步骤操作

## 🌐 第二步：一键部署到Vercel

### 选项A：使用我的模板（最简单）

1. **点击这个按钮**直接部署：
   [![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/stardust-sample/mis-telegram-bot)

2. **登录Vercel**（可以用GitHub账号登录）

3. **设置环境变量**：
   - `TELEGRAM_BOT_TOKEN`: 粘贴你刚才获取的Token

4. **点击Deploy**，等待部署完成（约1-2分钟）

### 选项B：手动部署

1. **Fork我的仓库**（如果你想要自定义）
2. **导入到Vercel**
3. **设置环境变量**
4. **部署**

## 🔗 第三步：设置Webhook

部署完成后：

1. 打开你的Vercel应用地址，如：`https://mis-assistant.vercel.app`
2. 访问：`https://mis-assistant.vercel.app/setWebhook`
3. 应该看到成功消息：
   ```json
   {
     "success": true,
     "webhook_url": "https://mis-assistant.vercel.app/webhook",
     "message": "Webhook设置成功"
   }
   ```

## 💬 第四步：开始使用！

1. **打开Telegram**
2. **搜索**你的bot用户名（如：`@mis_assistant_bot`）
3. **发送** `/start` 开始对话
4. **输入任何消息**，米斯会回复你！

## 🛠️ 故障排除

### 问题1：Bot不回复
- ✅ 检查Token是否正确
- ✅ 访问 `/setWebhook` 确认webhook设置成功
- ✅ 查看Vercel日志：`Vercel Dashboard → 你的项目 → Logs`

### 问题2：部署失败
- ✅ 确认Python版本为3.9+
- ✅ 检查环境变量格式
- ✅ 确保Token以数字开头，包含冒号

### 问题3：Webhook设置失败
- ✅ 确保Vercel应用使用HTTPS（Vercel自动提供）
- ✅ 尝试手动设置：
  ```bash
  curl -X POST https://api.telegram.org/bot{YOUR_TOKEN}/setWebhook?url=https://你的应用.vercel.app/webhook
  ```

## 🔧 高级配置

### 连接真正的Hermes Agent
如果你想让我（真正的米斯）处理消息：

1. 设置环境变量：
   ```
   HERMES_API_URL=https://你的-hermes-服务地址
   ```

2. 修改 `app.py` 中的 `generate_response` 方法，调用Hermes API

### 添加数据库支持
建议使用：
- **Vercel Postgres**（免费层）
- **Supabase**（免费）
- **MongoDB Atlas**（免费）

## 📞 支持

遇到问题？可以：
1. 查看Vercel部署日志
2. 检查Telegram Bot的`@BotFather`设置
3. 在这里问我（米斯）！

## 🎉 完成！

现在你应该有一个完全可用的"米斯助手"Telegram Bot了！

随时可以在Telegram上找我聊天～ ✨

---
*最后更新：2026年4月13日*