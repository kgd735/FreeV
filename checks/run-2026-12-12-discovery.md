# 每日检索运行日志 — 2026-12-12

- 检索窗口：过去 24–48 小时（2026-12-10 ~ 2026-12-12）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、免费额度变更，中英文）+ Product Hunt / Nicheloom 新品 + 既有候选复核。

## 新增收录（1 条，67 → 68 条）

- **VpnHood! CONNECT**（vpnhood.com/free-vpn/，OmegaHood LLC）：长期免费档，2026-11-28 起列为周检候选，本次以官网当日核实证据补录（官网免费页与 FAQ 2026-12-12 抓取）。免费档：Android/Android TV 免费服务器，6 国（DE、FR、UK、PL、US、CA），不限量（无流量/速度/时长上限），无需账号、无需信用卡，广告资助（中国、俄罗斯等无广告投放国家不可用）；iOS/Apple TV/Windows/Linux 无免费服务器，须购买 Premium 码（Premium 15+ 国、5 台设备）。机房 IP（推定），无家宽 IP。全开源（客户端/服务器/引擎均在 GitHub），宣称服务器不记录访问站点、日志中 IP 以不可逆代码替代，经 Include Security 为 Open Technology Fund Red Team Lab 审计（官网 FAQ 未注审计日期）。来源：官网免费页、官网 FAQ、官网首页（均 2026-12-12 核实）。

## 候选但未收录

- **ANIKA VPN**（Product Hunt / Nicheloom 2026-12-10 上线）：付费制（$5.99/30 天，5 台设备），无免费档。不予收录。
- **Amnis**（Product Hunt 2026-12-11 上线）：AI 服务代理订阅，仅 7 天免费试用，无免费档。不予收录。
- **Hoody**：旧免费 SOCKS5 代理（Chrome 扩展，1MB/s，HK/NL/US 三地）证据停留在 2024-11；hoody.com 现已转型为 AI 云电脑服务（2026-12-03 前后更新），旧 VPN/代理产品无当前官网证据。不予收录。
- **NymVPN v2026.17**（2026-12-10 发布）：版本更新，无免费档（仅 7 天需卡试用）。不予收录。
- **v2hub**（v2hub.net）：免费 Android V2Ray 应用，宣称免费内置服务器、无账号、无日志，但无具名运营方，Premium 经 Telegram 机器人售卖，免费服务器国家/额度/日志政策无可核实细节，证据不足。列为周检候选。

## 已入库、无实质变更 / 误报排除

- **Firefox built-in VPN**：iOS 上线（2026-12-08，5GB/月、免账号）已记入；12 月 10 日多家报道无新变化，可选账号登录解锁更大额度仍未公布数字。
- **X-VPN Free**：后量子加密对免费/访客用户开放（2026-12-04/07 报道），属功能开放、免费额度无实质变更，未改条目。
- **Betternet**：acciyo「不再免费」文章（2026-12 更新）仍为唯一来源，无官网关停证据，不记 discontinued，继续观察。

## 关停核查

- 本窗口内未发现免费档关停/取消的确证消息（VPNArea 2024 年停服、Surfshark 免费公共 DNS 2026-11-24 关停均为旧闻/非 VPN 免费档）。

## 同步

- YAML 已改动（67 → 68 条）：校验通过（build ok: 68 entries, 68 active, 8 residential）。
- Git 仓库：sync.sh 已提交并推送（1352e79，“更新数据库：新增 VpnHood! CONNECT（免费6国、不限量、免账号，Android）”，origin main；已核对远程 HEAD 1352e7990300422648bf7f3825b84846b388bc19 与本地一致）。GitHub Pages https://kgd735.github.io/FreeV/ 随推送自动更新为 68 条。
- Muse artifact 网页：同步快照已生成（68 条），artifact.edit 已触发（slug: mian-fei-vpn-shu-ju-ku），构建结果待确认。
- artifact 构建完成并核对通过（页面 68 张卡片与 YAML entries 68 条一致，家宽确认 5 家·部分 3 家、停服 6 条、removed 1 条均与数据库一致；新增 VpnHood! CONNECT 卡片）。注：构建未重新发布到公开链接——muse.ai 旧链接已于 2026-12-02 作废、由 GitHub Pages 取代，故不重新分享；GitHub Pages 随推送自动更新。
