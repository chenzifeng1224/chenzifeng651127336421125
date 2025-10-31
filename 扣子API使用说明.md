# 扣子（Coze）AI聊天程序使用说明

## 📋 程序简介

这是一个完全符合扣子官方API v3规范的AI聊天Web应用，支持流式输出、对话上下文保持、完善的错误处理和调试功能。

---

## 🚀 快速开始

### 1. 获取API凭证

#### 步骤1：访问扣子平台
- 国内版：https://www.coze.cn/
- 国际版：https://www.coze.com/

#### 步骤2：创建Bot
1. 登录后点击"创建Bot"
2. 配置你的AI助手（设置人格、技能等）
3. 发布Bot

#### 步骤3：获取Bot ID
1. 进入Bot详情页
2. 在URL中找到Bot ID，格式类似：`7345411618451xxxx`
3. 或在Bot设置页面查看Bot ID

#### 步骤4：获取Personal Access Token
1. 点击右上角头像 → "个人设置"
2. 找到"API密钥"或"Access Token"
3. 创建新的Personal Access Token
4. 复制Token（格式：`pat_xxxxxxxxxx`）
5. **重要：妥善保管Token，不要泄露！**

---

## ⚙️ 配置程序

### 方法1：直接打开HTML文件
1. 双击打开 `产品经理问答模型.html`
2. 点击右上角"⚙️ 配置"按钮
3. 填写配置信息：
   - **API地址**：默认 `https://api.coze.cn/v3/chat`（国内版）
   - **API Token**：粘贴你的 `pat_xxxxx` Token
   - **Bot ID**：粘贴你的Bot ID
   - **User ID**：可留空自动生成
   - **流式输出**：建议开启（实时显示回复）
   - **调试模式**：首次使用建议开启
4. 点击"保存配置"

### 方法2：通过HTTP服务器访问（推荐）

如果遇到CORS跨域问题，建议通过HTTP服务器访问：

**使用Python启动服务器：**
```bash
# Python 3
cd d:\File\Python
python -m http.server 8000

# 然后访问：http://localhost:8000/产品经理问答模型.html
```

**使用Node.js启动服务器：**
```bash
npx http-server -p 8000
```

---

## 💬 开始对话

1. 配置完成后，在输入框输入问题
2. 按回车或点击"发送"按钮
3. 等待AI回复（流式输出会逐字显示）
4. 继续对话会保持上下文

---

## 🔍 调试功能

### 开启调试模式
1. 点击"⚙️ 配置"
2. 将"调试模式"设为"开启"
3. 保存配置

### 查看调试信息
1. 按 `F12` 打开浏览器控制台
2. 查看以下信息：
   - 📤 发送的请求数据
   - 📥 收到的响应状态
   - 📦 SSE事件流详情
   - 💾 保存的conversation_id和chat_id
   - ❌ 错误详情

---

## ❌ 常见问题

### 1. 提示"API请求失败 (401)"
**原因**：Token无效或已过期
**解决方法**：
- 检查Token格式是否以 `pat_` 开头
- 在扣子平台重新生成Token
- 确认Token有效期

### 2. 提示"API请求失败 (404)"
**原因**：Bot ID不存在或无权访问
**解决方法**：
- 确认Bot ID正确
- 确保Bot已发布
- 检查Token是否有访问该Bot的权限

### 3. 提示"Failed to fetch"或网络错误
**原因**：CORS跨域限制
**解决方法**：
- 通过HTTP服务器访问（见上方配置方法2）
- 不要直接双击打开HTML文件（file://协议）

### 4. 显示"AI暂无回复"
**原因**：Bot配置问题或API响应格式变化
**解决方法**：
- 检查Bot是否正常工作（在扣子平台测试）
- 开启调试模式查看响应数据
- 确认Bot已添加知识库或技能

### 5. 对话没有上下文
**原因**：conversation_id未保存
**解决方法**：
- 开启调试模式查看是否保存了conversation_id
- 不要刷新页面（会丢失conversation_id）
- 确认 `auto_save_history: true` 配置

---

## 🛠️ 技术规范

### API规范（符合Coze API v3）

**请求格式：**
```json
{
  "bot_id": "你的Bot ID",
  "user_id": "user_123456",
  "stream": true,
  "auto_save_history": true,
  "additional_messages": [
    {
      "role": "user",
      "content": "用户消息",
      "content_type": "text"
    }
  ],
  "conversation_id": "可选，用于保持上下文"
}
```

**请求头：**
```
Content-Type: application/json
Authorization: Bearer pat_xxxxx
```

**SSE事件类型：**
- `conversation.message.delta` - 流式内容增量
- `conversation.message.completed` - 消息完成
- `conversation.chat.completed` - 对话完成
- `error` - 错误事件

---

## 📚 参考资源

- 扣子官方文档：https://www.coze.cn/open/docs
- API认证文档：https://www.coze.cn/open/docs/developer_guides/authentication
- Chat API文档：https://www.coze.cn/open/docs/developer_guides/chat_v3
- API Playground：https://www.coze.cn/open/playground/chat_v3

---

## 🎯 功能特性

✅ 完全符合扣子API v3官方规范  
✅ 支持流式输出（实时显示）  
✅ 自动保持对话上下文  
✅ 完善的错误处理和提示  
✅ 详细的调试日志  
✅ Token格式验证  
✅ 本地配置持久化  
✅ 美观的UI界面  
✅ 响应式设计  

---

## 📝 更新日志

### v2.0 (2025-10-25)
- ✨ 完全符合扣子官方API v3规范
- ✨ 增强的SSE流式响应处理
- ✨ 智能错误诊断和排查建议
- ✨ Token格式验证
- ✨ 自动生成User ID
- ✨ 调试模式开关
- 🐛 修复多种响应格式解析问题
- 🐛 修复SSE buffer不完整问题

### v1.0 (初始版本)
- 基础聊天功能
- 配置管理
- 流式输出

---

## 💡 使用技巧

1. **首次使用**：建议开启调试模式，观察API交互过程
2. **Token安全**：不要将Token提交到公共代码仓库
3. **对话连续性**：不要刷新页面，否则会丢失对话上下文
4. **网络环境**：确保能访问 api.coze.cn
5. **Bot测试**：在集成前先在扣子平台测试Bot是否正常

---

## 🤝 技术支持

如遇到问题：
1. 查看本说明文档的"常见问题"部分
2. 开启调试模式，查看控制台日志
3. 访问扣子官方文档：https://www.coze.cn/open/docs
4. 检查扣子官方社区或论坛

---

## 📄 许可证

本程序仅供学习和个人使用。使用扣子API需遵守扣子官方服务条款。
