# 每日检索运行日志 — 2026-12-29

- 检索窗口：过去 24–48 小时（2026-12-27 ~ 2026-12-29）。
- 检索方式：固定来源博客「科技共享」首页及新文章全文 + 网络搜索（新上线免费 VPN、免费档关停/取消、中文榜单、家宽 IP、Product Hunt）；候选官网/来源核查。
- 数据库现状：82 条 entries（81 active、1 uncertain、家宽 8 家）、removed 1 条、discontinued 6 条（沿用 2026-12-28 每周复核后状态）；本次无新增、无关停，YAML 未改动，未同步页面/仓库。
- 备注：本次运行首个 exec（目录列表）结果触发执行风险检查，按安全指示未再运行仓库内脚本/git 命令；因 YAML 无改动，本次无需同步，不影响结论。

## 博客「科技共享」（kjgx668.blogspot.com）48 小时内新文章

- **《安卓史诗级免费VPN实测：Throne手机版一键生成免费节点 双协议保底 超时节点这样解决》**（2026-12-28T18:15-08:00 发布，即北京时间 12-29 10:15）：介绍 Throne 安卓版用法——先关代理再搜节点，两种协议生成节点（其一为生成 WARP 身份标识/查找端点），超时节点删除、多搜备用、克隆换 IP，另可导入机场订阅或链式前置自购住宅 IP。核实结论：官方仓库 throneproj/Throne 自述为基于 sing-box 的跨平台 GUI 代理客户端（支持 MASQUE/Cloudflare WARP、WireGuard、VLESS 等协议，管理代理配置与订阅），属开源代理客户端工具而非运营方提供的免费档 VPN 服务；「免费节点」实质是 WARP 等端点，延续 12-24 电脑版口径不入库。属免费 VPN/代理工具相关新文，按汇报规则简报。来源：https://kjgx668.blogspot.com/2026/12/vpnthrone-throne-android-tutorial.html 、https://github.com/throneproj/Throne
- **《全网首发！2026年12月29日免费分享全网最新69免费撸永久可用科学翻墙clash,ssr,v2ray,trojan节点…》**（2026-12-28T17:25-08:00 发布，即北京时间 12-29 09:25）：29 个 pCloud 节点文件链接（解压密码在视频中）+ 付费机场 ZTurbo 广告（家宽节点、优惠码 vip777 九折）。免费节点文件分享、非免费 VPN 服务，不入库；节点来源/安全性未核实。来源：https://kjgx668.blogspot.com/2026/11/20261201156clashssrv2raytrojan50000kyou.html
- 首页其余文章：NodeCube 更新（12-26）、Throne 电脑版（12-24）及更早，48 小时内无其他新文。

## 候选但未收录 / 无变更

- **FreeWaveVPN**：官网 updates 页仍为「Where enabled」条件开放的免费档（1 台 AmneziaWG 设备、月流量额度未公布）与 24 小时 1 GB 试用，延续既有结论暂未入库待条款明确。来源：https://freewavevpn.com/en/updates
- **Proton / Windscribe / hide.me / PrivadoVPN / TunnelBear / ZoogVPN / AdGuard / Firefox 内置 VPN**：12-28~29 榜单与库内一致（Proton 不限量 1 设备 10 国、Windscribe 10GB、hide.me 不限量 8 地点、PrivadoVPN 10GB、TunnelBear 2GB、ZoogVPN 10GB、AdGuard 3GB、Firefox 桌面/Android 不限量至 2027-01-31、iOS 5GB/月），无实质变更。
- **PopVPN**：已在库；FREE6M 180 天 Premium 活动已于 12-28 截止，常设免费档无实质变更。
- **Product Hunt 近期免费 VPN**：Veliro（12-20）、PQ-VPN（12-23，3 天 5 GB 试用）等均为本窗口之前发布或已评估，无 48 小时内新上线服务。
- **家宽 IP**：本窗口无新增免费家宽 VPN 服务；博客 Throne 文中住宅 IP 为自购链式落地、ZTurbo 为付费机场广告，均非免费家宽档。

## 墓碑 / 停服复核

- 本窗口未发现免费档关停/取消的确证消息（Atlas、F-Secure FREEDOME 为历史停服/付费产品整合复述；VPN Russia 免费服务器临时关闭为 12-20/22 消息，此前已记）。

## 同步

- YAML 未改动，不做页面/仓库同步。
