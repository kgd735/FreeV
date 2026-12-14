# 每周复核运行日志 — 2026-12-14

- 官网可达性检查：`node scripts/check-urls.js --output checks`，报告 `checks/check-20261214-0149.json`；68 条中 64 条 200，4 条失败。
- 失败条目核实（均未达到删除条件，全部保留）：
  - Speedify（403）：反爬；官方博客 2026-12-10~12 确认免费账号 5 GB/月、无需卡（Win/macOS/iOS/Android）。注册口径订正为需免费账号。
  - A VPN（403）：反爬；搜索索引 1 天前抓取官网仍 Free Forever、不限量、1 台、Google 登录。补注 Chrome 扩展宣称免登录。
  - StarVPN（fetch failed）：v2.49 于 2026-12-07 发布，仍 100 GB/月免注册；补记免费档须加入 network sharing 计划、仅 OpenVPN，注册版 Free VPN+ 2 GB/天。
  - VPN Gate（fetch failed）：本机网络问题；客户端插件 2026.12.13 发布，在列志愿中继约 4,213 台，服务正常。
- 全量核实：68 条分四组并行核对官网定价/免费页与近期搜索，无一家确认取消免费档；删除无（无条目同时满足官网不可达 + 90 天内无免费档可信证据）；新增无（v2hub 官网已明文 Free forever，但免费国家/额度/设备/运营商仍未公开，继续观察不入库）。
- 实质变化/订正（已写入 YAML change_log）：
  - UnblockMe VPN：免费档现洛杉矶单点 1 小时/天、无需账号（官网 2026-12-12/14）。
  - XXLink：地区 6→5，Dublin 移除。PryVPN：6 国 7 地点（AU 不在名单），每账号最多 5 台。VPN Pro 89：12 国 26 节点（2026-12-13 目录）。HotaruNet v2.3.48、220+ 节点。SparkProxy 官网称 100+ 国家（不限量/不限设备未证实）。Berry VPN 覆盖 58 国。
  - Vessel：无邮箱申请邀请/取号入口；最多 3 设备，超额降速约 2 Mbps。Teal VPN：iOS 已上架，15 地点。
  - Betternet：未取消免费档（acciyo 传闻无官方依据）；额度以官方帮助中心 500 MB/天、US 为主，App Store 仍标不限量，口径冲突已标注。
  - 设备数订正：X-VPN、Planet VPN、Riseup VPN 改不限；PrivadoVPN 官网自相矛盾已标注；Ninja VPN 官网称不限量/不限设备（App 内未证实）；CasperVPN 条款要求建账号。
  - Lantern：512 MB/天无官网依据，降级为「每日额度（官网未公布）」。Psiphon 免费版不能自选地区。VPNBook 6 国含波兰，WireGuard 48 小时 vs 7 天冲突未解。AI VPN 实际服务器 9 国（官网博客）vs 167+ locations 宣称。
  - Calyx VPN：运行状态存疑（provider API 404、有源称 2026-01 消失未证实），status 改 uncertain，待实测，未删除。
- YAML 变更：last_full_review 2026-12-07 → 2026-12-14；全部 68 条 last_verified → 2026-12-14；上述条目字段与 change_log 更新。
- 校验：`node scripts/build.js` 通过（68 entries，67 active + 1 uncertain，8 residential）。
- 同步：git 已推送（3968e04，远程 HEAD 核对一致，GitHub Pages 自动更新）；artifact 页面已同步构建成功（68 卡，67 确认 + Calyx uncertain，家宽 5+3，停服 6、removed 1），未重新发布公开链接（muse.ai 旧链接已作废，由 GitHub Pages 取代）。
