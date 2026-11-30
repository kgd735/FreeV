# 每周复核运行日志 — 2026-11-30

- 官网可达性检查：`node scripts/check-urls.js --output checks`，报告 `checks/check-20261130-0149.json`；51 条中 47 条 200，4 条失败。
- 失败条目核实（均未达到删除条件，全部保留）：
  - Speedify（403）：反爬；官方博客 2026-11-18 与 2026-11-26/27 多篇更新确认免费档 5 GB/月仍在（Win/macOS/iOS/Android；Linux 需付费档）。已记入 change_log。
  - StarVPN（fetch failed）：官网直连失败；Play 镜像显示 com.starvpn v2.47 于 2026-11-25/26 发布，仍称 "100% free for life"、100 GB/月免注册（apkturbo、uptodown）；vpnish 评测称免费档为 2 GB/天机房 IP，额度口径冲突未解。已记入 change_log。
  - VPN Gate（fetch failed）：本机网络问题；reviewedbypro 2026-11-11 实测官网在列 4603 台公开中继，客户端新版 v2026.11.12，服务正常。已记入 change_log。
  - VPN PRO 89（522）：Cloudflare 临时错误；搜索索引 1 天前抓取正常，节点目录 v1795779539 发布于 2026-11-27，10 国 28 节点。countries 字段由"未披露"更新为"10 countries, 28 nodes"。
- 其他抽查核实（免费档无变化）：
  - Firefox 内置 VPN：假期限流确认进行中（至 2027-01-31）；Firefox 161 新增按站点自动开关 VPN 规则（blog.mozilla.org、thurrott）。
  - Zori VPN：安装量 ~170k（AppBrain，11-28），评分 4.67，v1.0.7（2026-11-08）仍为最新，仍无付费档。
  - Proton VPN Free：多家评测 2026-11-15/19/24/26 确认免费档不变（1 台设备、10 国随机、不限量、无卡）。
  - Avast VPN Free：截至 2026-11-05 仍未见 VerSprite 无日志审计报告公开（techno360 实测），无日志承诺仍为厂商自述。
- 删除：无（无条目同时满足官网不可达 + 90 天内无免费档可信证据）。
- 新增：无。
- YAML 变更：last_full_review 2026-11-23 → 2026-11-30；全部 51 条 last_verified → 2026-11-30；上述 7 条 change_log / 字段更新。
- 校验：`node scripts/build.js` 通过（51 entries，51 active，8 residential）。
- 同步：artifact 页面已同步（export-page-sync.js + artifact.edit）；git 已推送（sync.sh，提交 3208e40，远程 HEAD 已核对一致）。
- 页面修正：首轮同步后构建方自查发现页首与卡片日期自相矛盾（多张卡片仍显示 11-09 至 11-24 的旧核验日期）；已派发第二轮修正构建，逐张核对全部 51 张卡片统一为"最后核验 2026 年 11 月 30 日"（更新旧日期 20 条、补标 27 条、原已正确 4 条），与数据库一致。注意：构建尚未发布到公开链接，公开链接仍显示上一版，需用户明确要求才重新分享。
