# 2026-12-22 五家免费 IPv6 隧道核实与入库

来源：用户转来博客 kjgx668.blogspot.com（2026-12-21）六平台盘点，Proton VPN Free 已在库中，其余五家逐家查官网核实。用户批准「核实这五家，符合标准就入库」。

## 入库（4 家，75 → 79 条）

- **GetIP**（getip.online）：官网+条款（2026-12-19 更新）证实常设免费核心服务 $0/月，每隧道 100GB/月、最多 5 条免费隧道、3 个月期免费续期、全地点、邮箱注册免绑卡。日公平使用超 10GB 限速 10Mbps，影音平台免费 5Mbps（超 10GB/日后 1Mbps）。连接记录保留 180 天。运营方 Taiwan Telecom, Inc.。机房 IPv6 出口。
- **Route64**（route64.org）：官网+条款证实免费非营利 tunnelbroker，路由 /56、不计量、设计吞吐 200M、21 PoPs（含东京/新加坡）、免绑卡，免费账号 1 条隧道（赞助 token 提限额）。流量图 5 分钟采样保留 7 天/90 天。AS212895。机房 IPv6 出口。
- **UnioHost**（uniohost.net）：官网指南（2026-12-07 更新）证实 €0 forever、免绑卡无试用、路由 /56、200Mbps fair use、每账号 1 个，WireGuard/GRE。法国非营利 AS218268。机房 IPv6 出口。
- **tahio TunnelBroker**（tb.tahio.eu）：官网证实免费 SIT/GRE/WireGuard、50Mbit/s/隧道、每账号 2 条、奥斯陆出口、邮件端口封锁、无 SLA。AS198889，运营方 kiAntrieb.de。机房 IPv6 出口。

四家 residential_ip.has 均填 false（机房 IPv6 隧道出口），ip_type 注明 IPv6-only。家宽仍 8 家。

## 未入库（1 家）

- **6Project**（6project.org）：官网首页/申请页/政策页均未声明基础隧道免费；政策页写明路由 /48 需贡献 USD 12.50（/64 transport）或 USD 20（/80 transport），付款定性为非营利捐赠；第三方价格互相冲突（tunnelbroker.services 称 /64 约 €11.50/年，handwiki 称 /128 €1.50 一次、/80 €5.50 一次）。免费档不成立/价格不明，按标准不入库。16 PoPs 含香港/东京/新加坡，人工审核——若日后官网明示免费可再评估。

## 同步

- sync.sh 校验通过（79 条，78 active + Calyx uncertain），data.json/feed.xml 已生成，提交 e58f3cf 推送，ls-remote 核对远程 HEAD 一致。
- Muse artifact 页面（mian-fei-vpn-shu-ju-ku）已触发同步编辑。
- GitHub Pages 随推送自动更新（运行时 fetch YAML）。
