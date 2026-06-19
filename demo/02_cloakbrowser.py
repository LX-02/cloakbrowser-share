"""对照组 B：CloakBrowser —— 同一个检测页"满屏绿"（像真人）。

首次运行会自动下载约 200MB 的 Chromium 二进制（会缓存）。
运行前一次性装系统依赖：playwright install-deps chromium

运行：python 02_cloakbrowser.py
产出：cloak.png（WebDriver 行应变绿）

注：CloakBrowser 是 Playwright 的 drop-in 替换，page 对象用法与 Playwright 一致。
确切 API 以官方 README 为准：https://github.com/CloakHQ/cloakbrowser
"""
from cloakbrowser import launch

URL = "https://bot.sannysoft.com"

# stealth 默认开启，无需额外 flag；humanize=True 启用拟人鼠标/键盘/滚动
browser = launch(headless=False, humanize=True)
page = browser.new_page()
page.goto(URL, wait_until="networkidle")
page.wait_for_timeout(2000)
page.screenshot(path="cloak.png", full_page=True)
print("已保存 cloak.png —— WebDriver 行应变绿，整体几乎全绿")
browser.close()
