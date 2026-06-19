# CloakBrowser Demo 方案

## Demo 目标

用公开指纹检测网站，对比普通浏览器、普通 Playwright 和 CloakBrowser 在浏览器指纹上的差异。

Demo 不以绕过真实网站为目标，也不演示 Cloudflare 绕过。只观察检测页展示出来的浏览器环境差异。

## 测试对象

建议准备四组：

1. 正常 Chrome，手动打开。
2. Playwright headless。
3. Playwright headed。
4. CloakBrowser。

如果时间有限，可以只做三组：正常 Chrome、Playwright headless、CloakBrowser。

## 检测网站

### 1. SannySoft bot test

地址：https://bot.sannysoft.com/

关注点：

- WebDriver 是否 present。
- Chrome 对象是否缺失。
- plugins、languages 是否异常。
- WebGL Vendor / Renderer。
- Canvas 检测结果。

适合现场演示，因为结果比较直观，红绿对比明显。

### 2. BrowserLeaks Canvas

地址：https://browserleaks.com/canvas

关注点：

- Canvas fingerprint signature。
- Canvas 渲染结果是否稳定。
- 不同浏览器环境下 signature 是否变化。

适合解释 Canvas 指纹：同一段绘图代码，在不同系统、显卡、字体、浏览器实现下，结果可能略有不同。

### 3. CreepJS

地址：https://abrahamjuliot.github.io/creepjs/

关注点：

- Headless 检测。
- WebGL、Canvas、Fonts、Audio、Screen、Navigator。
- 整体 fingerprint 结果。

适合做综合检测，但页面信息较多，不建议逐项解释。

### 4. Pixelscan

地址：https://pixelscan.net/

关注点：

- fingerprint consistency。
- bot detection。
- IP、代理、DNS、WebRTC 等综合项。

适合用来说明：浏览器指纹只是检测的一部分，网络环境也会影响结果。

## 现场演示顺序

1. 先打开正常 Chrome 的检测结果，作为基线。
2. 打开普通 Playwright headless 的检测结果，观察明显异常项。
3. 打开普通 Playwright headed 的检测结果，说明“有窗口”不等于“没有自动化特征”。
4. 打开 CloakBrowser 的检测结果，观察哪些项变得更接近正常浏览器。
5. 总结仍然存在的异常或不确定项。

## 结果记录模板

| 测试项 | 正常 Chrome | Playwright headless | Playwright headed | CloakBrowser | 备注 |
|---|---|---|---|---|---|
| WebDriver | | | | | |
| Headless 标记 | | | | | |
| Canvas | | | | | |
| WebGL/GPU | | | | | |
| Fonts | | | | | |
| Timezone/Language | | | | | |
| Plugins | | | | | |
| 综合评分/判断 | | | | | |

## Demo 注意事项

- 不要用真实业务网站做演示。
- 不要把结果表述为“可以绕过某某网站”。
- 不要只看一个检测页，最好至少看两个。
- 如果 CloakBrowser 仍然有异常项，这是正常的，可以作为边界说明。
- 现场演示前提前截图，避免网络或环境问题影响分享。

## 可以讲的 Demo 结论

这个 Demo 不是为了证明某个工具万能，而是为了让大家看到：网站可以从很多浏览器 API 里观察自动化痕迹。CloakBrowser 的价值，是尝试从底层浏览器层面减少这些不一致。

