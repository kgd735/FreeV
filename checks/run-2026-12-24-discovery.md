# 每日检索运行日志 — 2026-12-24

- 检索窗口：过去 24–48 小时（2026-12-22 ~ 2026-12-24）。
- 检索方式：固定来源博客「科技共享」首页及新文章全文 + 网络搜索（新上线免费 VPN、免费档关停/取消、中文榜单、家宽 IP、墓碑复核）；候选官网核查。
- 数据库现状：80 条 entries（79 active、1 uncertain、家宽 8 家）、removed 1 条、discontinued 6 条；本次 YAML 未改动。

## 博客「科技共享」（kjgx668.blogspot.com）48 小时内新文章

- **2026-12-23《全网首发！2026年12月24日免费分享…166…clash,ssr,v2ray,trojan节点》**（2026-12-23T16:55-08:00 发布）：24 个 pCloud 节点文件链接（解压密码在视频中）+ 付费机场 ZTurbo 广告（家宽节点、优惠码 9 折）。属免费节点文件分享、非免费 VPN 服务，不入库；节点来源/安全性未核实。来源：https://kjgx668.blogspot.com/2026/11/20261201156clashssrv2raytrojan50000kyou.html
- **2026-12-22《全网首发！节点魔方NodeCube开源！一键获取 免费节点+老司机WARP出口…永久免费无限流量》**（2026-12-22T19:30-08:00 发布，北京时间 12-23 11:30，昨晨运行后发布）：开源工具 NodeCube，部署到用户自己的 Cloudflare Worker（免费额度、不用服务器/绑卡），自动抓取公开免费节点、服务端 TCP 测活过滤，每 3 小时刷新，转 Clash/sing-box/Base64 订阅；含「老司机」+ WARP 链式出口（18 组 DNS）、ACCESS_KEY 访问密钥与伪装页；GitHub KJGX66F/NodeCube（2026-12-23 索引：64 stars）。核实结论：自托管订阅聚合工具、节点来自公开上游源、WARP 用公开共享账号，非运营方提供的免费档 VPN 服务，不入库；与免费 VPN 相关的免费代理工具资源，按汇报规则简报。来源：https://kjgx668.blogspot.com/2026/12/nodecube-warp.html 、https://github.com/KJGX66F/NodeCube

## 新增收录

- 无（本窗口内无新上线/新增免费档的合格服务）。

## 候选但未收录 / 待处理

- **9F VPN**（9fvpn.com）：Product Hunt 2026-12-15 上线，此前运行未评估，属漏收候选；2026-12-24 官网核实合格——免费档无广告/免注册/免卡，150 MB/天高速流量后降速 Slow Mode 0.256 Mbps 至 00:00 UTC+6:30 重置，免费 2 地点（德国纽伦堡、美国洛杉矶），VLESS+REALITY（Hysteria2 为 VIP），sing-box 1.14.3，iOS/Android/macOS/Windows，运营方 9F Technologies LLC（美国），隐私政策 2026-11-20 更新（不记访问站点/DNS/流量内容、不存 IP、无广告/追踪 SDK；每日用量总量保留 40 天、IP 哈希 48 小时），无独立审计证据，IP 类型未提家宽（推定机房）。**本次未入库原因**：上线日期在本窗口外，且本次运行首个 exec 结果触发执行风险检查，同步所需的 node 导出脚本与 sync.sh（git 提交/推送）被禁止运行；为避免 YAML 与网页/仓库不一致，待用户批准运行同步脚本后补录并同步。来源：https://9fvpn.com/guides/9f-vpn/ （2026-12-14 发布、2026-12-21 更新）、https://www.producthunt.com/products/9f-vpn/launches/9f-vpn
- **tunnelbird**：2026-12-23 曝光的免费开源 WireGuard/OpenVPN 客户端（Linux/macOS），无运营方服务器网络，不收录。来源：https://licitpro.fr/en/resource/tunnelbird
- **vault net VPN**：2026-12-23 上架，仅 7 天免费试用（优惠码 BETA），无常设免费档，不收录。来源：https://techtools.cz/launchpad-api/listing/27455-vault-net-vpn
- **Now VPN**：Google Play 2026-12-22 更新，免费档不限时/不限量含广告、免注册；但为 2021 年起的老应用（50M+ 下载），本窗口无新增免费档消息，不作新增收录；运营方口径不一致（商店 World Creation Technology Limited 香港 / 政策 Star Core Studio 新加坡），如需补录老牌漏收再议。来源：https://play.google.com/store/apps/details?id=com.now.vpn&gl=DE 、https://safetyscorer.com/apps/now-vpn（2026-12-20 更新）
- **NoriVPN / TrickyBird**：均为 2026-12-22 上线，昨日已评估（7 天试用 / 网页代理），结论不变。
- **Proton / Windscribe / hide.me / Privado / TunnelBear / Firefox 内置 / ZoogVPN / AdGuard**：12-22~24 榜单与库内一致，无实质变更（Firefox 桌面/Android 不限量至 2027-01-31、iOS 5GB/月均已在库）。
- **家宽 IP**：本窗口无新增免费家宽 VPN；博客 NodeCube 的 WARP 出口为 Cloudflare 机房 IP，非家宽。

## 墓碑 / 停服复核

- **Anomi VPN**（removed，2026-11-09）：Chrome Web Store 扩展仍为 v1.4（2025-07-19 更新），无晚于 removed_date 的恢复证据。按规则跳过，不重新加入。
- 本窗口未发现免费档关停/取消的确证消息（Atlas/Google One/Microsoft Defender 为历史停服复述；VPN Russia 免费服务器临时关闭、承诺恢复，昨日已记）。

## 同步

- YAML 未改动，不生成页面快照、不触发 artifact.edit、不运行 sync.sh。
- 备注：本次运行首个 exec（目录列表）结果触发执行风险检查，按安全指示未运行仓库内任何脚本/git 命令；9F VPN 补录需待批准后执行同步流程。
