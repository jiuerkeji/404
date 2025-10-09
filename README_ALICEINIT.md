# Alice EVO Cloud API 管理工具

一个用于管理 Alice EVO Cloud 服务器实例的 Python3 命令行工具。

## 功能特性

✨ **完整的服务器管理功能**
- 🚀 一键快速创建服务器
- 📋 列出所有服务器实例
- 🔍 查询服务器详细信息（IP、密码等）
- 🗑️ 销毁服务器实例
- 📦 查看可用产品/操作系统/区域列表
- 👤 查看账户信息

## 安装依赖

```bash
pip install -r requirements.txt
```

或直接安装：

```bash
pip install requests
```

## API 认证

使用前需要获取 Alice EVO Cloud 的 API Token，格式为：`client_id:secret`

示例：`cli_3513398930150a8:8b82a40a06e53e3a5d70ccc8fe6376abdea07eae532634f6e03ba47c138f2b51`

## 使用方法

### 1. 查看用户信息

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" user-info
```

### 2. 快速创建服务器（推荐）

使用默认配置快速创建服务器，自动等待创建完成并显示连接信息：

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" quick-create
```

自定义配置：

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" quick-create --product-id 38 --os-id 1 --hours 24
```

### 3. 列出所有服务器实例

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" list
```

### 4. 查询指定服务器信息

根据 UID 查询：

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" get --uid "5ff3dcab-72aa-4e97-868b-6e3ea53b65f7"
```

根据 ID 查询：

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" get --id 13422
```

### 5. 创建服务器（高级）

查看可用产品列表：

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" list-products
```

查看可用操作系统列表：

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" list-os
```

创建服务器：

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" create --product-id 38 --os-id 1 --hours 24 --wait
```

参数说明：
- `--product-id`: 产品计划ID（从 list-products 获取）
- `--os-id`: 操作系统ID（从 list-os 获取）
- `--hours`: 运行时长（小时）
- `--wait`: 等待实例创建完成
- `--ssh-key`: SSH密钥ID（可选）

### 6. 销毁服务器

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" destroy --uid "5ff3dcab-72aa-4e97-868b-6e3ea53b65f7"
```

强制销毁（不提示确认）：

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" destroy --uid "5ff3dcab-72aa-4e97-868b-6e3ea53b65f7" --force
```

### 7. 查看可用资源

查看所有可用产品计划：

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" list-products
```

查看所有可用操作系统：

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" list-os
```

查看所有可用区域：

```bash
python3 aliceinit_manager.py --token "cli_xxx:xxx" list-regions
```

## 环境变量配置

为了避免每次都输入 token，可以设置环境变量：

```bash
export ALICE_API_TOKEN="cli_xxx:xxx"
```

然后修改脚本，从环境变量读取 token（需要手动修改脚本）。

## API 端点

脚本使用以下 Alice EVO Cloud API 端点：

- `GET /cli/v1/User/Info` - 获取用户信息
- `GET /cli/v1/Evo/Instance` - 列出实例
- `POST /cli/v1/Evo/Deploy` - 创建实例
- `DELETE /cli/v1/Evo/Destroy` - 销毁实例
- `GET /cli/v1/Evo/Product` - 获取产品列表
- `GET /cli/v1/Evo/OS` - 获取操作系统列表
- `GET /cli/v1/Evo/Region` - 获取区域列表

## 常见问题

### Q: 如何获取 API Token？

A: 请访问 Alice EVO Cloud 控制台获取 API Token。

### Q: 创建服务器需要多长时间？

A: 通常需要 30-60 秒，使用 `--wait` 参数可以自动等待创建完成。

### Q: 服务器会自动销毁吗？

A: 是的，服务器会在指定时长（hours）后自动过期销毁。

### Q: 如何修改服务器运行时长？

A: 创建时使用 `--hours` 参数指定，例如 `--hours 24` 表示 24 小时。

## 输出示例

### 快速创建服务器输出示例

```
🚀 快速创建服务器...
配置: 产品ID=38, 操作系统ID=1, 时长=1小时
✅ 实例创建请求已提交, UID: 5ff3dcab-72aa-4e97-868b-6e3ea53b65f7

⏳ 等待实例创建完成...

============================================================
🎉 服务器创建成功！
============================================================

🔌 SSH连接信息:
   ssh root@31.22.111.89

🔑 登录密码:
   FFMQ9wjSVmF2bSabL2pm

📊 服务器信息:
   主机名: kuraya.evo.host.aliceinit.dev
   IPv4:   31.22.111.89
   IPv6:   2a14:67c0:601::46
   配置:   2核 / 4096MB / 60GB
   系统:   Debian 12 (Bookworm) Minimal
   区域:   Salt Lake City
   过期:   2025-10-03 20:41:35

💡 提示: 复制上面的SSH命令和密码即可连接到服务器
============================================================
```

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！
