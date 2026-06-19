"""对照组 A：裸 Playwright —— 在检测页上"满屏红"（被识别为机器人）。

运行：python 01_plain_playwright.py
产出：plain.png（注意 WebDriver 行应为红色）
"""
from playwright.sync_api import sync_playwright

URL = "https://bot.sannysoft.com"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)   # 开窗口好让大家现场看
    page = browser.new_page()
    page.goto(URL, wait_until="networkidle")
    page.wait_for_timeout(2000)                    # 等检测脚本跑完
    page.screenshot(path="plain.png", full_page=True)
    print("已保存 plain.png —— WebDriver 行应为红色，其余多处标红")
    browser.close()
