# 每日检索运行日志 — 2026-11-29

- 检索窗口：过去 24–48 小时（2026-11-27 ~ 2026-11-29）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、免费额度变更）+ Product Hunt / Nicheloom 新品。

## 新增收录（1 条，50 → 51 条）

**Hiro VPN**（id: hiro-vpn）
- 官网：https://gethirovpn.com
- 免费档要点：前 7 天不限量，之后每月 3 GB 免费、永久有效；无需注册、无需信用卡。
- 平台：Windows、Android、iOS、macOS、Linux、路由器固件。
- 协议：VLESS（+ Reality）、多跳、Tor 支持、kill switch、分流。
- IP 类型：residential_ip = false——无家宽/P2P 功能，机房 IP（推定）。
- 日志/审计：严格无日志宣称，但无独立审计、无透明度报告、无 warrant canary（Techwrix 2026；blok-encrith 2026-11-08）；运营方 Wolle Development Limited；Play 数据安全声明：不与第三方共享数据；App Store 标注“未收集数据”。
- 规模证据：Google Play 1000 万+下载、4.3 星（455,421 条评分）；应用 2024 年上线。
- 证据日期：官网免费档说明于 2026-11-29 核实（官网当日更新）。
- 注意：免费档国家数与设备数未披露；免费档为试用后转 3 GB/月，非全程不限量。
- 来源：官网 gethirovpn.com/en、Google Play、App Store、Techwrix 评测（见 YAML sources）。

## 候选但未收录

- **DIGGO / dvpn-x.com**（2026-11-28 Facebook/Instagram 宣布“We're live”）：“NO LOGS | NO LIMITS”广告，实为 Sentinel dVPN 节点注册表（36 个已验证节点），需自行粘贴节点 ID 到 Sentinel 兼容客户端使用；本身不是 VPN 服务、无自有免费档、无应用。跳过，不入库。
- **DXVPN**（dxvpn.sechb.com）：免费档确实存在（1 台设备、10 GB/月、最高 50 Mbps、无需绑卡；VLESS/Trojan/AmneziaWG/Hysteria2 等 7 协议，Telegram 管理），但服务条款“最后更新 255 天前”，服务至少 2026 年 3 月已存在，非 24–48 小时内新上线；目前仅 2 个节点在线。列为周检候选，留待 2026-11-30 周检评估是否补录，本次不入库。
- **DVPN（Sentinel / NORSE Labs）**：App Store/Play 均有免费档（“免费档覆盖最热门国家”，Plus 付费解锁全部位置），v2.6.1（2026-11-10）；免费档并非 24–48 小时内新增。列为周检候选，留待 2026-11-30 周检评估。
- **EVPN**（evpn.com）：免费 VPN，iOS TestFlight，WireGuard，当前 15 城/13 国在线；此前已列为周检候选，官网网络状态页每日更新不构成新的免费档信息。留待 2026-11-30 周检评估。
- **Yes VPN - Super Right VPN 2026**：Play 列表称免费 1–10 GB/月，但应用 2025-12-31 更新、非新上线，且仅 APK 镜像站/Play 列表信息、无官网与隐私政策可核实。证据不足，继续监控。
- **ConnectVPN**（Telegram 机器人）：5 天免费 Premium 试用，非永久免费档。跳过。
- **VpnHood! CONNECT / NymVPN free pass / VPN.lat / VPN - Super Unlimited Proxy**：此前已评估，无新变化（见 2026-11-28 日志）。
- **Megamesh.sh / free-vpn-unlimited（GitHub）/ TotalHeal ZeroGate**：自托管工具或企业零信任产品，非面向消费者的免费 VPN 服务。跳过。
- **Meow - Smart VPN**：自带订阅的代理客户端，不提供服务器。跳过。
- **EasyGuard VPN**（Product Hunt 2026-11-23）：未见免费档说明；且超出 24–48 小时窗口。跳过。
- **Vulcain VPN / Oxyn VPN**：试用、无永久免费档，此前已跳过，无新变化。

## 已入库、无实质变更

- **Firefox 内置 VPN**：11 月 10 日起假日不限量（至 2027-01-31）已入库；Firefox 161（2026-11-24）为免费 VPN 增加桌面端按站规则（Always on/off），属功能升级、免费档不变，不改 YAML，记入周检备注。
- **GoVPN 2.0**：官方称“免费档保持免费”，无额度变更。
- **EthicalVPN / HotaruNet / CasperVPN**：均已入库，无新动态。
- **hide.me Free**：本次核实两项来源冲突——（1）woootech 称“FAQ 说 10 GB”，官网免费页（2026-11-29 实测）明确“我们从不限制数据”，不限量成立；（2）vpnalert 称 8 个免费地点含新加坡，官网免费页未列国家名，仍以 2026-11 评测口径（新加坡为付费档）为准。条目不变。
- **Speedify Free**：woootech 仍写 2 GB/月，与 2026-11-23 官网博客核实（注册账号 5 GB/月）冲突，已有定论，不改。
- **Proton VPN Free / Windscribe / PrivadoVPN / TunnelBear / ZoogVPN**：多家 11 月 27 日更新的榜单复述已有信息，免费档均无变化。
- **VPN Gate**：SoftEther VPN Gate 客户端 2026.11.28 构建为常规更新，免费档无变化。

## 关停核查

- **Airvoy**（airvoy.app）：2026-11-27 宣布停服（“免费上网”服务、商业模式不可持续）。该服务未在库中（非 VPN 条目），不记入 discontinued。
- **Surfshark 免费公共 DNS** 2026-11-24 关停：关停的是免费 DNS 解析服务，不是 VPN 免费档，与本库范围无关（与 2026-11-28 结论一致）。
- **Mullvad 公共 DNS** 2026-11-02 关停：同为 DNS 服务，与本库范围无关。
- **Samsung Max**：已在 discontinued；11 月 18 日更新称 One UI 9 开始移除该应用，停服状态无变化。
- **F-Secure FREEDOME VPN**：逐步淘汰（Win/Mac 支持 2026-09-11 结束，Android/iOS 2027-03 结束），该服务从未以免费档入库，不记入 discontinued。
- **Atlas VPN / ClearVPN / SurfEasy**：已在 discontinued，无变化。
- **Betternet**：acciyo 旧文仍称“不再免费”，无官网依据，与官网免费档（500MB/天）矛盾，不采信，条目保持 active。

## 同步

- YAML：校验通过（`node scripts/build.js`：51 entries，51 active，8 residential）。
- Git：`bash sync.sh` 已提交并推送到 origin main（提交 ef3eb52「更新数据库：新增 Hiro VPN（2026-11-29，50→51 条）」）。
- Artifact 网页（slug: mian-fei-vpn-shu-ju-ku）：artifact.edit 同步构建已完成并校验通过——页面内嵌数据 51 条，家宽 true 5 家、partial 3 家、unknown 1 家，末条为 Hiro VPN，页首总数/统计卡/结果计数/页脚均已改为 51；停服 6 条、移除 1 条未变。注意：公开链接仍显示上一共享版本，新构建需用户重新批准分享后才会更新公开链接。

## 周检候选（累计）

- EVPN、Touch VPN、BearVPN、ZapSplit VPN、XNX VPN、VPN Super Unlimited Proxy、VPN.lat、Happ - Proxy VPN、Proxiten、Shmel VPN、ZeroPing VPN、TipTop VPN、Aloha Browser、TrendVPN、Russian VPN / MEDVET VPN、USA VPN、TapTap VPN、ZenMate 免费扩展、TeknoVPN、PandaVPN Lite、Free VPN by Free VPN .org、SuperVPN Free VPN Client、VpnHood! CONNECT、DXVPN（新增）、DVPN（Sentinel/NORSE Labs，新增）。
