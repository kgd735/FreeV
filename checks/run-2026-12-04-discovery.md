# 每日检索运行日志 — 2026-12-04

- 检索窗口：过去 24–48 小时（2026-12-02 ~ 2026-12-04）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、免费额度变更）+ Product Hunt / PeerPush 新品。

## 新增收录（1 条，54 → 55 条）

- **CitadelVPN**（citadelvpn.io，官网 2026-12 更新）：永久免费档，无广告、无期限、无需信用卡；与 5 天免费试用（5 GB、2 台设备）为两个独立 offer；免费档额度/设备数/国家数官网未公开、仅账户内显示（后续复核）；无日志承诺（RAM-only 服务器），无独立审计，巴拿马注册；协议 VLESS/Hysteria2/Shadowsocks/Trojan/AmneziaWG/WireGuard/OpenVPN；网络 1000+ 服务器、40+ 国；需注册账号（仅邮箱）。机房 IP（residential_ip=false）。注：2026-12-01 曾核查官网域名已出售、无免费档；本次核实 citadelvpn.io 已恢复上线，结论以本次为准。

## 已入库条目变更（1 条）

- **URnetwork**：日志/审计字段更新——Cure53 于 2026 年 11 月审计连接协议、数据平面、会话加密与对端身份（URN-01：9 项发现，8 高危 1 中危，全部修复并经 Cure53 验证复核；tao.media 2026-12-01、ur.io 官方文档）；此前“无独立审计”已订正。另 Android 应用获 Leviathan MASA AL2 评估（2025-05，通过）。免费档不变（30 GiB/天）。

## 候选但未收录

- **Vulcain VPN**（Product Hunt 2026-11-19，法国向）：仅 7 天免费试用，无永久免费档。跳过。
- **Thunder VPN**（Product Hunt 2026-12-01 上榜，Signal Lab 老牌应用）：免费+广告+VIP 模式，未见永久免费档的具体条款；非新上线。列为周检候选。
- **Lunari**（AppBrain，2026-11 上线 Android，约 3.2k 安装）：免费含广告，节点切换/测速功能；无独立官网与隐私政策可核实，是否自带服务器不明。列为周检候选。
- **ProxyArab VPN**（APKPure，2026-11-21）：免费每天 30 分钟、100+ 国；无官网/隐私政策可核实。列为周检候选。
- **Mysterium Dark**：仍为按量付费（MYST 代币），无免费档（与 2026-12-03 结论一致）。跳过。
- **CitadelVPN 5 天试用**：与永久免费档并存，已在新条目中注明，非独立候选。
- **Megamesh.sh / Pangolin**（Product Hunt）：自托管 VPN 工具，需自备 VPS，非托管免费 VPN 服务。跳过。
- **VpnHood / VibeVPN / Viva VPN**：仍为周检候选，未有新证据。

## 已入库、无实质变更

- **Proton VPN Free / Windscribe / hide.me / TunnelBear / PrivadoVPN / WARP**：多份 2026-12 榜单复述免费档，无变化（Windscribe 10 GB 需确认邮箱，vpnclue 2026-12-02 复核一致）。
- **Firefox 内置 VPN**：假日不限量（至 2027-01-31）已入库，无新变化。
- **StarVPN**：v2.47（2026-11-26）仍称 100 GB/月免注册、终身免费，无变化。
- **VPN Gate**：客户端插件新版 2026.12.02，服务本身无变化。

## 关停核查

- **GenerousVPN**：已关停、用户迁往 Windscribe（acciyo 近期文章），但从未入库，且关停非近期事件；不记入 discontinued。
- **VPNArea**：2024 年中下线（edefines 2026-10 复核仍无法访问），从未入库；不记入。
- **ZenMate 免费扩展**：2023-05-01 起停服并入 CyberGhost（Kape），现为纯付费；周检候选“ZenMate 免费扩展”就此结案，不入库。
- **Surfshark 免费 Public DNS**：2026-11-24 关停，非 VPN 免费档；不记入。
- **FREEDOME VPN**：分阶段停服进行中（Win/Mac 已于 2026-09-11 结束），该服务未入库（付费产品），无需记入。
- Atlas VPN / ClearVPN / SurfEasy / Samsung Max / Google One VPN 仍在 discontinued，无变化。

## 同步

- YAML 已改动（54 → 55 条）：校验通过（build ok: 55 entries, 55 active, 8 residential）。
- Muse artifact 网页：同步快照已生成（55 条），artifact.edit 构建已完成并通过核对（页面 DATA 共 55 条，末条 CitadelVPN；res:true 5 条、partial:true 3 条与统计一致；URnetwork 日志字段含 Cure53 内容；无残留“54 条”当前态表述）。注：构建未重新发布到公开链接——muse.ai 旧链接已于 2026-12-02 作废、由 GitHub Pages 取代，故不重新分享；GitHub Pages 随本次推送自动更新。
- Git 仓库：sync.sh 已提交并推送（06ee888，“更新数据库：新增 CitadelVPN（永久免费档）；URnetwork 补 Cure53 审计（2026-11）”，origin main）。GitHub Pages https://kgd735.github.io/FreeV/ 随推送自动更新为 55 条。

## 周检候选（累计）

- EVPN、Touch VPN、BearVPN、ZapSplit VPN、XNX VPN、VPN Super Unlimited Proxy、VPN.lat、Happ - Proxy VPN、Proxiten、Shmel VPN、ZeroPing VPN、TipTop VPN、Aloha Browser、TrendVPN、Russian VPN / MEDVET VPN、USA VPN、TapTap VPN、ZenMate 免费扩展（已结案：2023 年停服并入 CyberGhost）、TeknoVPN、PandaVPN Lite、Free VPN by Free VPN .org、SuperVPN Free VPN Client、VpnHood! CONNECT、DXVPN、DVPN（Sentinel/NORSE Labs）、A VPN、RN Tunnel VPN、Vexon、Vixa VPN、Yes VPN、VibeVPN、Viva VPN、Thunder VPN（新增）、Lunari（新增）、ProxyArab VPN（新增）。
