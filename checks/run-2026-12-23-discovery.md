# 每日检索运行日志 — 2026-12-23

- 检索窗口：过去 24–48 小时（2026-12-21 ~ 2026-12-23）。
- 检索方式：固定来源博客「科技共享」首页 + 网络搜索（新上线免费 VPN、免费档关停/取消、中文榜单、家宽 IP、墓碑复核）；候选官网实时核查。
- 数据库现状：新增 1 条后 80 条 entries（79 active、1 uncertain、家宽 8 家）、removed 1 条、discontinued 6 条。

## 博客「科技共享」（kjgx668.blogspot.com）48 小时内新文章

- **2026-12-22《全网首发！2026年12月23日免费分享…118…clash,ssr,v2ray,trojan节点》**：23 个 pCloud 节点文件包（解压密码在视频中）+ 付费机场 ZTurbo 广告（家宽节点、优惠码 9 折）。属免费节点文件分享、非免费 VPN 服务，不入库；节点来源/安全性未核实。
- **2026-12-21《优选IP域名资源汇总：Cloudflare 优选IP 按地区运营商整理》**（文内标注最后更新 2026-12-22）：汇总 bestcf.pages.dev 等第三方优选域名/按地区（SG/DE/US/NL/JP）/按运营商（三网/电信/联通/移动）优选 IP 列表与 ProxyIP 域名（全球/亚洲/欧洲/北美），配合其 Cloudflare 部署教程使用。属代理工具资源、非 VPN 服务，不入库。
- 2026-12-21 六平台 WireGuard 文章已于 12-22 处理（GetIP/Route64/UnioHost/tahio 入库、6Project 未入库），不重复。

## 新增收录

- **VPN Proxy Master**（https://vpnproxymaster.com/ ，2026-12-23 官网核查）：运营方 2026-12-17 新闻稿（PRNewswire，SOURCE VPN Proxy Master）确认 2026 年 Q3 起三档结构，免费 Basic 档 1 台设备（Ultra 15 台、Apex 50 台）；隐私政策称免费基础服务靠广告（AdMob + 广告标识符）支撑。但官网首页/定价页（12-23 实查）不展示免费档、只有付费档（$12.99/月、$79.99/12 个月、$99.99/27 个月），免费档应为应用内档位；流量额度、免费国家数运营方未公布（第三方应用评测称免费档无流量/时长上限、服务器列表较短、广告多、无需注册）。日志：无日志宣称（不记浏览活动/IP/连接时间戳/会话时长/带宽），隐私政策另披露账号/支付信息、cookies/分析、诊断与聚合设备使用数据；运营方 SECUREGUARD GROUP PTE. LTD.（新加坡）；无独立审计。平台：Windows/macOS/iOS/Android/Fire TV/Apple TV/智能电视/Chrome/路由器。IP 类型未提家宽，residential unknown。来源：https://www.prnewswire.com/news-releases/vpn-proxy-master-upgrades-membership-plans-with-support-for-up-to-50-devices-302972244.html 、https://vpnproxymaster.com/ 、https://vpnproxymaster.com/pricing 、https://vpnproxymaster.com/privacy-policy 。

## 候选但未收录 / 无变更

- **NoriVPN**：2026-12-22 上线（nowfound），仅 7 天免绑卡试用 + 付费 150 卢布/月起，无常设免费档，不收录。来源：https://nowfound.app/launch/norivpn 。
- **TrickyBird**：2026-12-22 上线，免费网页代理（单站代理、非 VPN 隧道），不收录。来源：https://nowfound.app/launch/trickybird 。
- **FreeWaveVPN**：更新日志 limited free plan 仍限定 "where enabled"、无额度数值，继续暂不收录。来源：https://freewavevpn.com/en/updates 。
- **VPN Russia**：官方博客 2026-12-22 更新，免费服务器仍临时关闭、承诺恢复；不在库内，非关停确证，不记 discontinued。来源：https://vpn-russia.app/en/blog/free-servers-temporarily-unavailable 。
- **Proton / Windscribe / TunnelBear / hide.me / Privado / Firefox 内置 / X-VPN**：12-22 榜单（MintFlow 等）与库内一致，无实质变更（Firefox iOS 5GB、X-VPN 免费档均已在库）。
- **家宽 IP**：本窗口无新增免费家宽 VPN（SparkProxy/Tuxler/Hola 均为库内已有；住宅代理仍为付费/试用）。

## 墓碑 / 停服复核

- **Anomi VPN**（removed，2026-11-09）：Chrome Web Store 扩展仍为 v1.4（2025-07-19 更新），无晚于 removed_date 的恢复证据。按规则跳过，不重新加入。
- 本窗口未发现免费档关停/取消的确证消息（Atlas/ZenMate/Private Tunnel 为旧闻；F-Secure FREEDOME 为付费产品迁移；Betternet 为 12 月初泛述、无官方确证）。

## 同步

- export-page-sync 生成快照（80 条），Muse artifact 页面（mian-fei-vpn-shu-ju-ku）已触发同步编辑（触发前确认无进行中构建）。
- sync.sh 校验通过（80 条，79 active + Calyx uncertain，家宽 8），data.json/feed.xml 已生成，提交 6fbff4e 推送，ls-remote 核对远程 HEAD 一致。GitHub Pages 随推送自动更新。
