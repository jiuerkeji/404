# 如何获取 Alice EVO Cloud API Token

## 🔐 获取 API Token 的步骤

### 方法 1：通过 Alice EVO Cloud 网站

1. **登录账户**
   - 访问：https://aliceinit.io 或 https://app.alice.ws
   - 使用您的账户登录

2. **找到 API 设置**
   - 进入 "账户设置" 或 "API 管理"
   - 查找 "API Credentials" 或"API 密钥"选项

3. **生成 API Token**
   - 点击 "创建新的 API Client" 或类似按钮
   - 系统会生成一对：
     - Client ID（类似：`cli_xxxxxxxxxxxx`）
     - Client Secret（长字符串）
   - **重要**：立即保存这些信息，Secret 通常只显示一次！

4. **组合 Token**
   - 格式：`{client_id}:{client_secret}`
   - 例如：`cli_eq0194069352585a:7804c622b1554872b7ce7f7f3558eccc`

### 方法 2：通过客服或文档

如果在网站上找不到 API 设置：
- 查看 Alice EVO Cloud 的官方文档
- 联系客服支持获取帮助
- 检查是否需要升级账户才能使用 API

## ⚠️ 常见问题

### Q: 我的 Token 格式正确但仍然 401 错误？

可能原因：
1. Token 已过期或被撤销
2. 账户没有 API 访问权限
3. 需要在账户中激活 API 功能
4. Token 权限不足

### Q: 在哪里可以找到 API 设置？

常见位置：
- 账户设置 → API 管理
- 开发者选项 → API Keys
- 安全设置 → API Credentials

### Q: 如何验证 Token 是否有效？

使用我们提供的测试脚本：

```bash
python3 test_token.py --token "您的token"
```

## 📧 需要帮助？

如果仍然无法获取有效的 Token：

1. **查看官方文档**
   - https://api.aliceinit.io/

2. **联系 Alice EVO Cloud 支持**
   - 说明您需要使用 API 功能
   - 询问如何获取 API Credentials

3. **检查账户状态**
   - 确认账户已激活
   - 检查是否有余额
   - 确认账户类型支持 API 访问
