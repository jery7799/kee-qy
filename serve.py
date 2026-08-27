# -*- coding: utf-8 -*-
"""启英 KEE 官网本地预览服务器（多线程版 + 禁用缓存，解决 http.server 单线程僵死与样式缓存问题）
用法: python serve.py [端口]  默认 8768
"""
import sys
import http.server
from functools import partial

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8768
DIRECTORY = r"C:/WORKBUDDY/电商/kee_qy_new"


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    """本地预览时禁用浏览器缓存，避免修改 CSS/JS/HTML 后因缓存看不到最新效果。"""

    def __init__(self, *args, directory=DIRECTORY, **kwargs):
        super().__init__(*args, directory=directory, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()


handler = partial(NoCacheHandler, directory=DIRECTORY)

if __name__ == "__main__":
    # ThreadingHTTPServer: 每个请求独立线程，不会因残留连接阻塞
    server = http.server.ThreadingHTTPServer(("0.0.0.0", PORT), handler)
    print(f"多线程服务器已启动: http://127.0.0.1:{PORT}  (目录: {DIRECTORY})")
    print("提示：已禁用缓存，每次刷新都会重新加载 CSS/JS/HTML")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        print("服务器已停止")
