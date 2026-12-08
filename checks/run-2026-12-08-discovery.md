# 每日检索运行日志 — 2026-12-08

- 检索窗口：过去 24–48 小时（2026-12-06 ~ 2026-12-08）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、免费额度变更）+ Product Hunt / Nicheloom 新品 + 既有候选复核。

## 新增收录（3 条，59 → 62 条）

- **A VPN**（avpn.my.id）：永久免费档，不限流量/带宽，标准中继 UK/DE/US（伦敦、法兰克福、达拉斯在线，纽约属 PRO），sing-box + TLS 1.3 Reality/VLESS 抗 DPI，1 台设备，强制 Google 登录（6 位 Quick PIN 绑设备），免费档含赞助广告；专用住宅 IP（73 国）为付费附加功能，免费档为机房 IP。官网称严格无日志（100% RAM-only 中继），无独立审计；官网未找到独立隐私政策页，运营方身份/管辖地未披露。来源：官网（2026-12-08 抓取）、Product Hunt（2026-11-26 上线，2026-12-02 更新）。此前为周检候选，本次以官网证据入库。
- **VPN Super Unlimited Proxy**（vpnsuper.com，VPN Super Inc）：永久免费档，不限流量/带宽/时长，25+ 免费节点（含 10+ 美国城市；iOS 40+），免注册、无需信用卡，OpenVPN/IKEv2/V2Ray/Super 协议，免费限 1 台设备、广告支持；官网称严格无活动日志，美国运营；无独立审计；自称 10 亿+ 下载。来源：官网（2026-12-08 抓取）、Google Play 列表（v2.36.0，2026-12-04）、itechguides（事实核查 2026-09-22）。此前为周检候选，本次入库。
- **AIVPN**（aivpn.space，SYNTERA GROUP LTD，英格兰及威尔士注册，公司号 17412945）：永久免费档，每天 120 分钟（按时长计，无流量上限；看流媒体也计入免费分钟），免账号（自动生成访客账号）；免费档国家数未公开（官网网络自称 167+ 地点，与另一处 225+ 地点口径冲突）；隐私政策（2026-12 更新）称不记录网站/DNS/流量，收集 IP + 大致位置、连接地点/协议/应用版本；托管 AWS（德国），不卖数据、不做广告画像；无独立审计；协议未公开（自称后量子加密 + 隐藏服务器混淆）。来源：官网 About/各地页面 + 隐私政策（2026-12-08 抓取）。新发现服务，本次入库。

## 候选但未收录

- **Thunder VPN - Proxy Unlimited**（iOS，INITIO TECH MEDIA PRIVATE LIMITED，Product Hunt 2026-12-01）：App Store 称免费不限量、免注册、无时长限制（v1.0.10，2026-11-10），含内购（周 $2.99 / 月 $7.99 / 年 $49.99）；无官网、无隐私政策、无协议/国家数可查，且与 Signal Lab 的同名 Thunder VPN（Android）撞名。证据不足，继续列为周检候选。
- **Atom VPN**（Android，com.apppulse.atomvpn 等多个同名应用）：仅 acciyo AI 生成文章与 Play 列表称免费，无官网、无可核实的隐私政策/运营方，同名应用多家。证据不足，列为周检候选。
- **Atomic VPN**（atomicvpn.io）：官网明确“无免费档”（下载免费，连接需付费 $1.99/月起）。跳过。
- **Turbo VPN Proxy Rápido**（Product Hunt 2026-12-02）：与已入库 Turbo VPN Free 为同一服务的不同语言上架。跳过。
- **Megamesh.sh**（Product Hunt 2026-11-12）：自托管 WireGuard 部署工具，非 VPN 服务。跳过。
- **Netfox 0.60.0**（Product Hunt 2026-12-01，2026-12-06 更新）：VPN 掉线监控工具，非 VPN 服务。跳过。
- **ProxVN**（Product Hunt 2026-12-01）：ngrok 替代品（本地端口暴露），非 VPN 服务。跳过。
- **VPN Peek**：菜单栏 VPN 状态检测工具，非 VPN 服务。跳过。
- **Pangolin**：自托管身份型 VPN/远程接入平台，非面向用户的免费 VPN 服务。跳过。
- **CarrierPigeonVPN / PortalsVPN**：此前已排除（无永久免费档），无新证据。

## 已入库、无实质变更

- **Proton / Windscribe / PrivadoVPN / Hotspot Shield / TunnelBear**：LockLore 2026-12-07 指南逐项核对官方免费页，口径与库中一致，无变化。
- **Planet VPN**：ip-trackers 2026-12-02 评测确认免费档 5 国 6 地、免注册、不限量、广告支持、手机端单次 2 小时、含 kill switch，与库中一致，无变化。
- **Avira Phantom VPN Free**：reviewedbypro 2026-11-13 确认 500 MB/月（注册 1 GB）、仅最近节点，与库中一致。
- **Amnezia Free**：geekchamp 2026-09-22 口径（免费、8 Mbps）与库中一致。
- **hide.me Premium Lite 3 个月免费**（heise Advent calendar 2026-12-04，限 3000 码）：限时赠送的付费档试用，非永久免费档变更。跳过（与 2026-12-07 结论一致）。
- **X-VPN 免费档后量子加密**：已于 2026-12-07 记入，无新变化。
- **Firefox 内置 VPN**：假日不限量（至 2027-01-31）进行中，无新变化。

## 关停核查

- 本窗口内未发现免费档关停/取消的确证消息；LockLore 2026-12-07 指南再次确认 Atlas VPN 已于 2024-04-24 停服（已在 discontinued 中）。

## 同步

- YAML 已改动（59 → 62 条）：校验通过（build ok: 62 entries, 62 active, 8 residential）。
- Muse artifact 网页：同步快照已生成（62 条），artifact.edit 构建已完成并通过核对（页面 DATA 共 62 条，res:true 5 条、partial:true 3 条与数据库一致；新增 A VPN / VPN Super / AIVPN 三张卡片在列表末尾，停服 6 条、removed 1 条、last_full_review 2026-12-07 均一致；另修复手机宽度下长名称卡片徽章行溢出）。注：构建未重新发布到公开链接——muse.ai 旧链接已于 2026-12-02 作废、由 GitHub Pages 取代，故不重新分享；GitHub Pages 随本次推送自动更新。
- Git 仓库：sync.sh 已提交并推送（7a4c4ab，“更新数据库：新增 A VPN（免费不限量、TLS 1.3 隐身、Google 登录）、VPN Super Unlimited Proxy（免费不限量、25+ 免费节点、免注册）、AIVPN（免费每天 120 分钟、免账号）”，origin main；已核对远程 HEAD 7a4c4ab8544afb401dd69cd209c51f6e293f8a44 与本地一致）。GitHub Pages https://kgd735.github.io/FreeV/ 随推送自动更新为 62 条。

## 周检候选（累计）

- EVPN、Touch VPN、BearVPN、ZapSplit VPN、XNX VPN、VPN Super Unlimited Proxy（已入库，2026-12-08）、VPN.lat、Happ - Proxy VPN、Proxiten、Shmel VPN、ZeroPing VPN、TipTop VPN、Aloha Browser、TrendVPN、Russian VPN / MEDVET VPN、USA VPN、TapTap VPN、ZenMate 免费扩展（已结案：2023 年停服并入 CyberGhost）、TeknoVPN、PandaVPN Lite、Free VPN by Free VPN .org、SuperVPN Free VPN Client、VpnHood! CONNECT、DXVPN、DVPN（Sentinel/NORSE Labs）、A VPN（已入库，2026-12-08）、RN Tunnel VPN、Vexon、Vixa VPN、Yes VPN、VibeVPN、Viva VPN、Thunder VPN（iOS 版 INITIO，证据不足，2026-12-08）、Lunari、ProxyArab VPN、Venture VPN（已入库，2026-12-07）、nf-vpn、EasyGuard VPN、AIVPN（已入库，2026-12-08）、Atom VPN（证据不足，2026-12-08）。
