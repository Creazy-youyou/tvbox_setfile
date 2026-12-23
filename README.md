# 🌍 国外新闻直播源 (TVBox / 影视仓)

支持 **TVBox / 影视仓 / FongMi 影视** 等空壳软件的国外新闻直播源，均为公开免费流，并提供已实测可用的公开 JSON 采集接口。

## 📺 直播频道（14 个）

### 国际新闻
| 频道 | 备注 |
|------|------|
| 🇬🇧 BBC World News | 英国广播公司（BBC News 频道） |
| 🇺🇸 CNN International | 美国有线新闻网 |
| 🇶🇦 Al Jazeera English | 半岛电视台（卡塔尔，两条线路） |
| 🇬🇧 Sky News | 天空新闻（英国官方网页直播流） |
| 🇫🇷 France 24 English | 法国 24 |
| 🇩🇪 DW English | 德国之声 |
| 🇪🇺 Euronews English | 欧洲新闻 |
| 🇸🇬 CNA International | 亚洲新闻台（新加坡） |

### 地区新闻
| 频道 | 备注 |
|------|------|
| 🇦🇪 Sky News Arabia | 天空新闻阿拉伯语（阿联酋） |
| 🇺🇸 ABC News | 美国广播公司 |
| 🇺🇸 ABC News Live | ABC 24小时流 |
| 🇯🇵 NHK World-Japan | 日本放送协会 |
| 🇹🇷 TRT World | 土耳其广播公司 |
| 🇦🇺 Sky News Australia | 天空新闻（澳洲） |

## 🚀 快速开始（影视仓 / TVBox）

### 方式一：直播入口（推荐，不需要插件）
在影视仓进入直播页面或 **设置 → 直播配置 / 直播线路**，手动添加以下任一地址：

```
https://cdn.jsdelivr.net/gh/Creazy-youyou/tvbox_setfile@main/live.txt
```

或 M3U 格式：

```
https://cdn.jsdelivr.net/gh/Creazy-youyou/tvbox_setfile@main/live.m3u
```

GitHub raw 地址（国内部分网络可能无法访问）：

```
https://raw.githubusercontent.com/Creazy-youyou/tvbox_setfile/main/live.txt
https://raw.githubusercontent.com/Creazy-youyou/tvbox_setfile/main/live.m3u
```

> 注意：直播是纯文本列表，不需要 `spider` 插件。不要把只含直播的配置填到点播「配置」入口，否则影视仓会报“配置中没有可用站点”。

### 方式二：完整 JSON 配置（点播 + 直播，不需要插件）

影视仓的主页「配置」需要一个非空 `sites` 数组。以下文件均已改为**纯 `type: 1` 的公开 JSON 采集接口**（直接 HTTP 请求，不依赖任何 JAR 插件），并保留直播：

| 文件 | 内容 | 适用 |
|------|------|------|
| `config.json` | 5 个点播 JSON 源 + 国外新闻直播 | 影视仓 / TVBox / FongMi 通用 |
| `tvbox.json` | 5 个点播 JSON 源 + 内嵌直播分组（FongMi `groups[].channel[]` 结构） | 影视仓 / FongMi |
| `m.json` | 5 个点播 JSON 源 + 直播 + 解析/规则/DoH/广告过滤等 | 影视仓 / TVBox（已去除无效的 `spider` 声明与注释） |
| `n.json` | 5 个点播 JSON 源 + 直播 + 规则/解码设置等 | 影视仓 / TVBox（已去除注释，补齐 `sites`） |
| `sim.json` | 5 个点播 JSON 源 + 直播（`mytv.txt`） | 影视仓 / TVBox（已去除失效插件声明） |

在主页按「配置」，粘贴以下任一地址并保存（**推荐 jsDelivr 固定标签 `@v20261223`，国内通常可直连，且不会被 `@main` 的旧缓存影响**）：

```
https://cdn.jsdelivr.net/gh/Creazy-youyou/tvbox_setfile@v20261223/config.json
https://cdn.jsdelivr.net/gh/Creazy-youyou/tvbox_setfile@v20261223/tvbox.json
https://cdn.jsdelivr.net/gh/Creazy-youyou/tvbox_setfile@v20261223/m.json
https://cdn.jsdelivr.net/gh/Creazy-youyou/tvbox_setfile@v20261223/n.json
https://cdn.jsdelivr.net/gh/Creazy-youyou/tvbox_setfile@v20261223/sim.json
```

`@main` 地址也可以（新内容同步可能有缓存延迟）：

```
https://cdn.jsdelivr.net/gh/Creazy-youyou/tvbox_setfile@main/config.json
https://cdn.jsdelivr.net/gh/Creazy-youyou/tvbox_setfile@main/tvbox.json
https://cdn.jsdelivr.net/gh/Creazy-youyou/tvbox_setfile@main/m.json
```

GitHub raw 原始地址（国内部分网络会超时或被重置）：

```
https://raw.githubusercontent.com/Creazy-youyou/tvbox_setfile/main/config.json
https://raw.githubusercontent.com/Creazy-youyou/tvbox_setfile/main/tvbox.json
https://raw.githubusercontent.com/Creazy-youyou/tvbox_setfile/main/m.json
https://raw.githubusercontent.com/Creazy-youyou/tvbox_setfile/main/n.json
https://raw.githubusercontent.com/Creazy-youyou/tvbox_setfile/main/sim.json
```

jsDelivr 备用节点（任选其一，路径相同，把 `cdn.jsdelivr.net` 换成下面任一域名）：

```
https://fastly.jsdelivr.net/gh/Creazy-youyou/tvbox_setfile@v20261223/config.json
https://gcore.jsdelivr.net/gh/Creazy-youyou/tvbox_setfile@v20261223/config.json
https://testingcf.jsdelivr.net/gh/Creazy-youyou/tvbox_setfile@v20261223/config.json
```

GitHub 代理镜像（任选其一，在原始地址前加前缀）：

```
https://ghproxy.net/https://raw.githubusercontent.com/Creazy-youyou/tvbox_setfile/main/config.json
https://gh-proxy.com/https://raw.githubusercontent.com/Creazy-youyou/tvbox_setfile/main/config.json
```

> 配置文件内部的直播地址也已改为 jsDelivr，加载配置后不再依赖 raw.githubusercontent.com。

### 方式三：通用播放器（TiviMate / APTV / VLC）

```
https://raw.githubusercontent.com/Creazy-youyou/tvbox_setfile/main/live.m3u
```

## 🧩 点播源说明

当前 `config.json`、`tvbox.json`、`m.json`、`n.json`、`sim.json` 使用的点播源（均为 `type: 1`，无需插件）：

| 名称 | 接口地址 |
|------|----------|
| 量子资源 | `https://cj.lziapi.com/api.php/provide/vod/` |
| 金鹰资源 | `https://jyzyapi.com/provide/vod/` |
| 极速资源 | `https://jszyapi.com/api.php/provide/vod/` |
| 新浪资源 | `https://api.xinlangapi.com/xinlangapi.php/provide/vod/` |
| 光速资源 | `https://api.guangsuapi.com/api.php/provide/vod/` |

这些是第三方公开采集接口，可用性会随时间变化；如果某个接口失效，删除对应 `sites` 项即可，不影响其他源和直播。

### 关于 `type: 3` 插件源

原 `m.json` / `sim.json` 中的 `spider` 插件（`agit.ai`、`45.125.46.61`、`od.lk`）已经全部失效，下载到的只是 HTML 跳转页或 404，无法通过影视仓的 JAR 校验。本次已移除这些失效声明及其依赖的 `csp_*` 站点。以后若拿到真实可用的插件包，可按以下格式声明：

```json
"spider": "https://可访问的地址/xxx.jar;md5;真实的32位MD5值",
"sites": [
  { "key": "demo", "name": "示例爬虫源", "type": 3, "api": "csp_Demo", "searchable": 1, "quickSearch": 1, "filterable": 1 }
]
```

## 🔄 自动检测

仓库通过 GitHub Actions 每日检测 `live.txt` 中所有直播地址的可用性，结果写入 `live_status.json` 并在 Actions 页面汇总显示。也可以手动触发：

```
Actions → 检查直播源 → Run workflow
```

> 说明：检测脚本只报告状态，不会自动删改 `live.txt`；如某个源失效，请按 `live_status.json` 中的结果手动替换。

## ⚠️ 免责声明

- 所有直播源和采集接口均来自互联网公开渠道，仅供个人学习、测试与研究使用
- 请在下载/使用后 **24 小时内删除**
- 若侵犯您的版权，请联系删除
- 源可能随时失效，请以实际播放为准
