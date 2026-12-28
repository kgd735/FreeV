# 每周复核运行日志 — 2026-12-28

- 官网可达性检查：`node scripts/check-urls.js --output checks`，报告 `checks/check-20261228-0149.json`；82 条中 79 条 200，3 条失败（与上周相同）。
- 失败条目核实（均未达到删除条件，全部保留）：
  - Speedify（403）：反爬；官网页 2026-12-19 更新仍确认免费账号 5 GB/月、无卡。
  - StarVPN（fetch failed）：Play 2026-12-04 更新、v2.49 于 2026-12-07 发布，guest 100 GB/月免注册无卡，近 90 天免费档证据成立。
  - VPN Gate（fetch failed）：本机网络问题；12-22 核查在列中继 3,347 台，客户端插件 2026.12.26。
- 全量核实：82 条分四组并行核对官网定价/免费页与近期搜索（第 4 组 5 条子核实不可用，已由主任务补查：Bright VPN、4U VPN、Zippa、GetIP、Route64），无一家确认取消免费档/停服/新增绑卡；删除无；新增无（本次为复核）。
- 实质变化（已写入 YAML，change_log 标注 2026-12-28）：
  - URnetwork：免费档 12-26 起取消 hosted proxies（老账号保留 1 个至 2027-01-25）；扩展转 Pro 专属；家宽 true→partial（官网称多数出口非家庭连接、residential-only 为 Pro 功能）。
  - SingLink VPN：移动端 200→500 MB/天/设备（12-23 生效）。Zippa：iOS 免费扩至 4 国，Chrome 扩展停售 Premium。GetIP：美/法节点预计 12-30 上线，流量口径订正为每 30 天 100 GB。
  - VPN Pro 89：16 国 50 节点。Berry VPN：75 国。UnblockMe：32 台/20 国（注册口径冲突保留）。PryVPN：6 地点。Teal：Apple 登录 + Firefox/Edge 扩展。HotaruNet v2.3.51。VPN Gate 插件 2026.12.26。
  - Riseup VPN：11-04 起故障未关闭，Android 已恢复、桌面端仍不可用（status 暂保留 active，platforms 已标注）。
  - 口径订正/冲突标注：Windscribe X 发帖每月 +5 GB；Hotspot Shield 500 MB/天、1 美国地点（官网 unlimited 表述冲突）；Lantern 设备上限未披露；Avast 免费仅法国；OkayFreedom 免费有限地点、全网口径冲突；CasperVPN 设备账户自动创建（条款冲突）；Amnezia 地域差异、设备未披露；VPN Super/AiVPN 营销口径；VpnHood 计时冲突已解（免费会话计时、广告续时）；UnioHost Anycast 德+法 2 国；DeepVPN 试用失效规则；X-VPN/Turbo VPN 第三方冲突标注。
  - Calyx VPN：维持 uncertain（无停服公告、无近 90 天可连接证据）。VynVPN、Tahio、VPN Proxy Master 等本周仍无法以官网原文独立证实，保留原值（详见汇报）。
- YAML 变更：last_full_review 2026-12-21 → 2026-12-28；全部 82 条 last_verified → 2026-12-28；上述条目字段与 change_log 更新。
- 校验：`node scripts/build.js` 通过（82 entries，81 active + 1 uncertain，8 residential）。
- 同步：见下方追加记录。
- 同步完成：git 已推送（5fd2ecf，远程 HEAD 核对一致，GitHub Pages 自动更新）；artifact 页面已同步构建成功（82 卡，81 确认 + Calyx uncertain，家宽确认 4 + 部分 4，停服 6、removed 1），公开链接仍显示旧版、未重新发布（muse.ai 旧链接已作废，由 GitHub Pages 取代）。
