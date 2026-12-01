# 每日检索运行日志 — 2026-12-01

- 检索窗口：过去 24–48 小时（2026-11-29 ~ 2026-12-01）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、免费额度变更）+ Product Hunt / Nicheloom 新品。

## 新增收录（1 条，52 → 53 条）

**CumulusVPN**（id: cumulusvpn）
- 官网：https://cumulusvpn.com
- 免费档要点：永久免费、不限流量、限速 100 KB/s；无需账户、无需邮箱、无需信用卡（WireGuard 密钥对即身份）；全网关、全部 30+ 国家均可使用。
- 平台：Windows、macOS、Linux、iOS、Android、Web（WireGuard 配置导入）；桌面签名应用 2026-11-30 发布（Mac/Windows/Linux）。
- 协议：WireGuard；kill switch、自动重连、网关故障转移、multi-hop、Stealth。
- IP 类型：residential_ip = false——出口为 Flux 节点上的静态机房 IP，独立第三方运营，官网明确说明不是住宅 IP/非住宅代理池。
- 日志/审计：无日志靠架构实现（无账户、无用户数据库）；未见独立审计；应用与网关开源 MIT（github.com/RunOnFlux/cumulusvpn）。
- 证据日期：官网 2026-12-01 核实（当日抓取）；桌面版发布 2026-11-30（CoinMarketCal / Flux 博客）。
- 来源：官网 cumulusvpn.com、Flux 博客、CoinMarketCal（见 YAML sources）。

## 候选但未收录

- **CitadelVPN**：多家 SEO 站（blok-recievon.top、open-optalys.top，2026-11-16 修订）声称其有“永久免费档”+ 2026 年无日志审计，但 live browser 核查确认 citadelvpn.com 已是 HugeDomains 域名出售页（标价 $8,795），无任何 VPN 服务/定价页。所谓免费档与审计均无可核实官方来源，不入库。记录在案：若其在其他域名恢复运营，需重新核实。
- **Vulcain VPN**（Product Hunt 2026-11-19/23）：仅 7 天免费试用（无需信用卡），无永久免费档。跳过（与此前结论一致）。
- **Megamesh.sh**（Product Hunt 2026-11-16）：自托管 WireGuard 部署工具，需自备 VPS，非 VPN 服务。跳过。
- **Meow - Smart VPN**（TestFlight，2026-11-30 确认）：iOS 代理客户端，不提供服务器。跳过。
- **Pangolin**：自托管 ZTNA/远程访问平台，非消费级 VPN 服务。跳过。
- **Vexon**（Product Hunt 2026-11-01）：浏览器隐私代理扩展，“免费安装”，未见永久免费档的具体条款（额度/国家数未披露）；上线已满月，不在 24–48h 窗口内，列为周检候选。
- **A VPN**（2026-11-27 上线）：仍未见任何免费档说明。证据不足，继续监控。
- **RN Tunnel VPN**：仍仅一张应用截图，无官网、无隐私政策。证据不足，继续监控。
- **VibeVPN / EasyGuard VPN / Oxyn VPN / Expat Link VPN**：此前已评估跳过（试用或无免费档证据），无新变化。

## 已入库、无实质变更

- **Firefox 内置 VPN**：假日不限量（至 2027-01-31）已入库；无新变化。
- **EthicalVPN / Aquila VPN / Hiro VPN / Proton VPN Free / Windscribe / hide.me / PrivadoVPN / TunnelBear / ZoogVPN / X-VPN / VPN Gate**：11 月 29–30 日榜单与更新均为已有信息复述，免费档无变化。

## 关停核查

- **Surfshark 免费公共 DNS** 2026-11-24 关停：关停的是免费 DNS 服务，不是 VPN 免费档，与本库范围无关（与 11-28/29/30 结论一致）。
- **Atlas VPN / ClearVPN / SurfEasy / Samsung Max**：已在 discontinued，无变化。

## 同步

- YAML：校验通过（`node scripts/build.js`：53 entries，53 active，8 residential）。
- Git：`bash sync.sh` 已提交并推送到 origin main（提交 aa3656f「更新数据库：新增 CumulusVPN（2026-12-01，52→53 条）」，远程 HEAD 已核对一致）。
- Artifact 网页（slug: mian-fei-vpn-shu-ju-ku）：artifact.edit 同步构建已完成并校验通过——页面内嵌数据 53 条，末条为 CumulusVPN，页首总数/统计卡/结果计数/页脚均已改为 53，同步日期 2026-12-01；家宽 true 5 家、partial 3 家，停服 6 条、移除 1 条未变。注意：公开链接仍显示上一共享版本，新构建需用户重新批准分享后才会更新公开链接。

## 周检候选（累计）

- EVPN、Touch VPN、BearVPN、ZapSplit VPN、XNX VPN、VPN Super Unlimited Proxy、VPN.lat、Happ - Proxy VPN、Proxiten、Shmel VPN、ZeroPing VPN、TipTop VPN、Aloha Browser、TrendVPN、Russian VPN / MEDVET VPN、USA VPN、TapTap VPN、ZenMate 免费扩展、TeknoVPN、PandaVPN Lite、Free VPN by Free VPN .org、SuperVPN Free VPN Client、VpnHood! CONNECT、DXVPN、DVPN（Sentinel/NORSE Labs）、A VPN、RN Tunnel VPN、Vexon（新增）。
