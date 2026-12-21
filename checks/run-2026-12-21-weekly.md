# 每周复核运行日志 — 2026-12-21

- 官网可达性检查：`node scripts/check-urls.js --output checks`，报告 `checks/check-20261221-0149.json`；73 条中 70 条 200，3 条失败。
- 失败条目核实（均未达到删除条件，全部保留）：
  - Speedify（403）：反爬；官网页 2026-12-19 更新仍确认免费账号 5 GB/月、无卡。国家口径订正为免费较小服务器集合、付费 50+ 地点。
  - StarVPN（fetch failed）：Play 2026-12-04 更新、v2.49 于 2026-12-07 发布，商店描述仍 guest 100 GB/月免注册无卡，近 90 天免费档证据成立。
  - VPN Gate（fetch failed）：本机网络问题；官网实测可达，在列志愿中继 3,485 台，客户端插件 2026.12.20。
- 全量核实：73 条分四组并行核对官网定价/免费页与近期搜索，无一家确认取消或降级免费档（12-14 后）；删除无（无条目同时满足官网不可达/官方停服 + 90 天内无免费档可信证据）；新增无（本次为复核，未做发现检索）。
- 实质变化/订正（已写入 YAML change_log，共 32 条）：
  - UnblockMe VPN：免费由洛杉矶单点扩至官网所称全部服务器/地点 1 小时/天；确切地点数官网各页不一致，App Store 仍写仅洛杉矶。
  - Planet VPN：免费新增日本，7 地点 6 国。VPN Pro 89：15 国 48 节点。Berry VPN：覆盖 58→70 国。EonVPN：9 国（新增 IT/ES/HK，NL/SG 不在名单）。Teal VPN：新增 Chrome 扩展（Amsterdam，500 MB/天与 App 共享）。Cap VPN：新增 Chrome/Edge 扩展。A VPN：Android 8–16、扩展加 Firefox。Krot VPN：Android TV/Windows 已随 Premium 提供。
  - 设备数订正：Psiphon、UltraSurf、VeePN（Windows 版）改不限；Cloudflare WARP 免费上限无官方依据；PrivadoVPN 冲突已解（1 同时连接 + 不限安装）。
  - 口径订正：TunnelBear bonus 已取消（2 GB/月）；Hola 需免费账号；UltraSurf 已有付费订阅；Avast 从 40 个免费地点选至多 3 个；Firefox 可用地区 200+、可手动选路由仅 6 个；Internxt 付费分档（Essential 仅法国/Premium 3 国/Ultimate 5 国）；CitadelVPN 邮箱可选；VPNBook WireGuard 7 天冲突已解；PopVPN Premium 61 国。
  - 降级/存疑标注：Tuxler 官网不再承诺不限带宽/10 次换地/国家数；SparkProxy 不限量/不限设备降为未披露；Urban VPN 国家数官网自相矛盾（90+/82/350+）；VpnHood 官网与 Samsung 商店口径冲突（是否广告续时）；VPN Super、AdGuard 全网/付费地点数口径冲突；VynVPN 本周无 12-14 后新来源（定价页抓取 12-09），未独立证实无变化。
  - Calyx VPN：仍存疑维持 uncertain（官网仍宣传、未宣布停服；无近 90 天可连接独立证据），未删除。
- YAML 变更：last_full_review 2026-12-14 → 2026-12-21；全部 73 条 last_verified → 2026-12-21；上述 32 条字段与 change_log 更新。
- 校验：`node scripts/build.js` 通过（73 entries，72 active + 1 uncertain，8 residential）。
- 同步：见下方追加记录。
- 同步完成：git 已推送（5fd1166，远程 HEAD 核对一致，GitHub Pages 自动更新）；artifact 页面已同步构建成功（73 卡，72 确认 + Calyx uncertain，家宽 5+3，停服 6、removed 1），未重新发布公开链接（muse.ai 旧链接已作废，由 GitHub Pages 取代）。
