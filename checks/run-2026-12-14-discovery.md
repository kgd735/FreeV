# 每日检索运行日志 — 2026-12-14

- 检索窗口：过去 24–48 小时（2026-12-12 ~ 2026-12-14）。
- 检索方式：网络搜索（新上线免费 VPN、原付费新增免费档、免费档关停/取消、免费额度变更，中英文）+ Product Hunt / Nicheloom 新品 + 既有候选与墓碑复核。
- 数据库现状：69 条 entries（68 active、1 uncertain、家宽 8 家）、removed 1 条、discontinued 6 条；本次新增 1 条。

## 新增收录

- **PopVPN**（popvpn.app，官网 2026-12-14 抓取核实）：新独立服务，2026-12-10/13 经 Early Adopters 活动（FREE6M，6 个月 Premium，至 2026-12-28）浮现；入库依据为其长期免费档而非限时活动——Free Starter $0/forever、无到期、不限量（官网称无 GB 上限/限速）、1 台移动设备（Android/iOS，桌面端仅 Premium）、需邮箱账号、无需信用卡、情景广告支持、免费服务器选择受限（免费国家数未公开；Premium 为 60+ 国家、2,400+ 服务器）。日志：严格零日志 + RAM-only 服务器宣称，2026-11 warrant canary（0 法庭命令/NSL/封口令），无独立审计，运营方未具名。IP 类型：无家宽/P2P 功能提及，推定机房 IP（residential_ip.has=false）。来源：https://popvpn.app/ 、https://onehack.st/t/popvpn-premium-6-months-for-0-5-devices-no-card/327883（2026-12-12/13）、https://babia.to/threads/giveaway-popvpn-premium-6-months-free-5-devices-60-countries-no-card.129910/（2026-12-10）。

## 候选但未收录

- **Ghostlane**（GitHub，2026-12-12）：开源 VPN 客户端，需自备服务器列表，无运营方免费服务器网络。非免费档 VPN 服务，不予收录。
- **BroVPN**（2026-12-13 更新）：VLESS/Hysteria 客户端，明文不含服务器、需自备订阅。不予收录。
- **Warren VPN Beta**（v1.1.70，2026-12-13）：Mullvad 分叉客户端、钱包认证，免费档/运营方证据不足。列为观察。
- **v2hub**（v2hub.net）：周检候选，本窗口无新证据（免费国家/额度/运营方仍未公开）。继续观察。

## 已入库、无实质变更 / 误报排除

- **Firefox built-in VPN**：iOS 5GB/月免账号（2026-12-08 上线）已记入；12 月 13–14 日报道均为转载，无新变化。
- **X-VPN**：后量子加密对免费/访客用户开放（2026-12-04 宣布、12-11 报道），免费额度本身无变更，不改条目。
- **Betternet**：acciyo「不再免费」仍为唯一来源，官网/应用商店仍有免费版（v9.3.0 于 2026-12-12 更新），不记 discontinued。
- **Proton / Windscribe / hide.me / PrivadoVPN / TunnelBear / AdGuard / ZoogVPN**：12 月 12–13 日多家按官网核对的对比与库内记录一致，无实质变更。

## 墓碑 / 停服复核

- **Anomi VPN**（removed，2026-11-09）：Chrome Web Store 扩展仍为 v1.4（2025-07-19 更新），无晚于 removed_date 的恢复证据。按规则跳过，不重新加入。
- **F-Secure FREEDOME VPN**：逐步淘汰（Windows/Mac 至 2026-09-11、Android/iOS 至 2027-03），付费产品无免费档、不在 entries，不记 discontinued。
- 本窗口未发现免费档关停/取消的确证消息。

## 同步

- YAML 已改动（68→69 条），校验 `node scripts/build.js` 通过（69 entries，68 active + 1 uncertain，8 residential）。
- Git：`sync.sh` 已推送（1feb14a，远程 HEAD 核对一致），GitHub Pages 自动更新。
- Muse artifact 网页（mian-fei-vpn-shu-ju-ku）：已生成同步快照（69 条）并触发 artifact.edit，构建结果待确认。
- Muse artifact 网页构建成功（69 卡，与 YAML 一一对应；公开链接仍为旧版，未重新发布，由 GitHub Pages 取代）。
