# 每日检索运行日志 — 2026-12-17

- 检索窗口：过去 24–48 小时（2026-12-15 ~ 2026-12-17）。
- 检索方式：网络搜索（新上线免费 VPN、原付费新增免费档、免费档关停/取消、免费额度变更，中英文 + 新闻）+ Product Hunt / 家宽 IP + 墓碑复核。
- 数据库现状：70 条 entries（69 active、1 uncertain、家宽 8 家）、removed 1 条、discontinued 6 条；本次新增 1 条。

## 新增收录

- **YiVPN**（yivpn.net，官网规格页 2026-12-15 更新、2026-12-17 抓取核实）：长期免费档为每天 90 分钟活跃时长（断开暂停计时，16:00 UTC / 北京时间 00:00 重置，未声明 GB 上限）、1 台设备、免注册/免邮箱/免信用卡；中继位于美国、日本、新加坡与欧洲（免费档国家子集未单独公开，付费 YiPro 为全部线路、3 台设备、$2.99/月起）；平台 Windows 10/11、macOS 11+、Android 7.0+（iOS 尚未推出）；协议 Hysteria2 + VLESS+REALITY（内置 sing-box 1.14.3）。日志：零日志 + RAM-only 中继宣称，无独立审计，运营方未具名。IP 类型：免费档无家宽出口，专用住宅 IP 为付费附加项（$4.29/月起，官网 2026-12-15 对比页），推定机房 IP（residential_ip.has=false）。来源：https://yivpn.net/en/ 、https://yivpn.net/en/vs/mullvad-vpn/（2026-12-15）。

## 候选但未收录

- **Clannad VPN**（clannad.io，2026-11 上线，12-15 Product Hunt 曝光）：纯付费（$5.99/月起，加密货币支付，5 台设备），无免费档，不收录。来源：http://nokyc.watch/s/clannad-vpn
- **Wombat VPN**（GitHub，2026-12-16 更新）：免费开源 macOS VPN 客户端（WireGuard/AmneziaWG/AnyConnect/Tailscale），无运营方服务器网络，不收录。来源：https://github.com/ventz/wombat-vpn
- **91VPN**（Product Hunt 2026-12-05）：仍无官网可核实的免费时长/节点/日志政策，继续列为周检候选。

## 已入库、无实质变更

- **Firefox built-in VPN**：12-15/16 报道均为转载 2026-12-08 iOS 上线（5GB/月免账号）与桌面/Android 假日不限量至 2027-01-31，已记入，无新变化。
- **Proton / Windscribe / hide.me / TunnelBear**：2026-12-15/17 按官网核对的对比与库内一致（Proton 不限量 1 台、Windscribe 10GB 确认邮箱、hide.me 不限量 8 地点、TunnelBear 2GB）。
- **ZoogVPN / AdGuard VPN / 闪连 VPN**：2026-12-16 中文榜单与库内一致（Zoog 10GB/月 1 台、AdGuard 3GB/月 2 台）；闪连仅免费试用，不收录。
- **家宽 IP**：2026-12-15 住宅 IP 对比所列均为付费/代理（SOAX Sandbox 流量仍 $5/GB），无新增免费家宽 VPN。

## 墓碑 / 停服复核

- **Anomi VPN**（removed，2026-11-09）：Chrome Web Store 扩展仍为 v1.4（2025-07-19 更新），无晚于 removed_date 的恢复证据。按规则跳过，不重新加入。来源：https://chromewebstore.google.com/detail/anomi-vpn-free-residentia/agbklapacbpooaenpbmboiodiphfcjnh?hl=en
- **Atlas VPN / ZenMate / Private Tunnel**：2026-12-15 矩阵复述历史停服（2024-04-24 / 2023-05-01 / 已淘汰），无新确证，不新增 discontinued 记录。
- 本窗口未发现免费档关停/取消的确证消息。

## 同步

- YAML 已改动（69→70 条），校验 `node scripts/build.js` 通过（70 entries，69 active + 1 uncertain，8 residential），同步快照已生成（70 条）。
- Muse artifact 网页（mian-fei-vpn-shu-ju-ku）：artifact.edit 构建成功（70 卡，与 YAML 一一对应；公开链接仍为旧版，未重新发布，由 GitHub Pages 取代）。
- Git：sync.sh 已推送（ec27a54，远程 HEAD 核对一致），GitHub Pages 自动更新。
