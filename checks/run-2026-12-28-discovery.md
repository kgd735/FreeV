# 每日检索运行日志 — 2026-12-28

- 检索窗口：过去 24–48 小时（2026-12-26 ~ 2026-12-28）。
- 检索方式：固定来源博客「科技共享」首页及新文章全文 + 网络搜索（新上线免费 VPN、免费档关停/取消、中文榜单、家宽 IP、Product Hunt）；候选官网/来源核查。
- 数据库现状：82 条 entries（81 active、1 uncertain、家宽 8 家）、removed 1 条、discontinued 6 条（2026-12-28 每周复核后）；本次无新增、无关停，YAML 未改动，未同步页面/仓库。
- 备注：本次运行首个 exec（目录列表）结果触发执行风险检查，按安全指示未再运行仓库内脚本/git 命令；因 YAML 无改动，本次无需同步，不影响结论。

## 博客「科技共享」（kjgx668.blogspot.com）48 小时内新文章

- **《节点魔方NodeCube重磅更新！新增日韩家宽住宅落地，免费节点+老司机WARP+住宅出口三合一…》**（2026-12-26T19:01-08:00 发布，即北京时间 12-27 11:01，昨晨运行后发布）：自托管 Cloudflare Worker 订阅聚合工具更新，新增日本/韩国家宽住宅落地各 12 个（Clash 系专属、链式前置、默认关闭、活率波动、常态 10–30 Mbps），另有公开免费节点自动测活、老司机+WARP 链式出口（18 组 DNS）、每 3 小时刷新、ACCESS_KEY 与伪装页；不用服务器/绑卡（Cloudflare 免费额度）。核实结论：GitHub 仓库 KJGX66F/NodeCube README 与博客一致——节点来自公开上游源、WARP 用公开共享账号、住宅为志愿者家宽；属自托管聚合工具而非运营方提供的免费档 VPN 服务，延续 2026-12-24 口径不入库；属家宽 IP 相关免费代理工具，按汇报规则简报。来源：https://kjgx668.blogspot.com/2026/12/nodecubewarp.html 、https://github.com/KJGX66F/NodeCube
- **《全网首发！2026年12月28日免费分享全网最新124免费撸永久可用科学翻墙clash,ssr,v2ray,trojan节点…》**（2026-12-27T16:50-08:00 发布，即北京时间 12-28 08:50）：28 个 pCloud 节点文件链接（解压密码在视频中）+ 付费机场 ZTurbo 广告（家宽节点、优惠码 vip777 九折）。免费节点文件分享、非免费 VPN 服务，不入库；节点来源/安全性未核实。来源：https://kjgx668.blogspot.com/2026/11/20261201156clashssrv2raytrojan50000kyou.html
- 首页其余文章：Throne 教程（12-24）、NodeCube 初版（12-22）及更早，48 小时内无其他新文。

## 候选但未收录 / 无变更

- **FreeWaveVPN**：官网 updates 页仍为「Where enabled」条件开放的免费档/24 小时 1 GB 试用，额度未公布，延续既有结论暂未入库待条款明确。来源：https://freewavevpn.com/en/updates
- **PopVPN**：已在库；FREE6M 180 天 Premium 活动 12-28 截止，常设免费档无实质变更。
- **Nova Shield / PQ-VPN**：分别为付费 VPN 功能 waitlist、3 天 5 GB 试用，无常设免费档，不收录（Nova Shield 昨日已评估）。
- **Firefox 内置 VPN / Proton / Windscribe / hide.me / ZoogVPN / AdGuard**：12-26~28 榜单与库内一致（Firefox 桌面/Android 不限量至 2027-01-31、iOS 5GB/月；Proton 不限量 1 设备 10 国、Windscribe 10GB、hide.me 不限量 8 地点、ZoogVPN 10GB、AdGuard 3GB），无实质变更。
- **家宽 IP**：本窗口无新增免费家宽 VPN 服务；博客 NodeCube 日韩家宽为志愿者节点聚合（见上），另有 home-egress-skill / such757/freeip 等共享家宽池/节点池工具消息，均为节点聚合而非运营方免费档，不入库。

## 墓碑 / 停服复核

- 本窗口未发现免费档关停/取消的确证消息（Atlas/Google One/Microsoft Defender/F-Secure FREEDOME 为历史停服或付费产品整合复述；Surfshark 关闭的是免费 DNS 而非 VPN 免费档；VPN Russia 免费服务器临时关闭为 12-20/22 消息，此前已记）。

## 同步

- YAML 未改动，不做页面/仓库同步。
