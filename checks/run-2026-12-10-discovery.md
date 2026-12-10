# 每日检索运行日志 — 2026-12-10

- 检索窗口：过去 24–48 小时（2026-12-08 ~ 2026-12-10）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、免费额度变更，中英文）+ Product Hunt / Nicheloom 新品 + 既有候选复核。

## 新增收录（2 条，63 → 65 条）

- **Krot VPN**（krot.work，Ismo Solutions，乌兹别克斯坦）：新服务，Product Hunt 2026-12-08 上线。永久免费档：看短广告连接，当天首个会话 2 小时、之后 1 小时/广告（可随时加时），无流量上限声明，免费自动选最快服务器（国家数未披露，选服为 Premium），1 台手机，免账号免注册、无需信用卡；自研伪装隧道（流量形似普通 HTTPS，免费含备用路由）；机房 IP（推定），无家宽 IP。隐私政策（2026-12）：不记录网站/DNS/IP/连接时间，存设备公钥、邀请/Premium 记录、哈希 Android ID（试用防滥用）、匿名应用统计（14 天），免费档含 AdMob/Yandex 广告；无独立审计。仅 Android 8+（iPhone/Android TV/Windows 即将推出）。来源：官网首页/定价/隐私页（2026-12-10 抓取）、Nicheloom（2026-12-08 上线记录）。
- **SingLinkVPN**（singlinkvpn.com）：长期免费档，本次以官网新证据入库（免费档实测页 2026-12-09 发布、隐私 FAQ 2026-12-08 更新；此前为候选，自 2026-11-06 起跟踪）。免费档：移动设备 200 MB/天/台、桌面 500 MB/天/台（每台独立额度、每日 00:00 重置，活动期最高 1 GB/天），设备数不限，10 个免费国家（Beta 协议节点、系统随机分配），需账号（虚拟邮箱、无需验证、无需真实邮箱），无需信用卡、无广告；机房 IP（推定），无家宽 IP。零日志声明（隐私政策 2026-11-13 生效）：不创建浏览/DNS/源 IP/连接记录，存虚拟邮箱+订单状态+设备标识（实时安全/额度用途、称不落日志），崩溃报告默认开、7 天内删；官网发布第三方无日志审计（2026-07，VPNTestor/Openscore，100/100，只读范围）；运营方 SingLink Corporation（BVI），应用/计费为 SingLink LLC（美国）。平台：iOS/iPadOS、Android、Windows、macOS、Linux、Apple TV。来源：官网免费档 FAQ、免费档实测页（2026-12-09）、隐私 FAQ（2026-12-08 更新）、隐私政策、freevpn2026 评测（指出商店数据安全标签与政策仍有未解释之处）。

## 候选但未收录

- **91VPN**（iOS，GIGADGETS INC，Product Hunt 2026-12-05）：以自带服务器的 V2Ray/VLESS 客户端为主，另称有一键自有服务器；免费时长/节点/日志政策无官网可核实（隐私页为第三方托管），证据不足，列为周检候选。
- **Touch VPN / Browsec**：长期免费档，2026-12-08 无限量免费 VPN 盘点再次列出，但本窗口无新上线/变更事件，继续列为周检候选（与此前结论一致）。
- **HotaruNet v2.3.48**（2026-12-09 发布）：已入库服务的版本更新，免费档无实质变更。跳过。
- **Cap VPN**：已入库，AlternativeTo 页面 2026-12-09 更新无免费档变更。跳过。

## 已入库、无实质变更 / 误报排除

- **Firefox built-in VPN**：iOS 上线（2026-12-08）已于昨日记入，今日多家报道（How-To Geek 等 2026-12-09）无新变化。
- **Betternet**：acciyo「不再免费」文章仍为唯一来源，无官网关停证据（昨日已核），不记 discontinued，继续观察。
- **X-VPN 免费档后量子加密**：已记入，无新变化。
- **hide.me Premium Lite 3 个月免费**：限时赠送，非永久免费档变更。跳过。

## 关停核查

- 本窗口内未发现免费档关停/取消的确证消息（Atlas/ZenMate 均为旧闻，已在 discontinued/已结案；Surfshark 免费公共 DNS 2026-11-24 关停非 VPN 免费档）。

## 同步

- YAML 已改动（63 → 65 条）：校验通过（build ok: 65 entries, 65 active, 8 residential）。
- Muse artifact 网页与 Git 仓库同步结果见下方补充。
- Muse artifact 网页：同步快照已生成（65 条），artifact.edit 构建完成并核对通过（页面 DATA 65 张、末尾 AdGuard/Krot/SingLinkVPN 卡片、家宽确认 5 家·部分 3 家、停服 6 条、removed 1 条均与数据库一致）。注：构建未重新发布到公开链接——muse.ai 旧链接已于 2026-12-02 作废、由 GitHub Pages 取代，故不重新分享；GitHub Pages 随推送自动更新。
- Git 仓库：sync.sh 已提交并推送（b5c2019，“更新数据库：新增 Krot VPN（免费看广告、2小时首会话、免账号）、SingLinkVPN（免费200/500MB每天每台、10国、无限设备）”，origin main；已核对远程 HEAD b5c2019e5d85e135d84e0f912a563aa944aeffad 与本地一致）。GitHub Pages https://kgd735.github.io/FreeV/ 随推送自动更新为 65 条。
