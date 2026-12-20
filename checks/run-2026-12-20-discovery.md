# 每日检索运行日志 — 2026-12-20

- 检索窗口：过去 24–48 小时（2026-12-18 ~ 2026-12-20）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、中文榜单、Product Hunt、家宽 IP + 墓碑复核）。
- 数据库现状：73 条 entries（72 active、1 uncertain、家宽 8 家）、removed 1 条、discontinued 6 条；本次新增 1 条（候选补录）。

## 新增收录

- **Bright VPN**（brightvpn.com，官网首页/FAQ 2026-12-20 实时核查，2026-12-20 入库）：12-19/20 免费 VPN 榜单中出现的库内缺失常设免费服务（非试用、无付费档）——官网未标流量上限（第三方 2026-12-13 更新称无流量/时长上限）、设备不限、宣称 150+ 国家、免注册/邮箱/信用卡；代价为强制共享用户自有住宅连接/IP，供 Bright Data 收集公开网页数据（价格、航班、评论等），后台服务停用即不能继续免费使用、完全停止须卸载。日志：自称不记录浏览活动/流量目的地/内容/DNS 查询，AppEsteem 认证（无日期），无独立无日志审计。IP 类型：出口类型官网未明（仅称优化代理服务器），residential_ip.has=unknown——用户须共享住宅 IP 不等于出口为家宽。协议 IKEv2（PC）/HTTPS（浏览器）/DNSCrypt+DoH；平台 Windows、macOS、Android、LG TV 及浏览器扩展（桌面端遥控）。来源：https://brightvpn.com/ 、https://brightvpn.com/faq（2026-12-20）、https://kotaku.com/download/bright-bpn（2026-12-13 更新）。

## 候选但未收录

- **AnonVPN（Chrome 扩展）**：免费 30 分钟/会话（邮箱验证 60 分钟）、可无限重连，v3.3.6 于 2026-12-15 更新；本窗口无新上线证据、运营方/日志信息薄弱，暂不收录，留待周检评估。来源：https://extensiondownloader.com/extension/pieoffaiheelaipjennepjbhnbdhcfck
- **AnboVPN**：10 GB 为注册试用（1 个月有效），非长期免费档，不收录。

## 已入库、无实质变更

- **Firefox built-in VPN / Proton / Windscribe / Privado / TunnelBear / Planet VPN**：2026-12-18~20 榜单与库内一致（Firefox iOS 5GB/月、桌面假日不限量至 2027-01-31；Proton 不限量 1 台；Windscribe/Privado 10GB/月；TunnelBear 2GB/月）。
- **ZoogVPN / AdGuard VPN**：2026-12-19/20 中文榜单与库内一致（10GB/月、3GB/月 2 台）；闪连 VPN 仅免费试用，不收录。
- **家宽 IP**：2026-12-15 住宅 IP 对比所列均为付费/代理（SOAX Sandbox 流量仍 $5/GB），无新增免费家宽 VPN。

## 墓碑 / 停服复核

- **Anomi VPN**（removed，2026-11-09）：Chrome Web Store 扩展仍为 v1.4（2025-07-19 更新），无晚于 removed_date 的恢复证据。按规则跳过，不重新加入。来源：https://chromewebstore.google.com/detail/anomi-vpn-free-residentia/agbklapacbpooaenpbmboiodiphfcjnh?hl=en
- 本窗口未发现免费档关停/取消的确证消息（F-Secure FREEDOME 停服为付费产品迁移、非免费档；ZenMate/Atlas 为 2023/2024 旧闻，已在 discontinued）。

## 同步

- YAML 已改动（72→73 条），校验 `node scripts/build.js` 通过（73 entries，72 active + 1 uncertain，8 residential），同步快照已生成（73 条）。
- Muse artifact 网页（mian-fei-vpn-shu-ju-ku）：artifact.edit 构建成功（73 卡，与 YAML 一一对应；公开链接仍为旧版，未重新发布，由 GitHub Pages 取代）。
- Git：sync.sh 已推送（9970348，远程 HEAD 核对一致），GitHub Pages 自动更新。
