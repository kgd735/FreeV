# 每日检索运行日志 — 2026-12-11

- 检索窗口：过去 24–48 小时（2026-12-09 ~ 2026-12-11）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、免费额度变更，中英文）+ Product Hunt / Nicheloom 新品 + 既有候选复核。

## 新增收录（2 条，65 → 67 条）

- **Internxt VPN**（internxt.com/vpn，西班牙 Internxt）：长期免费档，本次以官网新证据入库（帮助中心 2026-12-08 更新；Chrome Web Store v1.5.1，2026-11-30 扫描；服务 2024-06 上线，经 Product Hunt 12 月隐私榜单浮现）。免费档：1 国（法国），不限量（无会话/速度/流量上限），Chrome 扩展（Chromium 浏览器、Windows/macOS 桌面），需免费 Internxt 账号（邮箱），无需信用卡；机房 IP（推定），无家宽 IP。零知识架构、开源客户端、无日志声明，独立安全审计进行中、尚未发布；西班牙管辖（EU/GDPR）。来源：官网 VPN 页（2026-12-11 抓取）、帮助中心（2026-12-08 更新）、Chrome Web Store、Internxt 官方博客评测。
- **VeePN Free**（veepn.com/free-vpn/windows/，巴拿马 VeePN Corp.）：免费档经官网确认（Microsoft Store 上架）。免费档：Windows 应用 6 个免费国家（FR、US、NL、RU、SG、UK，据 2026-10 客服回复）、不限量、无会话计时、无需账号、无需信用卡；Chrome 扩展同样 6 国免费；Android/iOS 免费模式受限（1 国、会话最长 2 小时）；机房 IP（推定），无家宽 IP。无日志声明（巴拿马管辖），免费档无需注册故不收集邮箱；未见独立审计。注：个别第三方比价页称免费档限速 2 Mbps/5 国，与官网 Windows 页“不限量、6 国”说法冲突，已在 change_log 注明。来源：官网免费页、Microsoft Store、bessy.my 评测（2026-10-27 更新）。

## 候选但未收录

- **Thunder VPN**（Signal Lab / Secure Signal Inc.，1 亿+ 安装）：免费不限量、无需注册属实，但不予收录——运营方匿名、无日志声明被自家 ToS/隐私政策证伪（记录 ISP、设备、连接时间、日流量并共享给第三方分析）、NDSS 2026 同行评审研究确认其传输 Google Advertising ID、SSL 隧道且无 kill switch、无独立审计；且官网域名 thunder.free-signal.com 已无法访问（vpncomparison 2026-12-10 核查标注“site domain gone”），品牌还与 2025 年被苹果下架的 Qihoo 360 关联同名应用撞名。证据见 vpncomparison.org 2026-11-17 事实核查页。日后若官网恢复且日志问题有独立审计，可重议。
- **India VPN – Fast & Secure**（FastVPN，Product Hunt 2026-12-07）：无具名运营方、无可核实的隐私政策/审计，免费档细节（国家数、额度、日志）无官网可核，证据不足。列为周检候选。
- **91VPN**（iOS，GIGADGETS INC，Product Hunt 2026-12-05）：仍无官网可核实的免费时长/节点/日志政策，证据不足，继续列为周检候选。
- **Bridge-app**（m4hdisa/Bridge-app，GitHub，2026-12-07）：免费开源客户端，聚合 Cloudflare WARP 免费档（12 国）与 Firefox 内置 VPN（33 国），另附 V2Ray/Xray 自备节点客户端；本身无自有服务器网络，两项底层免费服务均已入库，属重复收录，不予新增。
- **TUKTUKVPN**（泰国，2026-12-02 上线）：付费制，连接须订阅（$9.99/月起），无免费档、无免费试用。不予收录。
- **Netfox 0.60.0 / Megamesh.sh**：前者为 macOS VPN 监控工具、后者为自托管 WireGuard 部署脚本，均非带免费档的 VPN 服务。不予收录。

## 已入库、无实质变更 / 误报排除

- **Firefox built-in VPN**：iOS 上线（2026-12-08）已记入；12 月 9–10 日多家报道无新变化。另有消息称未来数月将推出可选账号登录以解锁更大月额度，尚未公布数字，继续观察。
- **Betternet**：acciyo「不再免费」文章（2026-12 更新）仍为唯一来源，无官网关停证据，不记 discontinued，继续观察。
- **HotaruNet v2.3.48**（2026-12-09 发布）：已入库服务的版本更新，免费档无实质变更。跳过。
- **TunnelBear**：免费档自动选服（2025-12 起）已记入；SafetyDetectives 2026-11-27 更新提及的“免费档不再手动选服/无分流”与库内记录一致，无新变更。
- **Cap VPN / A VPN**：已入库，Product Hunt 页面 2026-12-09 更新无免费档变更。跳过。

## 关停核查

- 本窗口内未发现免费档关停/取消的确证消息（Atlas/ZenMate 均为旧闻，已在 discontinued/已结案；Surfshark 免费公共 DNS 2026-11-24 关停非 VPN 免费档）。

## 同步

- YAML 已改动（65 → 67 条）：校验通过（build ok: 67 entries, 67 active, 8 residential）。
- Git 仓库：sync.sh 已提交并推送（a2e7975，“更新数据库：新增 Internxt VPN（免费1国法国、不限量、Chrome扩展）、VeePN Free（免费6国、不限量、免账号）”，origin main；已核对远程 HEAD a2e797592f39aac2ce5b8db7906b57defc450f85 与本地一致）。GitHub Pages https://kgd735.github.io/FreeV/ 随推送自动更新为 67 条。
- Muse artifact 网页：同步快照已生成（67 条），artifact.edit 构建完成并核对通过（页面 DATA 67 张与 YAML entries 67 条一致，家宽确认 5 家·部分 3 家、停服 6 条、removed 1 条均与数据库一致；新增 Internxt VPN 与 VeePN Free 两张卡片）。注：构建未重新发布到公开链接——muse.ai 旧链接已于 2026-12-02 作废、由 GitHub Pages 取代，故不重新分享；GitHub Pages 随推送自动更新。
