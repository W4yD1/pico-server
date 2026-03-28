#!/usr/bin/env python3
# 文件名建议：/usr/local/bin/pico-restart.py
# 记得 chmod +x /usr/local/bin/pico-restart.py

import http.server
import socketserver
import subprocess
import os

PORT = 8000
ALLOWED_IPS = {"127.0.0.1", "::1"}  # 建议只允许本地访问

class RestartHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        client_ip = self.client_address[0]

        if self.path == '/restart':

            self.send_response(200)
            self.send_header("Content-type", "text/plain; charset=utf-8")
            self.end_headers()

            try:
                # 两种写法任选其一（推荐第一种）
                result = subprocess.run(
                    ["systemctl", "restart", "pico-server"],
                    capture_output=True,
                    text=True,
                    timeout=15
                )
                # 或者用旧的 service 命令（如果你的系统还在用 sysvinit）
                # result = subprocess.run(["service", "pico-server", "restart"], capture_output=True, text=True)

                if result.returncode == 0:
                    msg = "pico-server restart command executed OK\n"
                    if result.stdout:
                        msg += result.stdout
                else:
                    msg = f"restart failed (code {result.returncode})\n{result.stderr}"

            except Exception as e:
                msg = f"Error: {str(e)}\n"

            self.wfile.write(msg.encode('utf-8'))
            print(f"[{client_ip}] {msg.strip()}")

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found. Only /restart is available.\n")


# ================== 主程序 ==================
if __name__ == "__main__":
    # 建议绑定 127.0.0.1 更安全
    with socketserver.TCPServer(("0.0.0.0", PORT), RestartHandler) as httpd:
        print(f"restart server running at http://127.0.0.1:{PORT}/restart")
        httpd.serve_forever()
