# 每日检索运行日志 — 2026-12-18

- 检索窗口：过去 24–48 小时（2026-12-16 ~ 2026-12-18）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、中文榜单、Product Hunt、家宽 IP + 墓碑复核）。
- 数据库现状：71 条 entries（70 active、1 uncertain、家宽 8 家）、removed 1 条、discontinued 6 条；本次新增 1 条。

## 新增收录

- **VPN.free**（vpn.free，官网博客 2026-12-17、隐私声明 2026-12-15 更新、2026-12-18 抓取核实）：长期免费档为浏览器单标签页网页代理（非设备级 VPN 应用），不限时、免注册/免邮箱/免信用卡、广告支持，免费可选少数服务器地点 + Auto（确切国家数未公开）；Premium $3.99/月或 $24.90/年（加密货币）去广告并解锁全部地点。重要风险标注：TLS 在其服务器终止、页面内容在其服务器可读，运营方明确警告勿用于银行等敏感用途；非零日志——记录访问地址、用户网络地址与设备/浏览器信息（滚动删除、期限未明），含访客/会话 cookie 与第三方广告（ExoClick/Google Ads）；运营方 cloudinfrastack, s.r.o.（布拉格，捷克），无独立审计。IP 类型：无家宽/P2P 功能，推定机房 IP（residential_ip.has=false）。来源：https://vpn.free/blog/free-vpn-no-sign-up 、https://vpn.free/blog/free-web-proxy 、https://vpn.free/blog/how-a-browser-vpn-works 、https://vpn.free/privacy（2026-12-15/17）。

## 已入库、无实质变更

- **Firefox built-in VPN**：12-16/17 报道仍为 12-08 iOS 上线（5GB/月免账号）与桌面/Android 假日不限量至 2027-01-31（50GB 上限 2027-02-01 00:00 UTC 恢复），已记入，无新变化。
- **Turbo VPN**：2026-12-15/16 圣诞促销与 Mac 功能更新，免费档无实质变更。
- **ZoogVPN / AdGuard VPN / Proton / Windscribe**：2026-12-16 中文榜单与库内一致；闪连 VPN 仅免费试用，不收录。
- **家宽 IP**：2026-12-15 住宅 IP 对比所列均为付费/代理（SOAX Sandbox 流量仍 $5/GB），无新增免费家宽 VPN。

## 墓碑 / 停服复核

- **Anomi VPN**（removed，2026-11-09）：Chrome Web Store 扩展仍为 v1.4（2025-07-19 更新），无晚于 removed_date 的恢复证据。按规则跳过，不重新加入。来源：https://chromewebstore.google.com/detail/anomi-vpn-free-residentia/agbklapacbpooaenpbmboiodiphfcjnh?hl=en
- 本窗口未发现免费档关停/取消的确证消息（F-Secure FREEDOME 停服为付费产品迁移、非免费档）。

## 同步

- YAML 已改动（70→71 条），校验 `node scripts/build.js` 通过（71 entries，70 active + 1 uncertain，8 residential），同步快照已生成（71 条）。
- Muse artifact 网页（mian-fei-vpn-shu-ju-ku）：artifact.edit 构建成功（71 卡，与 YAML 一一对应；公开链接仍为旧版，未重新发布，由 GitHub Pages 取代）。
- Git：sync.sh 已推送（9b76a13，远程 HEAD 核对一致），GitHub Pages 自动更新。
