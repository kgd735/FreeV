# 每日检索运行日志 — 2026-12-09

- 检索窗口：过去 24–48 小时（2026-12-07 ~ 2026-12-09）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、免费额度变更，中英文）+ Product Hunt / Nicheloom 新品 + 既有候选复核。

## 新增收录（1 条，62 → 63 条）

- **AdGuard VPN Free**（adguard-vpn.com）：永久免费档，3 GB/月（超额降速、部分服务器锁定、免费档不支持流媒体），10 个免费地点，2 台设备同时在线，需 AdGuard 账号（邮箱）、无需信用卡；自研 TrustTunnel 协议（2026-01 开源，Apache 2.0）；机房 IP，无家宽 IP。官网称不记录活动/连接日志，隐私政策（2024-12-23 更新）称保存每账户字节数约 90 天以执行免费额度，账号数据存自有法兰克福数据中心；无独立无日志审计；运营方 Adguard Software Limited（塞浦路斯，2009 年创于莫斯科）。来源：官网免费页（2026-12-09 抓取）、vpnscorecard。此前为周检候选（2026-11-24 起），本次以官网证据入库；2026-12-08 中文免费档对比亦列其 3GB/2 台口径一致。

## 已入库条目实质变更（1 条）

- **Firefox built-in VPN**：2026-12-08 起向 iOS/iPadOS 渐进推送（支持地区），免费 5 GB/月、免账号免登录（与桌面/Android 需 Mozilla 账号不同），额度每月重置、与桌面额度分开；未来数月计划可选登录换更高额度（是否达 50GB 未确认）；开启时因 WebKit 限制阻断 WebRTC/WebTransport/DNS 预取/跨站 passkey。桌面假日不限量至 2027-01-31 不变。来源：9to5Mac（2026-12-08）、MacRumors（2026-12-08）。已更新 data_cap/devices/signup/platforms/change_log/sources，last_verified 2026-12-09。

## 候选但未收录

- **India VPN – Fast & Secure**（Product Hunt 2026-12-07，1 upvote）：无官网/运营方/隐私政策可核实，同名应用众多。证据不足，列为周检候选。
- **Bridge-app / foxhole-vpn / 8vpn**：均为借用 Cloudflare WARP / Firefox 内置 VPN / Psiphon / Tor 的第三方客户端，自身不运营服务器，非 VPN 服务。跳过。
- **v4freedom**（Play，2026-12-06 更新）：Xray/sing-box 客户端 + 免费服务器，免费档细节/运营方/日志政策未核实。列为周检候选。
- **TheBinary VPN / Safe Net Lite**：看广告换 1 小时免费时长，Play 列表外无官网证据。证据不足，列为周检候选。
- **NymVPN free pass**：活动赠送的免费通行码，非永久免费档。跳过。
- **SWEEPR VPN**（Product Hunt 2026-11-15）：付费订阅 + 免费 Wi-Fi 扫描工具，无免费 VPN 档证据。跳过。

## 已入库、无实质变更 / 误报排除

- **Betternet**：acciyo 2026-12 文章称「不再免费」，但同站其他文章及 ToolGPA（2026-11-12 核官网）、Wizcase 均确认免费档仍在（广告支持、免注册）；无官网关停证据，不记 discontinued，继续观察。
- **X-VPN 免费档后量子加密**：已于 2026-12-07 记入，12-07 TechRadar/WindowsForum 报道无新变化。
- **ZoogVPN / Proton VPN**：2026-12-08 中文对比口径（10GB/5 地区/1 台；不限量/1 台）与库中一致。

## 关停核查

- 本窗口内未发现免费档关停/取消的确证消息（Atlas/ZenMate 均为旧闻，已在 discontinued/已结案）。

## 同步

- YAML 已改动（62 → 63 条）：校验通过（build ok: 63 entries, 63 active, 8 residential）。
- Muse artifact 网页与 Git 仓库同步结果见下方补充。
- Muse artifact 网页：同步快照已生成（63 条），artifact.edit 构建完成并核对通过（页面 DATA 63 张、末尾 AdGuard 卡片、Firefox iOS 更新、res:true 5 / partial:true 3、停服 6 条、removed 1 条均与数据库一致）。注：构建未重新发布到公开链接——muse.ai 旧链接已于 2026-12-02 作废、由 GitHub Pages 取代，故不重新分享；GitHub Pages 随推送自动更新。
- Git 仓库：sync.sh 已提交并推送（1e6649f，“更新数据库：新增 AdGuard VPN Free（3GB/月、10地点、2设备）；Firefox 内置 VPN 上线 iOS（5GB/月、免账号）”，origin main；已核对远程 HEAD 1e6649fda86e58b2f10d9a62a15b1386d0f65997 与本地一致）。GitHub Pages https://kgd735.github.io/FreeV/ 随推送自动更新为 63 条。
