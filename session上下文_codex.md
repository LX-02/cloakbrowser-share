# 新会话上下文摘要

这个目录用于后续在新目录下继续准备 CloakBrowser 技术分享。

## 用户背景

用户是后端程序员，不是专业爬虫工程师，也不懂浏览器内核。之前为了公司业务写过 Playwright 图片采集脚本，但这次分享不想重点讲历史案例。

听众是公司产研部门，算法同事居多，预计没有专业爬虫工程师。

分享语言要求：浅显、通俗、简单讲，不堆专业名词，不做过深浏览器内核解释。

用户计划另开 session 学习相关名词；当前准备只聚焦技术分享内容。

## 已讨论过的工具

### CloakBrowser

官网：https://cloakbrowser.dev/#features

理解：基于 Chromium 改造的自动化浏览器，强调源码级 patch，可配合 Playwright/Puppeteer 使用。重点解决浏览器指纹和自动化特征问题。

适合分享的定位：自动化浏览器为什么会被识别，以及 CloakBrowser 如何尝试让自动化环境更接近真实 Chromium。

注意：不要讲成“Cloudflare 绕过教程”或“万能反爬工具”。

### Lightpanda

官网：https://lightpanda.io/
GitHub：https://github.com/lightpanda-io/browser

理解：用 Zig 从零写的轻量 headless browser，面向爬虫、AI Agent、自动化，主打低资源和速度，不是 Chromium fork。

曾经考虑过作为分享主题，但用户觉得自己不懂浏览器，Lightpanda 不如 CloakBrowser 通俗。最终决定主讲 CloakBrowser。

## 已确定的分享方向

讲 CloakBrowser。

不需要之前建议里的“第六部分工程判断”。用户希望结构是：

1. 开头讲目前痛点。
2. 讲会有哪些问题，以及为什么会有这些问题。
3. 讲现有方案，以及这些方案为什么不够。
4. 开始介绍 CloakBrowser。
5. 最后演示一些 demo，用指纹检测网站测试效果。
6. 最后总结收尾。

整体要浅显、通俗易懂。

## 推荐标题

自动化浏览器为什么会被识别：CloakBrowser 技术调研

备选标题：

- 从 Playwright 到 CloakBrowser：自动化浏览器识别问题浅析
- 网站如何识别自动化浏览器：CloakBrowser 技术调研
- CloakBrowser 技术调研：自动化浏览器的指纹问题

## 核心观点

网站不是只看请求，也会看浏览器本身；CloakBrowser 解决的是浏览器本身不像真实浏览器的问题。

CloakBrowser 不是万能爬虫工具，它主要解决浏览器层的“像不像真实浏览器”问题，不解决所有风控、限流、登录、账号、代理、授权问题。

## Demo 思路

Demo 使用公开指纹检测网站，不演示真实网站绕过。

推荐网站：

- https://bot.sannysoft.com/
- https://browserleaks.com/canvas
- https://abrahamjuliot.github.io/creepjs/
- https://pixelscan.net/

推荐对比：

1. 正常 Chrome。
2. 普通 Playwright headless。
3. 普通 Playwright headed。
4. CloakBrowser。

观察项：

- webdriver 是否暴露。
- 是否被识别为 headless/automation。
- Canvas 指纹。
- WebGL/GPU 信息。
- 字体、语言、时区、屏幕、插件等信息。
- 综合检测结果。

## 需要保持的表达边界

- 不要把分享说成“如何解决 Cloudflare”。
- 可以说“Cloudflare 常被提到，但它不是单一验证码，而是一套风控体系”。
- 可以说“CloakBrowser 可能改善浏览器指纹层面的检测结果”。
- 不要承诺能绕过任何具体平台。
- 不要演示真实业务站点规避限制。
- 不要忽略合规边界。

## 后续可以继续做的内容

- 根据 outline.md 扩成 PPT 页级大纲。
- 写逐页演讲稿。
- 准备 demo 脚本。
- 跑一次 Playwright 与 CloakBrowser 的检测页截图对比。
- 单独开新 session 学习名词：浏览器指纹、Canvas、WebGL、webdriver、headless、Cloudflare、429、CDP 等。

