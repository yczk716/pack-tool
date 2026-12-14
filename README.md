# Pack Tool — Batch Android WebView APK Builder & App Name Checker

[English](#overview) | [中文说明](#中文说明)

## Overview

**Pack Tool** is a Python web utility for batch building lightweight Android WebView shell APKs and verifying app name availability workflows against mobile app store portals, accompanied by a browser helper extension (`oppo-ext/`).

### Key Features
- **Automated Shell APK Packaging**: Downloads and configures JDK + Android Build Tools (`download_deps.py`) to assemble and sign test APKs automatically.
- **Batch Name & Upload Verification**: Web UI (`pack_tool.py`, `oppo_server.py`) with pluggable store API adapters (`oppo_api.py`, `vivo_api.py`).
- **Companion Browser Extension**: Synchronizes authenticated sessions locally (`oppo-ext/`, configured to `http://127.0.0.1:8000` by default).

### Quick Start

```bash
python3 -m venv venv
source venv/bin/activate
pip install requests
python3 download_deps.py
python3 pack_tool.py --host 127.0.0.1 --port 8000
```

> **Security Note**: Always bind to `127.0.0.1` and expose via an HTTPS reverse proxy (e.g., Caddy/Nginx) with authentication if deploying on a remote server. Never commit `oppo_state.json`, `keystore/`, or exported `*.csv` reports.

### 中文说明

**APK 打包与重名验证工具**用于在本地或受保护的内网环境批量生成轻量安卓 WebView 壳应用，并辅助完成应用商店重名校验流程。默认监听 `127.0.0.1:8000`，配套浏览器扩展 `oppo-ext/` 亦默认指向本地地址，部署到自定义域名时请在扩展配置中自行修改。

## License

MIT License — see [LICENSE](./LICENSE).
