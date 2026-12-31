# 每日检索运行日志 — 2026-12-31

- 检索窗口：过去 24–48 小时（2026-12-29 ~ 2026-12-31）。
- 检索方式：固定来源博客「科技共享」首页及新文章全文 + 网络搜索（新上线免费 VPN、免费档关停/取消、中文榜单、家宽 IP、Product Hunt）；候选官网/来源核查。
- 数据库现状：86 条 entries（85 active、1 uncertain、家宽标注 10 家含 partial）、removed 1 条、discontinued 7 条；本次新增 2 条、停服记录新增 1 条，YAML 已改动并同步。

## 新增收录

- **Vela VPN**（Swift Tech，黎巴嫩）：官网条款/隐私政策 2026-12-30 更新生效时浮现，此前漏收。免费档 5 GB/月（按注册日周年重置）、限速 25 Mbps、仅共享 Auto-Connect 服务器（付费才可选地点/分流），需账号（邮箱验证码/密码或 Google 登录）、无需信用卡；仅安卓（Google Play），WireGuard。隐私政策（2026-12-30）：不记浏览/DNS/流量内容、不存真实 IP，技术日志（账号 ID、设备标识片段、套餐、应用版本、请求服务器）30 天内删除，含 Firebase Analytics/Sentry，无独立审计。家宽标注 false（未宣称家宽，推定机房）。来源：https://velavpn.com/terms 、https://velavpn.com/privacy 、https://velavpn.com/blog/vela-built-in-speed-test-explained-2026
- **MeduzaVPN**（IPFB LLC，美国）：官网 1.2.99 版 2026-12-30 发布提及 FREE 档，此前漏收。官网 FAQ 确认 FREE 档可免付款激活、出口为机房 IP（非家宽）；免费限速 10 Mbps、1 个活跃连接（运营方提供给 iplocation 的资料，2026-10-29 更新），无 GB 额度明示，免费地点数未公布（全服务 30+ 地点、付费 60+），需账号（邮箱/Apple/Google 登录）、无需信用卡。隐私政策（2026-11-18 生效）：不记隧道内流量内容/访问网站，收集 IP、设备标识等，含 Yandex Metrica/Firebase Analytics，无独立审计。平台 Windows/macOS/Linux/Android/iOS/电视。家宽标注 false。来源：https://www.meduzavpn.com/ 、https://meduzacore.com/news/release-1-2-99 、https://www.iplocation.net/blog/meduzavpn-review-2026-dedicated-personal-vpn-servers-and-shared-plans 、https://tavronet.com/privacy-policy

## 停服记录新增

- **NetCloak VPN**：免费广告支持的安卓 WireGuard VPN（无付费档、无账号），官网关停公告确认最后可用日 2027-01-07、2027-01-08 起停止工作；从未入库，现记入 discontinued（date 2027-01-08）防误收。来源：https://netcloak.app/vpn/

## 博客「科技共享」（kjgx668.blogspot.com）48 小时内新文章

- **《全网首发！2026年12月31日免费分享全网最新104免费撸永久可用科学翻墙clash,ssr,v2ray,trojan节点…》**（2026-12-30T17:14-08:00 发布，即北京时间 12-31 09:14）：32 个 pCloud 节点文件链接（解压密码在视频中）+ 付费机场 ZTurbo 广告（家宽节点、优惠码 vip777 九折）。免费节点文件分享、非免费 VPN 服务，不入库；节点来源/安全性未核实。来源：https://kjgx668.blogspot.com/2026/11/20261201156clashssrv2raytrojan50000kyou.html
- 首页其余为 Throne 安卓版（12-28）、NodeCube 更新（12-26）及更早，48 小时内无其他新文。

## 候选但未收录 / 无变更

- **Veilora VPN**（veilora.net）：检索中偶然发现，官网称免费档 10 GB/月、5 个免费服务器（Frankfurt/London/Stockholm/Nuremberg/Sofia，VLESS+Reality）、需账号、无卡，隐私政策 2026-11-19；无 48 小时内新证据，记为候选待周检评估，本次未入库。来源：https://veilora.net/free-configs 、https://veilora.net/privacy
- **3B VPN**（3B Powers）：仍无官网免费档可核证据（Medium 12-28 帖为 3 天免费试用），维持不入库。
- **Firefox 内置 VPN**：12-29/30 报道的假期不限量（至 2027-01-31）库内已记录，无变更。
- **CyberINVPN**（12-29 上线、仅 7 天试用）、**SheepIP2P**（12-30 上线，P2P 私有组网、不能改出口 IP，非 VPN 服务）：不入库。
- **TorGuard** 12-30 促销为付费套餐附赠家宽 IP，无免费档，不入库。

## 墓碑 / 停服复核

- 除 NetCloak 外，本窗口未发现其他免费档关停/取消的确证消息（Atlas、F-Secure FREEDOME、VPN Russia、Bitdefender 均为此前已记/已评估的历史消息复述）。

## 同步

- YAML 已改动：export-page-sync 生成快照（86 条），artifact 网页（mian-fei-vpn-shu-ju-ku）同步编辑已触发；git sync.sh 校验通过（86 entries / 85 active / 家宽标注 10），提交 27654e4 已推送 origin main 并核对远程 HEAD 一致，data.json/feed.xml 随推送更新。
