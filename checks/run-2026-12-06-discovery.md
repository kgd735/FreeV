# 每日检索运行日志 — 2026-12-06

- 检索窗口：过去 24–48 小时（2026-12-04 ~ 2026-12-06）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、免费额度变更）+ Product Hunt / Nicheloom 新品。

## 新增收录（2 条，56 → 58 条）

- **VPNmine**（vpnmine.com，SpaGreen, LLC，美国特拉华州纽瓦克）：永久免费档，无限流量、无会话上限、无广告、无需信用卡；免费档可用国家数未公开（全网 69 国）；免费档同时连接设备数为“少量”（具体数字未公开）；可免账号连接，账号可选邮箱/Google/Apple；WireGuard（ChaCha20-Poly1305），浏览器扩展走 HTTPS/SOCKS5 代理；不记录浏览/DNS/流量内容，但记录邮箱、随机设备 ID、连接服务器与时间；无独立审计；平台 Windows/macOS/Linux/Android/iOS/Android TV/Apple TV/浏览器扩展。机房 IP（residential_ip=false）。来源：vpnmine.com（2026-12-06 抓取）、vpnmine.com/pricing。
- **VynVPN**（vynvpn.com，Vyntech，澳大利亚新南威尔士）：免费档 1GB/天，7 国全开（美/英/德/澳/新/伊朗/加），5 台设备，仅需邮箱验证；VLESS + Reality/TLS（另 VMess/Trojan），AES-256，kill switch；自称架构级零日志（RAM-only 节点、无活动/连接日志），无独立审计；隐私政策页 404（2026-12-06）；平台 Windows/macOS/Linux/Android/iOS。机房 IP（residential_ip=false）。来源：vynvpn.com/pricing、vynvpn.com、vyntech.com.au/products/vynvpn。

## 已入库条目变更

- **Planet VPN Free**：免费档设备数订正——官网免费/付费对比表未注明免费档设备数，“10 台设备”为 Premium 档（ip-trackers 2026-12-02 复核）；新增手机端单次会话上限 2 小时（可无限重连）、免费档含 kill switch；Android 应用获 MASA Level 2 认证（Leviathan，2026-10-28，v8.5.7，有效期至 2027-10，仅应用层评估、非无日志审计）。last_verified 更新为 2026-12-06。

## 候选但未收录

- **Vulcain VPN**（vulcainvpn.com，Product Hunt 2026-11-19/23）：仅 7 天免费试用（首次连接起算、免卡），无永久免费档；付费 €1.95/周起。跳过。
- **Megamesh.sh**（Product Hunt 2026-11-16）：自托管 WireGuard 部署工具（MIT 开源），非托管 VPN 服务，无免费档服务。跳过。
- **Pangolin**：自托管 ZTNA/远程接入平台，非面向消费者的免费 VPN 服务。跳过。
- **Thunder VPN**（Signal Lab，Product Hunt 2026-12-01 重新上榜）：免费不限量、免注册的 Android 应用（1 亿+安装），但运营方不透明、无官网（signallab.org 仅为 iOS 版隐私政策链接；thundervpn.com 属另一实体 ThunderNetwork）、Play 数据安全页承认收集设备 ID 并与第三方共享广告数据、NDSS 2026 研究列入传输广告 ID 的追踪类应用、无独立审计、无 kill switch。列为周检候选（需周检决定是否以带警示条目入库）。
- **A VPN**（avpn.my.id）：仍为周检候选，无新证据。
- **Venture VPN / nf-vpn / EasyGuard VPN**：仍为周检候选，无新证据。

## 已入库、无实质变更

- **Firefox 内置 VPN**：Firefox 161 按站点自动开关规则已于 2026-11-30 记入 change_log；假日不限量（至 2027-01-31）进行中，无新变化。
- **Proton VPN Free**：2026-12-04 多份来源复述免费档（1 台设备、10 国随机、不限流量），无变化。
- **Betternet**：acciyo 2026-12 文章称“不再免费”，与官方支持页（2026-09-14 更新）及 2026-10/11 多份来源矛盾（免费档 500MB/天仍在），不采信；条目不变。
- **hide.me Premium Lite 3 个月免费**（heise Advent calendar 2026-12-04，限 3000 码）：限时赠送的付费档试用，非永久免费档变更。跳过。
- **CitadelVPN**：5 天试用页（5GB、2 台设备）与入库内容一致，无变化。
- **Cap VPN**：AlternativeTo 2026-12-03 页复述免费档，与昨日入库内容一致，无变化。
- **UnblockMeVPN**：Awesome Indie 标注 "Launched December 4, 2026" 为目录收录日期，非服务上线日；免费档与已入库内容一致，无变化。

## 关停核查

- **VPN Monster**：acciyo 文章称已停服，但该服务从未入库，且停服日期不明、证据为低质量 SEO 站；不记入 discontinued。
- **FREEDOME VPN**：分阶段停服进行中（Win/Mac 已于 2026-09-11 结束，Android/iOS 至 2027-03），未入库，无需记入。
- **Surfshark 免费 Public DNS**：2026-11-24 关停，非 VPN 免费档；不记入 discontinued（此前已记录）。
- Atlas VPN / ClearVPN / SurfEasy / Samsung Max / Google One VPN 仍在 discontinued，无变化。

## 同步

- YAML 已改动（56 → 58 条）：校验通过（build ok: 58 entries, 58 active, 8 residential）。
- Muse artifact 网页：同步快照已生成（58 条），artifact.edit 构建已完成并通过核对（页面 DATA 共 58 条，res:true 5 条、partial:true 3 条与数据库一致；removed 1 条、discontinued 6 条、last_full_review 2026-11-30 均一致；页首统计与本次同步段落已更新为 2026-12-06 / 58 家）。注：构建未重新发布到公开链接——muse.ai 旧链接已于 2026-12-02 作废、由 GitHub Pages 取代，故不重新分享；GitHub Pages 随本次推送自动更新。
- Git 仓库：sync.sh 已提交并推送（73d7080，“更新数据库：新增 VPNmine（永久免费、无限流量、无广告）与 VynVPN（免费 1GB/天、7 国全开）；订正 Planet VPN 免费档设备数与会话上限”，origin main；已核对远程 HEAD 与本地一致）。GitHub Pages https://kgd735.github.io/FreeV/ 随推送自动更新为 58 条。

## 周检候选（累计）

- EVPN、Touch VPN、BearVPN、ZapSplit VPN、XNX VPN、VPN Super Unlimited Proxy、VPN.lat、Happ - Proxy VPN、Proxiten、Shmel VPN、ZeroPing VPN、TipTop VPN、Aloha Browser、TrendVPN、Russian VPN / MEDVET VPN、USA VPN、TapTap VPN、ZenMate 免费扩展（已结案：2023 年停服并入 CyberGhost）、TeknoVPN、PandaVPN Lite、Free VPN by Free VPN .org、SuperVPN Free VPN Client、VpnHood! CONNECT、DXVPN、DVPN（Sentinel/NORSE Labs）、A VPN、RN Tunnel VPN、Vexon、Vixa VPN、Yes VPN、VibeVPN、Viva VPN、Thunder VPN、Lunari、ProxyArab VPN、Venture VPN、nf-vpn、EasyGuard VPN。
