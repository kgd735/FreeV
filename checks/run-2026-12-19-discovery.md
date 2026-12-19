# 每日检索运行日志 — 2026-12-19

- 检索窗口：过去 24–48 小时（2026-12-17 ~ 2026-12-19）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、中文榜单、Product Hunt、家宽 IP + 墓碑复核）。
- 数据库现状：72 条 entries（71 active、1 uncertain、家宽 8 家）、removed 1 条、discontinued 6 条；本次新增 1 条（候选补录）。

## 新增收录

- **DXVPN**（dxvpn.sechb.com，官网 2026-12-09 抓取、指南/信任页 2026-09-25 复核，2026-12-19 入库）：2026-11-29 起列为周检候选、本次复核确认的常设免费档（非试用）——10 GB/月、最高 50 Mbit/s、1 台设备、需账号（邮箱/密码或 Telegram bot @dxvpnbot）、无需信用卡；免费档含全部 7 种协议（VLESS+Reality、Trojan、AmneziaWG、Hysteria2、VLESS+WebSocket、Shadowsocks 2022、VMess），经第三方 v2ray/Clash/sing-box 客户端订阅链接使用；仅 2 个节点在线（含荷兰阿姆斯特丹），香港/东京/新加坡规划中。日志：自称不记录流量内容/访问站点/DNS 查询，保留邮箱、密码哈希、套餐/付款状态与每周期总流量，订阅结束/删号后 30 天删除；warrant canary 2026-04-03、透明度报告 Q1 2026（0 请求）；无独立审计，运营方/司法辖区未在核查页披露。IP 类型：自租/裸金属服务器，无家宽/P2P 功能，机房 IP（residential_ip.has=false）。来源：https://dxvpn.sechb.com/ 、https://dxvpn.sechb.com/guides/choose-vpn-protocol/ 、https://dxvpn.sechb.com/trust/ 、https://dxvpn.sechb.com/guides/vpn-logging-explained/（2026-09-25/12-09）。

## 候选但未收录

- **DWZVPN**（dwzvpn.com，2026-12-18 APK 发布消息）：免费仅为 Trial——新用户 10 GB/30 天、3 台设备，官网明示仅在特定促销期不定期提供，用完需升级付费；属限时试用、非长期免费档，不收录。来源：https://www.dwzvpn.com/ 、https://dwzvpn.net/（2026-12-18 前后抓取）。
- **PostQPN**（Product Hunt 2026-12-16）：自托管开源 WireGuard 工具（部署在用户自有服务器），无运营方免费服务，不收录。

## 已入库、无实质变更

- **Firefox built-in VPN**：12-16/17/18 报道仍为 12-08 iOS 上线（5GB/月免账号）与桌面/Android 假日不限量至 2027-01-31，已记入，无新变化。
- **ZoogVPN / AdGuard VPN / Proton**：2026-12-19 中文榜单与库内一致（Zoog 10GB/月、AdGuard 3GB/月 2 台）；闪连 VPN 仅免费试用，不收录。
- **家宽 IP**：2026-12-15 住宅 IP 对比所列均为付费/代理（SOAX Sandbox 流量仍 $5/GB），无新增免费家宽 VPN。

## 墓碑 / 停服复核

- **Anomi VPN**（removed，2026-11-09）：Chrome Web Store 扩展仍为 v1.4（2025-07-19 更新），无晚于 removed_date 的恢复证据。按规则跳过，不重新加入。来源：https://chromewebstore.google.com/detail/anomi-vpn-free-residentia/agbklapacbpooaenpbmboiodiphfcjnh?hl=en
- 本窗口未发现免费档关停/取消的确证消息（F-Secure FREEDOME 停服为付费产品迁移、非免费档；Betternet「不再免费」仍为 acciyo 无官方依据的旧闻，2026-12-14 周检已核实免费档未取消）。

## 同步

- YAML 已改动（71→72 条），校验 `node scripts/build.js` 通过（72 entries，71 active + 1 uncertain，8 residential），同步快照已生成（72 条）。
- Muse artifact 网页（mian-fei-vpn-shu-ju-ku）：artifact.edit 构建成功（72 卡，与 YAML 一一对应；公开链接仍为旧版，未重新发布，由 GitHub Pages 取代）。
- Git：sync.sh 已推送（55bb65e，远程 HEAD 核对一致），GitHub Pages 自动更新。
