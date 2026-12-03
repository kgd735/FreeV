# 每日检索运行日志 — 2026-12-03

- 检索窗口：过去 24–48 小时（2026-12-01 ~ 2026-12-03）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、免费额度变更）+ Product Hunt / PeerPush 新品。

## 新增收录（1 条，53 → 54 条）

- **PryVPN**（pryvpn.com，2026-11-26 上线，今日首次发现）：永久免费、不限流量、无限速、无锁功能、无需信用卡；需邮箱或 Google 账号注册（无需姓名/电话）；7 国 8 个节点（DE/PL/ES/UK/AU/SG/US）；WireGuard + Stealth 模式（TLS over TCP 443）；自称零活动日志并公开数据留存清单（服务日志截断 IP 哈希保留 14 天），无独立审计；仅 Android 8+；Google Play 为封闭测试，但官网可直接下载 APK。机房 IP（residential_ip=false）。官网 https://pryvpn.com/ 与 PeerPush 列表已核实。注：上线日期 2026-11-26 在 24–48h 窗口外，但此前每日检索均未发现（PeerPush 为新来源），按新发现服务收录。

## 候选但未收录

- **Mysterium Dark**（F-Droid，2026-10-31 v2.2.2）：应用本身免费开源，但服务按使用量以 MYST 代币付费（"rent by the minute"），无免费档。跳过。
- **VibeVPN**（Product Hunt 2026-11-10，iOS）：仅称 "Free to start"，App Store 显示免费下载 + 内购（Premium 周付 $3.99 起），未见永久免费档的具体条款（额度/国家数）；且上线已逾三周。列为周检候选。
- **Viva VPN**（EliteCore (HK) Limited，iOS，v2.3.7 2026-11-12）：App Store 文案称免费不限流量、50+ 国、免注册、无日志，Premium 解锁去广告与更高速；无独立官网/隐私政策可核实，证据仅为应用商店文案。列为周检候选。
- **SWEEPR VPN**（Product Hunt 2026-11-15）：免费的仅 Wi-Fi 扫描与诊断工具，VPN 本体为付费（$15.99/月起）。跳过。
- **SubverseVPN**（Product Hunt 2026-10-15）：免费的仅 Telegram 专属通道（Telegram Rescue），非完整 VPN。跳过。
- **VPNDetection**（Product Hunt 2026-11-06）：VPN 检测 API，非 VPN 服务。跳过。
- **Citadel VPN**：免费安装 + 3 天 Pro 试用，之后付费；无永久免费档（与 2026-12-01 结论一致）。跳过。
- **Reset VPN**：仅免费试用，无永久免费档。跳过。
- **Meow - Smart VPN**：iOS 代理客户端，不提供服务器（与 2026-12-02 结论一致）。跳过。
- **NymVPN v2026.16**（2026-11-25）：QR 码免费通行证为限时体验，非永久免费档。跳过。
- **VpnHood**：仍为周检候选（免费开源 VPN，待周检核实官网与免费档细节）。

## 已入库、无实质变更

- **Proton VPN Free / Windscribe / hide.me / TunnelBear / PrivadoVPN / 1.1.1.1 WARP**：多份 2026-12 榜单复述免费档，无变化。
- **Firefox 内置 VPN**：假日不限量（至 2027-01-31）已入库，无新变化。
- **FREEDOME VPN（F-Secure）**：Windows/Mac 支持 2026-09-11 结束、Android/iOS 2027-03 结束；该服务未入库（付费产品），无需记入 discontinued。

## 关停核查

- 无新增关停。Atlas VPN / ClearVPN / SurfEasy / Samsung Max / Google One VPN 仍在 discontinued，无变化。

## 同步

- YAML 已改动（53 → 54 条）：校验通过（build ok: 54 entries, 54 active, 8 residential）。
- Muse artifact 网页：同步快照已生成（54 条），artifact.edit 构建已完成并通过核对（页面 DATA 共 54 条，末条 PryVPN；res:true 5 条、partial:true 3 条与统计一致）。注：构建未重新发布到公开链接——muse.ai 旧链接已于 2026-12-02 作废、由 GitHub Pages 取代，故不重新分享；GitHub Pages 随本次推送自动更新。
- Git 仓库：sync.sh 已提交并推送（a19c1d9，"更新数据库：新增 PryVPN（免费不限量，7 国，Android）"，origin main）。GitHub Pages https://kgd735.github.io/FreeV/ 随推送自动更新为 54 条。

## 周检候选（累计）

- EVPN、Touch VPN、BearVPN、ZapSplit VPN、XNX VPN、VPN Super Unlimited Proxy、VPN.lat、Happ - Proxy VPN、Proxiten、Shmel VPN、ZeroPing VPN、TipTop VPN、Aloha Browser、TrendVPN、Russian VPN / MEDVET VPN、USA VPN、TapTap VPN、ZenMate 免费扩展、TeknoVPN、PandaVPN Lite、Free VPN by Free VPN .org、SuperVPN Free VPN Client、VpnHood! CONNECT、DXVPN、DVPN（Sentinel/NORSE Labs）、A VPN、RN Tunnel VPN、Vexon、Vixa VPN、Yes VPN、VibeVPN（新增）、Viva VPN（新增）。
