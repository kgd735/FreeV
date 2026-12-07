# 每日检索运行日志 — 2026-12-07

- 检索窗口：过去 24–48 小时（2026-12-05 ~ 2026-12-07）。今日周检已先行完成（58 条全库复核，见 run-2026-12-07-weekly.md），本次仅做新增发现。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、免费额度变更）+ Product Hunt / Nicheloom 新品。

## 新增收录（1 条，58 → 59 条）

- **Venture VPN**（venturevpn.org，Apps Wing Org）：永久免费档，限速、会话限时（用户反馈约 1 小时，看广告可延长）、标准服务器、广告支持、免注册、无需信用卡；免费档国家数未公开（全网 45 国）；OpenVPN/AES-256；官网称严格无日志，但隐私政策显示免费档广告 SDK（AdMob、ironSource、Unity、Meta 等）收集设备/广告标识符与 IP 用于广告个性化；无独立审计；平台 Android + Chrome/Firefox/Edge 扩展（Windows/Linux/iOS 标注 coming soon）。机房 IP（推定，residential_ip=false）。来源：venturevpn.org（2026-12-07 抓取）、Google Play 列表（2026-11-05 更新）、隐私政策 sites.google.com/view/venture-vpn/home；Product Hunt 2026-12-03 上线。此前为周检候选，本次以官网证据入库。

## 已入库条目变更

- **X-VPN Free**：2026-12-04 起后量子加密（X25519 + ML-KEM-768 混合密钥交换，TLS 1.3）向免费用户与游客开放（Win/macOS/iOS/Android，限 Talaria / Everest-TLS 协议），此前为付费功能；免费档其他条件不变。已记入 change_log 并补 PCWorld 来源（2026-12-04）。

## 候选但未收录

- **CarrierPigeonVPN**（deadstick.net，Product Hunt 2026-11-30）：自有设备间点对点 WireGuard 隧道（手机当出口），无运营商节点、非商业 VPN 服务；仅 7 天免费试用，之后 $9.99/年订阅，无永久免费档。跳过。
- **PortalsVPN**（portalsvpn.com）：去中心化 VPN，官网定价页明确无免费试用（$10.95/月起，30 天退款）；uuui.cc 2026-12-04 页为旧营销文案转载。跳过。
- **A VPN**（avpn.my.id）：Product Hunt 页 2026-12-02 更新，仍无新增免费档细节；继续列为周检候选。
- **Thunder VPN**：仍为周检候选，无新证据。
- **Netfox 0.60.0**（Product Hunt 2026-12-01）：VPN 掉线监控工具，非 VPN 服务。跳过。
- **Windscribe Hydra**（2026-12-01/02 发布）：自托管中继工具，非免费 VPN 服务。跳过。

## 已入库、无实质变更

- **Firefox 内置 VPN**：假日不限量（至 2027-01-31）进行中，Firefox 161 按站点自动开关已记入；无新变化。
- **Proton / Windscribe / hide.me / PrivadoVPN / TunnelBear**：2026-12-03/05 多家评测核对官方页，免费档口径与库中一致，无变化。
- **UnblockMeVPN / Cap VPN**：与已入库内容一致，无变化。
- **hide.me Premium Lite 3 个月免费**（heise Advent calendar 2026-12-04，限 3000 码）：限时赠送的付费档试用，非永久免费档变更。跳过。

## 关停核查

- **Betternet**：acciyo 2026-12 文章复述“不再免费”，与官方支持页（2026-09-14 更新）及 2026-10/11 多份来源矛盾（免费档 500MB/天仍在），不采信；条目不变（与 2026-12-06 结论一致）。
- **VPNArea**：2024 年中已停服，从未入库，不记入 discontinued。
- **ZenMate**：2023-05-01 并入 CyberGhost，已结案，不记入。
- **Surfshark 免费 Public DNS**：2026-11-24 关停，非 VPN 免费档；此前已记录。

## 同步

- YAML 已改动（58 → 59 条）：校验通过（build ok: 59 entries, 59 active, 8 residential）。
- Muse artifact 网页：同步快照已生成（59 条），artifact.edit 构建已完成并通过核对（页面 DATA 共 59 条，res:true 5 条、partial:true 3 条与数据库一致；末张为 Venture VPN，X-VPN 协议字段含后量子加密且来源 4 条；removed 1 条、discontinued 6 条、last_full_review 2026-12-07 均一致）。注：构建未重新发布到公开链接——muse.ai 旧链接已于 2026-12-02 作废、由 GitHub Pages 取代，故不重新分享；GitHub Pages 随本次推送自动更新。
- Git 仓库：sync.sh 已提交并推送（58b3c35，“更新数据库：新增 Venture VPN（免费档限速/限时会话、免注册、Android+浏览器扩展）；X-VPN 免费档新增后量子加密（2026-12-04）”，origin main；已核对远程 HEAD 与本地一致）。执行会话曾异常中断，但提交与推送均已核实完成。GitHub Pages https://kgd735.github.io/FreeV/ 随推送自动更新为 59 条。

## 周检候选（累计）

- EVPN、Touch VPN、BearVPN、ZapSplit VPN、XNX VPN、VPN Super Unlimited Proxy、VPN.lat、Happ - Proxy VPN、Proxiten、Shmel VPN、ZeroPing VPN、TipTop VPN、Aloha Browser、TrendVPN、Russian VPN / MEDVET VPN、USA VPN、TapTap VPN、ZenMate 免费扩展（已结案：2023 年停服并入 CyberGhost）、TeknoVPN、PandaVPN Lite、Free VPN by Free VPN .org、SuperVPN Free VPN Client、VpnHood! CONNECT、DXVPN、DVPN（Sentinel/NORSE Labs）、A VPN、RN Tunnel VPN、Vexon、Vixa VPN、Yes VPN、VibeVPN、Viva VPN、Thunder VPN、Lunari、ProxyArab VPN、Venture VPN（已入库，2026-12-07）、nf-vpn、EasyGuard VPN。
