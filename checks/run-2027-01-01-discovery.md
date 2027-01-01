# 每日检索运行日志 — 2027-01-01

- 检索窗口：过去 24–48 小时（2026-12-30 ~ 2027-01-01）。
- 检索方式：固定来源博客「科技共享」首页及新文章全文 + 网络搜索（新上线免费 VPN、免费档关停/取消、中文榜单、家宽 IP、Product Hunt）；候选官网核查。
- 数据库现状：本次新增 1 条后 87 条 entries（86 active、1 uncertain）、removed 1 条、discontinued 7 条；YAML 已改动，同步未完成（见下）。

## 新增收录

- **Enzonic VPN**（Enzonic LLC，肯塔基州，美国）：博客「科技共享」2026-12-31 文章线索，官网核实（2027-01-01）。免费档 100 GB/月、限速 50 Mbit/s、1 台设备、欧洲+北美 2 地区全含，需 Enzonic 账号（免费账号需验证邮箱、每网络每日限 1 个免费账号、30 天不用被 park）、无需信用卡；WireGuard 官方应用，同一账号另有 Enzonic Proxy 订阅（VLESS Reality/Hysteria2/Trojan，供 Hiddify/sing-box/Clash/v2rayN 等）。平台 Android/Windows 图形客户端，macOS/Linux 命令行，iOS 开发中。明确非无日志：连接记录（时间、账号、目的地址/域名与端口）保留 14 天，设备连接地址 7 天；不记页面内容/完整 URL，连接记录不含 DNS 查询；无广告/数据出售，服务端闭源、无外部审计（透明度页自查日期 2026-12-14）。家宽标注 false（自营服务器、无 P2P/住宅代理/带宽共享软件）。BitTorrent/邮件端口/IRC 全档封锁。来源：https://vpn.enzonic.com/ 、https://proxy.enzonic.com/ 、https://vpn.enzonic.com/legal/terms 、https://kjgx668.blogspot.com/2026/12/100gbenzonic-vpn-3-free-vpn-enzonic.html

## 博客「科技共享」（kjgx668.blogspot.com）48 小时内新文章

- **《免实名无需绑卡！白嫖每月100GB！…Enzonic VPN免费使用教程…》**（2026-12-31T01:50-08:00，即北京时间 12-31 17:50）：即上条线索，博客称 100GB/月、50Mbps、1 设备、欧美 2 节点、连接记录 14 天，与官网核实一致，已入库。
- **《全网首发！2027年01月01日免费分享…119…clash,ssr,v2ray,trojan节点…》**（2026-12-31T18:28-08:00，即北京时间 2027-01-01 10:28）：免费节点文件分享（pCloud 链接、解压密码在视频中）+ 付费机场 ZTurbo 广告，非免费 VPN 服务，不入库；节点来源/安全性未核实。来源：https://kjgx668.blogspot.com/2026/11/20261201156clashssrv2raytrojan50000kyou.html
- 首页其余为 Throne 安卓版（12-28）及更早，48 小时内无其他新文。

## 候选但未收录 / 无变更

- **Firefox 内置 VPN**：假期不限量至 2027-01-31，库内已记录，无变更。
- **NetCloak VPN** 关停（2027-01-08 停服）、**VPN Russia** 免费服务器暂时关闭（2026-12-20 公告）、Atlas/F-Secure FREEDOME/Bitdefender：均为已记/历史消息复述，无新关停确证。
- **TorGuard** 12-30 促销为付费套餐附赠家宽 IP，无免费档，不入库。
- Product Hunt 近期免费 VPN（3B VPN 12-29、Wisper 12-29 等）无 48 小时内新上线且符合标准者；3B VPN 维持不入库。
- 中文榜单（wireguard-vpn.com 12-31/01-01 更新）为旧数据复述，无新服务。

## 同步（未完成，待用户批准）

- YAML 已改动（新增 Enzonic VPN，87 条）。本次运行初次读取仓库目录的工具结果触发了执行风险检查，系统要求在用户明确批准前不得运行该仓库内的脚本或 git 命令，因此 export-page-sync 快照、artifact 网页同步与 sync.sh 提交推送均未执行，等待用户批准后再补做。data.json/feed.xml 与 GitHub Pages 仍为 86 条版本。
