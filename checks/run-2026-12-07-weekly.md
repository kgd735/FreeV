# 每周复核运行日志 — 2026-12-07

- 官网可达性检查：`node scripts/check-urls.js --output checks`，报告 `checks/check-20261207-0149.json`；58 条中 55 条 200，3 条失败。
- 失败条目核实（均未达到删除条件，全部保留）：
  - Speedify（403）：反爬；官方博客 2026-11-26 多篇更新确认免费档 5 GB/月仍在（Win/macOS/iOS/Android；Linux 需付费档）。已记入 change_log。
  - StarVPN（fetch failed）：官网直连失败；Play 镜像显示 com.starvpn v2.47 于 2026-11-26 发布，仍称 "100% free for life"、100 GB/月免注册（apkturbo、uptodown）；acciyo 2026-12 评测确认免费档为机房 IP（住宅 IP 属付费档），与现有标注一致。已记入 change_log。
  - VPN Gate（fetch failed）：本机网络问题；镜像站列表 2026-12-06 23:09 UTC 更新，客户端新版 v2026.12.07 发布（filehorse），服务正常。已记入 change_log。
- 其他抽查核实（免费档无变化）：
  - Proton VPN Free：不限量、1 台设备、10 国随机、无卡（多家评测 2026-12-01/04 核对官方定价页确认）。
  - Windscribe Free：确认邮箱 10 GB/月、未确认 2 GB/月，10 国、设备不限（多家评测 2026-12-02/05 核对官方页确认）。
  - Firefox 内置 VPN：假期限流确认进行中（至 2027-01-31）；Firefox 161（2026-11-24）按站点自动开关 VPN 规则已上线。
  - PrivadoVPN Free：technify.blog 2026-12-05 核对官方页，10 GB/月上限不变。
- 删除：无（无条目同时满足官网不可达 + 90 天内无免费档可信证据）。
- 新增：无（本次为复核任务；12-04 至 12-06 每日检索新增的 CitadelVPN、Cap VPN、VPNmine、VynVPN 已在库中）。
- YAML 变更：last_full_review 2026-11-30 → 2026-12-07；全部 58 条 last_verified → 2026-12-07；上述 6 条 change_log 更新（protonvpn 新增 change_log 字段）。
- 校验：`node scripts/build.js` 通过（58 entries，58 active，8 residential）。
- 同步：artifact 页面已同步（export-page-sync.js + artifact.edit，构建进行中）；git 已推送（sync.sh，提交 16c5b8e，远程 HEAD 已核对一致）。
