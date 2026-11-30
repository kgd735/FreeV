# 每日检索运行日志 — 2026-11-30

- 检索窗口：过去 24–48 小时（2026-11-28 ~ 2026-11-30）。
- 检索方式：网络搜索（新上线免费 VPN、免费档关停/取消、免费额度变更）+ Product Hunt / Nicheloom 新品。

## 新增收录（1 条，51 → 52 条）

**Aquila VPN**（id: aquila-vpn）
- 官网：https://aquilavpn.com
- 免费档要点：每日流量额度（具体数额官网未披露，需账号登录、无需信用卡）；月付 $6.99 / 年付 $49.99。
- 平台：Windows、macOS、Linux、iOS、Android、Chrome/Edge/Firefox 扩展。
- 协议：WireGuard + 自研 UDP 加密混淆协议；分流、kill switch、Threat Protection、加密 DNS；浏览器扩展仅为 HTTP CONNECT 代理。
- IP 类型：residential_ip = false——无家宽/P2P 功能，机房 IP（推定）。
- 日志/审计：官网宣称严格无日志；未见独立审计；运营方 Tachyon Networks。
- 证据日期：2026-11-26 于 Product Hunt 上线（11-27~29 三次检索均漏检，本次补录）；官网与 Mozilla/Edge 扩展页于 2026-11-30 核实。
- 注意：免费档国家数、设备数与每日额度数额均未披露；官网文案较单薄（ testimonials 与 FAQ 有模板痕迹），但扩展已上架 Mozilla Add-ons 与 Edge Add-ons，产品真实性可采信。
- 来源：官网 aquilavpn.com、Mozilla Add-ons、topbusinesssoftware 评测、Nicheloom（见 YAML sources）。

## 候选但未收录

- **FlashPath VPN**（vpn.swiftnetworktech.com，2026-11-29 上线）：仅 1 天免费试用（需邮箱注册、无卡），之后须付费（7 天 CA$5.99 起），无永久免费档。跳过。
- **SmartFix VPN**（smartfixnet.org，2026-11-25 上线）：仅 3 天试用（1 台设备、无卡），通过 Telegram 机器人 + Happ 客户端接入，无永久免费档。跳过。
- **A VPN**（2026-11-27 上线）：TLS 1.3 隐身 VPN、10Gbps 中继，未见任何免费档说明。证据不足，继续监控。
- **FreePN**（GitHub，YandiDesign/FreePN）：macOS 客户端，聚合第三方免费公开订阅源，本身不运营服务器。非 VPN 服务，跳过（与此前自托管工具类跳过结论一致）。
- **SuperVPN Flutter App**（mailinvest.blog，2026-11-29）：在售的 VPN 应用源码模板（$11），非服务。跳过。
- **RN Tunnel VPN**（Facebook，2026-11-29 帖子）：疑似免费安卓 VPN（时间积分 + 广告），仅一张应用截图，无官网、无隐私政策、无可核实免费档细节。证据不足，继续监控。
- **incyvps**（2026-11-29）：VPS 服务，非 VPN。跳过。
- **NymVPN v2026.16**（2026-11-25）：新增免费 pass 二维码功能；免费 pass 为限时凭证，非永久免费档。此前已评估，无新变化。
- **EVPN**（evpn.com）：网络状态页 2026-11-29 更新，15 城/13 国在线；仍为 iOS TestFlight 分发。2026-11-30 周检未予收录，本次仍不入库，留待后续周检评估。

## 已入库、无实质变更

- **Firefox 内置 VPN**：假日不限量（至 2027-01-31）已入库；Firefox 160/161 的功能更新不涉及免费档，无变化。
- **Hiro VPN**：官网 2026-11-29 更新为当日页面时间戳，免费档（7 天不限量后 3 GB/月）无变化。
- **Proton VPN Free / Windscribe / hide.me / PrivadoVPN / TunnelBear / ZoogVPN / X-VPN**：11 月 25–28 日多家榜单复述已有信息，免费档均无变化。
- **VPN Gate**：客户端 2026.11.29 构建为常规更新，免费档无变化。
- **EthicalVPN**：已入库（11 月 21 日上线）；无新动态。

## 关停核查

- **Surfshark 免费公共 DNS** 2026-11-24 关停：关停的是免费 DNS 解析服务，不是 VPN 免费档，与本库范围无关（与 2026-11-28/29 结论一致）。
- **Mullvad 公共 DNS**：同为 DNS 服务，与本库范围无关。
- **Atlas VPN / ClearVPN / SurfEasy / Samsung Max**：已在 discontinued，无变化。
- **OpenRouter 免费档取消**（2026-11-21）：非 VPN 服务，与本库无关。

## 同步

- YAML：校验通过（`node scripts/build.js`：52 entries，52 active，8 residential）。
- Git：`bash sync.sh` 已提交并推送到 origin main（提交 5e395e4「更新数据库：新增 Aquila VPN（2026-11-30，51→52 条）」，远程 HEAD 已核对一致）。
- Artifact 网页（slug: mian-fei-vpn-shu-ju-ku）：artifact.edit 同步构建已完成并校验通过——页面内嵌数据 52 条，末条为 Aquila VPN，页首总数/统计卡/结果计数/页脚均已改为 52；家宽 true 5 家、partial 3 家、unknown 1 家，停服 6 条、移除 1 条未变。注意：公开链接仍显示上一共享版本，新构建需用户重新批准分享后才会更新公开链接。

## 周检候选（累计）

- EVPN、Touch VPN、BearVPN、ZapSplit VPN、XNX VPN、VPN Super Unlimited Proxy、VPN.lat、Happ - Proxy VPN、Proxiten、Shmel VPN、ZeroPing VPN、TipTop VPN、Aloha Browser、TrendVPN、Russian VPN / MEDVET VPN、USA VPN、TapTap VPN、ZenMate 免费扩展、TeknoVPN、PandaVPN Lite、Free VPN by Free VPN .org、SuperVPN Free VPN Client、VpnHood! CONNECT、DXVPN、DVPN（Sentinel/NORSE Labs）、A VPN（新增）、RN Tunnel VPN（新增）。
