#!/bin/bash
# pack-tool 一键部署脚本（Linux, 在服务器上执行）
# 用法: sudo bash deploy.sh [端口，默认8000]
set -e
PORT="${1:-8000}"
DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$DIR"

echo "==> [1/4] 检查 python3"
PY=python3
command -v $PY >/dev/null || { echo "未找到 python3"; exit 1; }
$PY -c 'import sys; assert sys.version_info >= (3,6), "需要 python3.6+"'

echo "==> [2/4] 下载依赖 (JDK17 + Android build-tools, 约 300MB, 首次需要几分钟)"
$PY download_deps.py

echo "==> [3/4] 校验工具链"
$PY - <<'EOF'
import pack_tool
t = pack_tool.locate_tools()
print("java:", t["java"])
print("aapt2:", t["aapt2"])
print("依赖就绪")
EOF

echo "==> [4/4] 注册 systemd 服务并启动"
if command -v systemctl >/dev/null; then
    cat > /etc/systemd/system/packtool.service <<EOF
[Unit]
Description=Pack Tool (APK builder web)
After=network.target

[Service]
WorkingDirectory=$DIR
ExecStart=$PY $DIR/pack_tool.py --host 0.0.0.0 --port $PORT
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF
    systemctl daemon-reload
    systemctl enable --now packtool
    systemctl restart packtool
    sleep 1
    systemctl --no-pager status packtool | head -5 || true
    echo "服务已启动: systemctl status/restart/stop packtool"
else
    nohup $PY pack_tool.py --host 0.0.0.0 --port "$PORT" > "$DIR/server.log" 2>&1 &
    echo "已后台启动 (日志: $DIR/server.log)"
fi

IP=$(hostname -I 2>/dev/null | awk '{print $1}')
echo ""
echo "==> 部署完成，本机访问: http://127.0.0.1:$PORT"
[ -n "$IP" ] && echo "==> 内网访问: http://$IP:$PORT"
echo "==> 公网访问: http://<服务器公网IP>:$PORT  (需在腾讯云安全组放行 TCP $PORT)"
