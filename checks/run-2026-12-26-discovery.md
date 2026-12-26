# 每日检索运行日志 — 2026-12-26

- 检索窗口：过去 24–48 小时（2026-12-24 ~ 2026-12-26）。
- 检索方式：固定来源博客「科技共享」首页及新文章全文 + 网络搜索（新上线免费 VPN、免费档关停/取消、中文榜单、家宽 IP、Product Hunt、墓碑复核）；候选官网核查。
- 数据库现状：82 条 entries（81 active、1 uncertain、家宽 8 家）、removed 1 条、discontinued 6 条；本次新增 DeepVPN。

## 博客「科技共享」（kjgx668.blogspot.com）48 小时内新文章

- **《无需翻墙 即可下载 开源永久免费VPN 无限流量 全平台通用 Throne保姆级使用教程…》**（首页标注 2026-12-24，昨晨运行后发布）：开源客户端 Throne（Nekoray 前身，GPL-3.0，sing-box + Xray 双内核，Windows/macOS/Linux/Android，无 iOS）的教程，核心玩法是内置一键生成免费 Cloudflare WARP 配置（WireGuard/MASQUE）并自动找可用端点，也可把 WARP 作自有节点的链式额外出口。核实结论：客户端工具、出口为已在库的 Cloudflare WARP（机房 IP，非家宽），非运营方免费档 VPN 服务，不入库；属相关免费代理工具，按汇报规则简报。来源：https://kjgx668.blogspot.com/2026/12/vpn-throne-3.html 、https://github.com/throneproj/Throne
- **《全网首发！2026年12月26日免费分享…143…clash,ssr,v2ray,trojan节点》**（原帖 2026-12-24T16:55-08:00 发布、2026-12-25T17:28-08:00 更新为 12-26 版）：26 个 pCloud 节点文件链接（解压密码在视频中）+ 付费机场 ZTurbo 广告（家宽节点、优惠码 vip777 九折）。免费节点文件分享、非免费 VPN 服务，不入库；节点来源/安全性未核实。来源：https://kjgx668.blogspot.com/2026/11/20261201156clashssrv2raytrojan50000kyou.html
- 首页其余文章均为 12-22 及更早，48 小时内无其他新文。

## 新增收录

- **DeepVPN**（deepvpn.app）：2026-12-25 推广帖与直装 APK v2.3.9 发布（2026-12-25）浮现，官网核实合格入库。免费档：免注册试用 500 MB（每设备一次）；登录（邮箱验证码/Google 账号）首得 3 GB，之后每日可领 1 GB + 2×250 MB，账户上限 10 GB；免费档可用全部服务器（官网只称「多国多地区」，未公布国家数）、免绑卡；VLESS+REALITY / VLESS+WebSocket+TLS，sing-box 内核；Android 8.0+（Google Play + 直装 APK），iOS/iPad/macOS 公测（TestFlight）；隐私政策 2026-12-25 更新：不记访问站点/DNS/流量内容，连接记录（时间、用量、服务器、由 IP 推导的国家/地区与运营商、不存 IP 本身）保留 30 天，运营方 DEEPROOT AI PTE. LTD.（新加坡），无独立审计；未宣称家宽 IP（多家云厂商基础设施，推定机房，residential_ip: unknown）。来源：https://deepvpn.app/ 、https://www.deepvpn.app/terms（2026-12-16 更新）、https://www.deepvpn.app/privacy（2026-12-25 更新）、https://deepvpn.app/download

## 候选但未收录 / 待处理

- **Bridge 0.7.0**（2026-12-25 发布）：开源 Android 客户端，新增 Lantern/Proton VPN/1VPN 三种免费通道（另有 WARP 12 国、Firefox VPN）；聚合客户端、非运营方服务，不入库。其中 **1VPN**（1Security Inc.，加拿大）为既有免费扩展（免注册、不限量、免费 3 地点 Amsterdam/Singapore/Los Angeles，12-08 新增免费服务器、12-21 加服务器切换），非本窗口新服务，本次不补录，记此备查。来源：https://github.com/m4hdisa/Bridge-Android/releases/tag/v0.7.0
- **JumpJumpVPN**：老应用（100M+ 下载）12-25 更新，含广告免费、无新增免费档消息，不收录。
- **Proton / Windscribe / WARP / ZoogVPN / AdGuard / hide.me**：12-25 榜单与库内一致（Proton 不限量 1 设备、Windscribe 10GB/10 国、ZoogVPN 10GB、AdGuard 3GB），无实质变更。
- **家宽 IP**：本窗口无新增免费家宽 VPN（Throne 的 WARP 出口为机房 IP）。

## 墓碑 / 停服复核

- **Anomi VPN**（removed，2026-11-09）：Chrome Web Store 扩展仍为 v1.4（2025-07-19 更新），无晚于 removed_date 的恢复证据。按规则跳过，不重新加入。
- 本窗口未发现免费档关停/取消的确证消息（Atlas/ZenMate/Private Tunnel/Supernet 为历史停服复述；VPN Russia 免费服务器临时关闭为 12-22 消息，此前已记）。

## 同步

- YAML 已改动（新增 DeepVPN）：已运行 export-page-sync.js 生成快照（82 条），artifact.edit 已触发（slug mian-fei-vpn-shu-ju-ku，触发前确认无进行中构建）；sync.sh 已校验、生成 data.json/feed.xml、提交并推送（0446879，ls-remote 核实 origin main 一致；顺带提交了昨日运行日志）。
