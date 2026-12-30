# 每日检索运行日志 — 2026-12-30

- 检索窗口：过去 24–48 小时（2026-12-28 ~ 2026-12-30）。
- 检索方式：固定来源博客「科技共享」首页及新文章全文 + 网络搜索（新上线免费 VPN、免费档关停/取消、中文榜单、家宽 IP、Product Hunt）；候选官网/来源核查。
- 数据库现状：84 条 entries（83 active、1 uncertain、家宽标注 10 家含 partial）、removed 1 条、discontinued 6 条；本次新增 2 条，YAML 已改动并同步。

## 新增收录

- **Sifaro VPN**（Allion LLC，美国）：Product Hunt 2026-12-24 发布、12-29 更新，Google Play 版 12-28 更新。免费档为广告支持计时会话（Android 1 小时/次、看短视频 +1 小时；iOS 每次连接最多 20 分钟、看视频 +1 小时、到时可重连），无账号、无信用卡，Premium 去广告与时长限制；含伊朗服务器；可选「Share my internet」邀请码（8 位、72 小时有效）经分享者家庭连接出口，故家宽标注 partial（自有服务器为机房）。隐私政策（2026-12-18）：不记浏览/DNS/目的地，连接元数据保留至多 30 天，免费档含 AdMob/TopOn 广告，无独立审计。来源：https://allionapp.com/sifaro-privacy 、https://allionapp.com/sifaro-terms 、https://play.google.com/store/apps/details?id=com.sifarovpn.app 、https://www.producthunt.com/products/sifaro-vpn
- **PinkProxies VPN**：家宽 IP 搜索中发现，官网页首发 2026-10-24、此前漏收。免费档每天 2 小时（Android 应用与 Chrome 扩展共享，印度时间午夜重置），免费位置为共享住宅 IP、可选国家，需免费账号、无需信用卡；仅 TCP（不支持 UDP 通话/游戏）。免费档保留有限记录（网站名、时间、用量）30 天，无独立审计。家宽标注 true。来源：https://pinkproxies.com/vpn

## 博客「科技共享」（kjgx668.blogspot.com）48 小时内新文章

- **《全网首发！2026年12月30日免费分享全网最新92免费撸永久可用科学翻墙clash,ssr,v2ray,trojan节点…》**（原帖 2026-12-28 发布，2026-12-29T17:10-08:00 更新，即北京时间 12-30 09:10）：30 个 pCloud 节点文件链接（解压密码在视频中）+ 付费机场 ZTurbo 广告（家宽节点、优惠码 vip777 九折）。免费节点文件分享、非免费 VPN 服务，不入库；节点来源/安全性未核实。来源：https://kjgx668.blogspot.com/2026/11/20261201156clashssrv2raytrojan50000kyou.html
- 首页其余为 Throne 安卓版（12-28，昨日已报）、NodeCube 更新（12-26）及更早，48 小时内无其他新文。

## 候选但未收录 / 无变更

- **3B VPN**（3B Powers）：Product Hunt 2026-12-29 上线，宣称 Android/Windows 免费 VPN；官网下载页被防火墙拦截无法核实，且其 Medium 帖（12-28）称 OpenVPN 为 3 天免费试用，免费档性质不明，暂不入库待官网可核。来源：https://www.producthunt.com/products/3b-vpn/launches/3b-vpn
- **CyberINVPN**：2026-12-29 发布新服务，仅安卓 7 天免注册试用，无常设免费档，不入库。来源：https://www.cyberinvpn.com/
- **Proton / Windscribe / ZoogVPN / AdGuard / Firefox 内置 VPN**：12-29 榜单与库内一致，无实质变更。

## 墓碑 / 停服复核

- 本窗口未发现免费档关停/取消的确证消息（Atlas、F-Secure FREEDOME、VPN Russia 均为此前已记的历史/临时消息复述）。

## 同步

- YAML 已改动：export-page-sync 生成快照（84 条），artifact 网页（mian-fei-vpn-shu-ju-ku）同步编辑已触发；git sync.sh 校验通过（84 entries / 83 active / 家宽标注 10），提交 2d89388 已推送 origin main 并核对远程 HEAD 一致，data.json/feed.xml 随推送更新。
