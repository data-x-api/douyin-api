# 抖音数据 API · 抖音数据采集接口（Douyin API）：视频搜索、评论、播放量、账号作品、抖音指数、星图报价

简体中文 | [English](README.en.md)

用代码或 AI 取抖音的公开数据：按关键词搜视频，取任意账号的全部作品、任意视频的播放量和评论、热榜、巨量算数关键词指数、星图达人报价。56 个接口，一把 [DataXAPI](https://dataxapi.com/zh/?ref=gh-douyin-api) Key 都能调，按次付费，$0.002 起，**出错不收费**。不用登录平台账号，不用 Cookie，不开浏览器。

[免费拿 Key：注册送 $0.10 试用，在这里最多 50 次，不用绑卡](https://dataxapi.com/zh/signin/?button=gh-douyin-api) · [全部接口文档](https://dataxapi.com/zh/apis/?ref=gh-douyin-api) · [一条命令接进 AI](#让-ai-直接用一条命令接好)。最低充 $10，余额不过期；支持支付宝、微信支付和银行卡。

## 能用来做什么

| 想做的事 | 用哪个接口 | 价格 | 教程 |
|---|---|---|---|
| 按关键词搜抖音视频，带点赞、评论、分享数 | [`douyin.videos.search`](https://dataxapi.com/zh/apis/douyin/videos/search/?ref=gh-douyin-api) | $0.02 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/douyin-api-python.md) |
| 批量导出一条视频的评论，带 IP 属地 | [`douyin.videos.comments.list`](https://dataxapi.com/zh/apis/douyin/videos/comments/list/?ref=gh-douyin-api) | $0.002 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/douyin-video-comments.md) |
| 给视频链接，查播放量 | [`douyin.videos.metrics`](https://dataxapi.com/zh/apis/douyin/videos/metrics/?ref=gh-douyin-api) | $0.002 一次 |  |
| 导出一个博主的全部作品 | [`douyin.users.videos.list`](https://dataxapi.com/zh/apis/douyin/users/videos/list/?ref=gh-douyin-api) | $0.002 一次 | [看教程](https://github.com/data-x-api/douyin-user-videos-export) |
| 把视频里说的话转成文字 | [`douyin.videos.transcript.get`](https://dataxapi.com/zh/apis/douyin/videos/transcript/get/?ref=gh-douyin-api) | $0.002 一次，另按视频每分钟 $0.0038 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/video-to-text-xiaohongshu-bilibili-douyin.md) |
| 查抖音指数（巨量算数）的每日走势 | [`douyin.index.keywords.history`](https://dataxapi.com/zh/apis/douyin/index/keywords/history/?ref=gh-douyin-api) | $0.006 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/douyin-keyword-trends.md) |
| 查星图达人报价 | [`douyin.xingtu.creators.rates.get`](https://dataxapi.com/zh/apis/douyin/xingtu/creators/rates/get/?ref=gh-douyin-api) | $0.04 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/douyin-xingtu-creator-rates.md) |
| 取抖音热榜 | [`douyin.trends.list`](https://dataxapi.com/zh/apis/douyin/trends/list/?ref=gh-douyin-api) | $0.002 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/hot-lists-to-one-table.md) |
| 看抖音商城一个词下谁卖得多 | [`douyin.shop.products.search`](https://dataxapi.com/zh/apis/douyin/shop/products/search/?ref=gh-douyin-api) | $0.025 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/douyin-product-sales-and-reviews.md) |

## 让 AI 直接用：一条命令接好

WorkBuddy、Claude Code、Codex、Cursor 都能这样接。[先注册](https://dataxapi.com/zh/signin/?button=gh-douyin-api)（免费试用，不用绑卡），电脑装好 Node.js 20 以上，把要接的客户端打开过一次再退出，然后在终端运行：

```bash
npx -y dataxapi@latest connect
```

核对浏览器里的验证码，点同意就接好了，不用复制 Key。它先备份原来的配置，只加 DataXAPI 这一项；想撤销，末尾加 `--undo`。重开客户端，直接说：

> 帮我看看“露营”最近一个月在抖音的热度，再列出点赞最多的 10 条视频

查接口和价格免费，可以让它先报价再取。别的客户端看[手动配置](#接进-aimcp)。

## 不写代码：网页上先免费导出

打开网页，贴一条链接就能导出，存成 CSV。**不用注册**，免费，每天次数有限：

- [抖音评论导出](https://dataxapi.com/zh/tools/douyin-comment-export/?ref=gh-douyin-api)：前 100 条
- [抖音博主作品导出](https://dataxapi.com/zh/tools/douyin-creator-videos-export/?ref=gh-douyin-api)：最新 40 条

边看边导，装[浏览器插件](https://dataxapi.com/zh/tools/browser-extension/?ref=gh-douyin-api)：在网页上点一下，评论、作品和搜索结果存成 Excel，超出免费的部分按次付费。

## 快速开始

1. [注册拿 Key](https://dataxapi.com/zh/signin/?button=gh-douyin-api)（`dx_` 开头），放进环境变量：`export DATAXAPI_API_KEY=dx_...`
2. 调一次接口：

```bash
# 抖音视频搜索：$0.02 一次
curl -G "https://api.dataxapi.com/v1/douyin/videos/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'query=露营'
```

用 Python 是这样：

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # DATAXAPI_API_KEY
result = dx.douyin.videos.search(query="露营")
for item in result["data"]["items"]:
    print(item)
print(result["meta"]["billing"]["amount"])
```

3. 或者跑 `examples/` 里的脚本。只用 Python 标准库（3.9 以上）；不加 `--yes` 只报价、不调用，加了才真跑，跑完告诉你实际花了多少：

| 脚本 | 做什么 | 先看要花多少 |
|---|---|---|
| [quickstart.py](examples/quickstart.py) | 按关键词搜视频，存成 CSV（文案、作者、点赞、评论、分享、收藏） | `cd examples && python3 quickstart.py 露营装备 --pages 2` |
| [keyword_index_csv.py](examples/keyword_index_csv.py) | 1 到 5 个关键词的抖音指数（巨量算数），每天一行导出 CSV | `cd examples && python3 keyword_index_csv.py 咖啡 露营 --since 2026-10-01 --until 2026-10-31` |
| [video_metrics_csv.py](examples/video_metrics_csv.py) | 一批视频链接，导出此刻的播放数和点赞数 | `cd examples && python3 video_metrics_csv.py links.txt` |
| [search_updates.py](examples/search_updates.py) | 同词查抖音视频和小红书笔记，列出新发布、首次看到的旧帖与未查完的页（[中英说明和离线演示 / Guide](examples/search_updates.md)） | `cd examples && python3 search_updates.py 咖啡 --max-spend 0.04` |

## 每周交抖音达人投放表，怎么知道哪条还在涨？

2026-12-26 用 DataXAPI 做投放周表，3 个抖音账号各取一页公开作品（`douyin.users.videos.list`，3 × $0.002），按发布时间各选最近 3 条，合并调用 1 次 `douyin.videos.batch.get` 查赞评（9 × $0.00115）。首周 CSV 实扣 $0.01635，每轮预算上限 $0.029，含最多 $0.023 的一批详情。

3 页分别有 4、20、23 条。下表各摘一条，账号和作品用代号。第一周没有上周值，变化留空。下周会重查上次入选的作品，即使它已掉出首页。按账号和作品编号对齐，分别减去上周的赞和评论。新旧合并最多 18 条，缺数不补零。

| 作品 | 赞 | 评论 | 较上周增赞 |
| --- | --- | --- | --- |
| A1 | 6 | 0 | — |
| B1 | 2743 | 169 | — |
| C1 | 48 | 2 | — |

准备 Python 3.9+，设置环境变量 `DATAXAPI_API_KEY`。首次执行 `git clone https://github.com/data-x-api/douyin-api.git`，进入 `douyin-api` 目录。去掉 `--yes` 只看预算。

在 `creators.txt` 每行放一个抖音 `sec_uid`（MS4w 开头，最多 3 个，不能填星图编号）。保留原始 CSV，下周同一天在同一目录自己重跑。每周一到周日只写一张表。

`python3 examples/creator_week.py creators.txt --yes`

可以直接问 AI “用 DataXAPI 查这三个号各一页，把最近三条和上周入选的作品合成一批，按作品算赞评变化，保留原链，最多 $0.029。”

每条作品离开该账号最近 3 条后只再跟一周。不适合长期盯指定作品、认定付费合作或核算成交回报。

## 同一品牌在抖音和小红书有哪些新帖值得点开？

2026-12-26 用 DataXAPI 搜同一个品牌词“瑞幸咖啡”，限定近一周、最新在前。抖音 `douyin.videos.search` 和小红书 `xiaohongshu.notes.search` 各 1 页、各 $0.02，按平台和作品编号去重后得到 6 条视频、20 篇笔记。时间、赞评和原链同表显示，实扣 $0.04，每次最多 $0.04。

各平台内按赞与评论之和排序，先点开前两条核对是不是在谈这家品牌。这里只展示各两行，原链已遮掉。数据只在终端显示，不保存笔记。

| 来源 | 发布时间 UTC | 赞 | 评论 | 原链 |
| --- | --- | --- | --- | --- |
| 抖音 | 12-25 08:22 | 532 | 53 | A |
| 抖音 | 12-25 09:01 | 9 | 2 | B |
| 小红书 | 12-26 01:52 | 9 | 8 | C |
| 小红书 | 12-25 23:05 | 7 | 0 | D |

准备 Python 3.9+，设置环境变量 `DATAXAPI_API_KEY`。首次执行 `git clone https://github.com/data-x-api/douyin-api.git`，进入 `douyin-api` 目录。去掉 `--yes` 只看预算。

换成你的品牌词，下周自己重跑同一命令。每次都是近七天的一页抽样，可能与上次重叠。需要计算全网声量或平台份额时不适用。

`python3 examples/brand_week.py "瑞幸咖啡" --yes`

可以直接问 AI “用 DataXAPI 在抖音、小红书各搜一页这个品牌近一周的新帖，按平台和编号去重，按赞评之和列出各自最值得点开的两条，带时间和原链。不要存笔记，最多 $0.04。”

## 真实返回长什么样

2026-12-25 真跑的一次抖音视频搜索（`douyin.videos.search`，`query=露营装备`），返回 7 条，花了 $0.02。其中几条：

| 内容 | 发布 | 点赞 | 评论 | 收藏 | 分享 |
|---|---|---:|---:|---:|---:|
| 第一次露营装备千万别多买！就这几样够用了！ | 2026-06-12 | 5601 | 337 | 2848 | 1861 |
| 国庆自驾游露营装备收藏！双人行军床和帐篷，防雨防风、防潮防寒，不挑地形，… | 2026-09-05 | 574 | 64 | 282 | 326 |
| 立春了，新年别瞎买露营装备了！这套“全能炊具套装”，让你在户外也能实现美… | 2026-02-04 | 21,349 | 746 | 15,198 | 8441 |
| 手把手教学，看完轻松搞定帐篷的搭建和收纳#帐篷 #教程 #户外 #露营 | 2026-06-11 | 480 | 19 | 392 | 262 |
| 露营ing | 2025-12-13 | 1180 | 128 | 804 | 969 |

每条带的字段：`id`、`url`、`type`、`title`、`text`、`lang`、`published_at`、`author.id`、`author.username`、`author.name`、`author.avatar_url`、`author.followers`、`metrics.likes`、`metrics.comments`、`metrics.shares`、`metrics.favorites`、`hashtags`。

每个接口都是同一种结构：列表在 `data.items`，单个在 `data.item`，下一页用 `page.next_cursor`，这次扣了多少在 `meta.billing.amount`，平台不给的字段为 `null` 并在 `meta.unavailable` 里写明。

## 全部 56 个接口

### 视频、账号和评论

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [抖音视频搜索](https://dataxapi.com/zh/apis/douyin/videos/search/?ref=gh-douyin-api) | 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数。 | $0.02 一次 | `douyin.videos.search` |
| [抖音视频评论](https://dataxapi.com/zh/apis/douyin/videos/comments/list/?ref=gh-douyin-api) | 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间。 | $0.002 一次 | `douyin.videos.comments.list` |
| [抖音视频播放量](https://dataxapi.com/zh/apis/douyin/videos/metrics/?ref=gh-douyin-api) | 按视频编号取一条抖音视频此刻的数字：播放数、点赞数。 | $0.002 一次 | `douyin.videos.metrics` |
| [抖音视频详情](https://dataxapi.com/zh/apis/douyin/videos/get/?ref=gh-douyin-api) | 按视频编号或链接取一条抖音视频或图文：文案、作者、互动数、发布时间。 | $0.002 一次 | `douyin.videos.get` |
| [抖音用户视频](https://dataxapi.com/zh/apis/douyin/users/videos/list/?ref=gh-douyin-api) | 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间。 | $0.002 一次 | `douyin.users.videos.list` |
| [抖音用户资料](https://dataxapi.com/zh/apis/douyin/users/get/?ref=gh-douyin-api) | 按账号编号或主页链接取抖音用户资料：显示名、抖音号、简介、粉丝数、关注数、作品数、获赞总数、是否认证；完整档另有认证说明、是不是企业或店铺认证（蓝 V）、主页有没有商品橱窗、能不能直播带货、是否正在直播和直播间编号。 | $0.002 一次 | `douyin.users.get` |
| [抖音用户搜索](https://dataxapi.com/zh/apis/douyin/users/search/?ref=gh-douyin-api) | 按搜索词取一页抖音账号：账号编号、显示名、头像、粉丝数、作品数、获赞总数。 | $0.002 一次 | `douyin.users.search` |
| [抖音视频榜](https://dataxapi.com/zh/apis/douyin/videos/trending/?ref=gh-douyin-api) | 取抖音最近一天的视频榜：低粉爆款、高点赞率、高完播率或高涨粉率，带播放数、点赞数、作者粉丝数。 | $0.002 一次 | `douyin.videos.trending` |
| [抖音视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/douyin/videos/transcript/get/?ref=gh-douyin-api) | 给一条抖音视频的链接、分享文案或编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同标题、作者和时长；可以区分说话人。每次收费，识别语音的另按视频分钟数收。5 分钟以内的视频直接返回文字；超过 5 分钟、2 小时以内的先回一个凭证（job），过一会儿带着它再调这个接口取文字，按实际分钟数收，只在取到文字时收。 | $0.002 一次，另按视频每分钟 $0.0038 | `douyin.videos.transcript.get` |
| [抖音评论回复](https://dataxapi.com/zh/apis/douyin/comments/replies/list/?ref=gh-douyin-api) | 按评论编号和它所在的视频编号取一页这条评论下的回复：正文、回复者、点赞数、发布时间。 | $0.002 一次 | `douyin.comments.replies.list` |
| [抖音话题视频](https://dataxapi.com/zh/apis/douyin/hashtags/videos/list/?ref=gh-douyin-api) | 按话题编号取一页带这个话题的抖音视频，可按综合、最多点赞或最新发布排序：文案、作者、互动数、发布时间。 | $0.002 一次 | `douyin.hashtags.videos.list` |
| [抖音达人互动与粉丝趋势](https://dataxapi.com/zh/apis/douyin/users/history/?ref=gh-douyin-api) | 按抖音账号的数字编号取最近 7 天或 30 天的变化（巨量算数）：净增粉丝、新增点赞、评论、分享和发布数，各自和上一个周期相比的变化比例，以及现在的总数；一次最多 5 个账号。给的是一个周期的合计，不是逐日序列。 | $0.002 一次 | `douyin.users.history` |
| [抖音相关视频](https://dataxapi.com/zh/apis/douyin/videos/related/?ref=gh-douyin-api) | 按视频编号取抖音在这条视频旁边推荐的一批相关视频：文案、作者、互动数。推荐结果每次可能不同。 | $0.002 一次 | `douyin.videos.related` |
| [抖音话题搜索](https://dataxapi.com/zh/apis/douyin/hashtags/search/?ref=gh-douyin-api) | 按搜索词取一页抖音话题（挑战）：话题编号、名称、简介、播放数、参与人数。拿到编号后可以取话题下的视频。 | $0.02 一次 | `douyin.hashtags.search` |
| [抖音无水印视频和图片下载地址](https://dataxapi.com/zh/apis/douyin/videos/media/get/?ref=gh-douyin-api) | 给一条抖音视频或图文的编号、链接或分享口令，返回它的全部文件地址：无水印视频的各档清晰度（另给一个平台的播放跳转地址）、封面、背景音乐、图文每张图的 JPEG 和实况图视频。地址不用带请求头，签名里写了过期时间的都给出 expires_at，过期了再调一次即可。 | $0.002 一次 | `douyin.videos.media.get` |
| [抖音热门视频评论关键词](https://dataxapi.com/zh/apis/douyin/videos/comment_keywords/list/?ref=gh-douyin-api) | 查一条热门视频的评论分词与权重，用权重比较话题热度，不把它当作评论条数。 | $0.0025 一次 | `douyin.videos.comment_keywords.list` |
| [抖音热门视频点赞者省份分布](https://dataxapi.com/zh/apis/douyin/videos/like_provinces/list/?ref=gh-douyin-api) | 查一条热门视频的点赞者省份分布，按 0 到 1 的比率返回，0.099876 约为 9.99%。 | $0.003 一次 | `douyin.videos.like_provinces.list` |
| [抖音批量作品详情](https://dataxapi.com/zh/apis/douyin/videos/batch/get/?ref=gh-douyin-api) | 一次查最多 20 条视频或图文的作者和互动数据，逐个标明结果。只按成功的不同作品收费，有单次最低价。 | 每条 $0.00115，一次最多 $0.023 | `douyin.videos.batch.get` |
| [抖音批量作者资料](https://dataxapi.com/zh/apis/douyin/users/batch/get/?ref=gh-douyin-api) | 一次查最多 20 位作者的资料和粉丝数，逐个标明结果。只按成功的不同作者收费，有单次最低价。 | 每条 $0.00115，一次最多 $0.023 | `douyin.users.batch.get` |

### 热榜和搜索词

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [抖音热榜](https://dataxapi.com/zh/apis/douyin/trends/list/?ref=gh-douyin-api) | 取抖音的热点榜单：热搜榜、实时上升热点、话题热榜、热门搜索词或音乐榜，带名次和热度。 | $0.002 一次 | `douyin.trends.list` |
| [抖音搜索框联想词](https://dataxapi.com/zh/apis/douyin/keywords/related/?ref=gh-douyin-api) | 按关键词取抖音搜索框里输入这个词时给的联想词（下拉补全），按抖音列出的顺序排，一次约 10 个。只有词和名次，没有指数。 | $0.02 一次 | `douyin.keywords.related` |
| [抖音热词上榜历史](https://dataxapi.com/zh/apis/douyin/trends/history/list/?ref=gh-douyin-api) | 回看最近 1 至 168 小时的热词，默认 24 小时。每次最多 300 个词，给出首末上榜时间、采样次数和峰值，长时段可能不全。 | $0.002 一次 | `douyin.trends.history.list` |

### 直播

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [抖音直播搜索](https://dataxapi.com/zh/apis/douyin/lives/search/?ref=gh-douyin-api) | 按抖音号或昵称找主播，看此刻是否在直播：账号编号、抖音号、昵称、头像、粉丝数、是否在播，在播的给直播的房间编号和标题。按内容词（如“游戏”）一般搜不到。 | $0.02 一次 | `douyin.lives.search` |
| [抖音直播间状态](https://dataxapi.com/zh/apis/douyin/live/rooms/get/?ref=gh-douyin-api) | 用直播间网址里的数字查这个抖音直播间：是否开播、标题、主播和在线人数。 | $0.002 一次 | `douyin.live.rooms.get` |

### 音乐

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [抖音音乐搜索](https://dataxapi.com/zh/apis/douyin/music/search/?ref=gh-douyin-api) | 按歌名、歌手或风格搜抖音音乐，一页约 10 首：音乐编号、名字、作者、时长、音频文件地址（多为 MP3）、封面、用它发过作品的人数、抖音是否把它标为商用音乐、是不是视频原声。 | $0.02 一次 | `douyin.music.search` |
| [抖音音乐详情（背景音乐 MP3 和使用人数）](https://dataxapi.com/zh/apis/douyin/music/get/?ref=gh-douyin-api) | 按音乐编号取一首抖音音乐：名字、作者、时长、音频文件地址（多为 MP3）、封面、抖音是否把它标为商用音乐（在抖音商用音乐库里）、是不是视频原声，以及用它发过作品的人数。音乐编号在视频的背景音乐里、音乐榜的 id 里。 | $0.002 一次 | `douyin.music.get` |
| [抖音同款音乐作品](https://dataxapi.com/zh/apis/douyin/tracks/videos/list/?ref=gh-douyin-api) | 用音乐编号列出用了这段音乐的抖音视频和图文：文案、作者、点赞、评论、收藏和分享数。 | $0.002 一次 | `douyin.tracks.videos.list` |

### 抖音商城

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/?ref=gh-douyin-api) | 按关键词搜抖音商城的商品，可按综合、销量、价格从低到高或从高到低排：商品编号、标题、卡片价（人民币）、主图、店铺编号，以及这张卡片是普通商品、视频带货还是直播带货（带视频或直播间编号）。 | $0.025 一次 | `douyin.shop.products.search` |
| [抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/?ref=gh-douyin-api) | 按商品编号或商品链接取抖音商城的一件商品：标题、现价和原价（人民币）、已售件数、评价数、主图和详情图、店铺、规格选项、商品属性、保障服务、运费和发货地。 | $0.025 一次 | `douyin.shop.products.get` |
| [抖音商品评价](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/?ref=gh-douyin-api) | 按商品编号或商品链接一页一页取抖音商城一件商品的买家评价，可按综合或最新排，可只看好评、中评、差评、带图视频或有追评的：正文、评价时间、买的规格、晒图、好中差评、有用数、浏览数、追评和商家回复。 | $0.025 一次 | `douyin.shop.products.reviews.list` |

### 抖音 AI 搜索

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [抖音 AI 搜索回答](https://dataxapi.com/zh/apis/douyin/ai_search/get/?ref=gh-douyin-api) | 把问题交给抖音的 AI 搜索，取回回答全文，回答里列出的抖音视频一并给出来源链接。可选31 个省级地区、深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。 | $0.03036 起，选项全开一次最多 $0.0762 | `douyin.ai_search.get` |

### 巨量算数（抖音指数）

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [抖音巨量算数关键词热度趋势](https://dataxapi.com/zh/apis/douyin/index/keywords/history/?ref=gh-douyin-api) | 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数（巨量算数，也就是抖音指数），带本期、上期和去年同期的日均值。指数是平台算出的热度分，不是搜索次数；日期是中国时间（UTC+8）的自然日。 | $0.006 一次 | `douyin.index.keywords.history` |
| [抖音巨量算数关键词热门视频](https://dataxapi.com/zh/apis/douyin/index/videos/search/?ref=gh-douyin-api) | 按关键词取巨量算数给出的约 20 条高指数视频：文案、链接、作者昵称、点赞数、视频指数和分类。只有一页；没有作者编号和发布时间，要这些用视频详情接口。 | $0.002 一次 | `douyin.index.videos.search` |
| [抖音巨量算数关联词](https://dataxapi.com/zh/apis/douyin/index/keywords/related/?ref=gh-douyin-api) | 按一个关键词取它在抖音上某一周的关联词（巨量算数）：搜索里一起出现的词和内容里一起出现的词，各带相关度、相关度名次、搜索指数和综合指数。指数是平台算出的热度分，不是搜索次数。 | $0.002 一次 | `douyin.index.keywords.related` |
| [抖音巨量算数实时热点](https://dataxapi.com/zh/apis/douyin/index/trends/list/?ref=gh-douyin-api) | 取巨量算数的实时热点榜或飙升热点榜，各约 30 条：名次、热点名称、热点指数、相关视频数、播放数和分类。热点指数是平台算出的热度分，不是搜索次数。 | $0.002 一次 | `douyin.index.trends.list` |
| [抖音巨量算数达人粉丝画像](https://dataxapi.com/zh/apis/douyin/index/creators/audience/get/?ref=gh-douyin-api) | 按抖音账号的数字编号取巨量算数给的粉丝画像：性别、年龄、省份、城市、城市等级、手机品牌、兴趣各段的占比。不限星图达人，只给占比，不给人数。 | $0.002 一次 | `douyin.index.creators.audience.get` |
| [抖音巨量算数品牌指数趋势](https://dataxapi.com/zh/apis/douyin/index/brands/history/?ref=gh-douyin-api) | 按品牌名和起止日期，取这个品牌在抖音上逐日的搜索指数、内容指数和传播指数（巨量算数）。指数是平台算出的分，不是次数；日期是中国时间（UTC+8）的自然日。 | $0.002 一次 | `douyin.index.brands.history` |
| [抖音巨量算数品牌指数对比](https://dataxapi.com/zh/apis/douyin/index/brands/metrics/?ref=gh-douyin-api) | 按品牌名和起止日期，取这个品牌在抖音上搜索指数、内容指数、传播指数的日均值（巨量算数），并带同行业全部品牌和前 3、5、10、15、30 名品牌的均值作参照。指数是平台算出的分，不是次数。 | $0.002 一次 | `douyin.index.brands.metrics` |
| [抖音巨量算数达人热门视频](https://dataxapi.com/zh/apis/douyin/index/creators/videos/list/?ref=gh-douyin-api) | 按抖音账号的数字编号和起止日期（最多 30 天），取巨量算数给的这个账号的热门视频，最多 20 条，按点赞数从高到低：文案、链接、发布日期、各项互动数和带来的新增粉丝数。实测平台给的都是截止日期前最后一两天发布的视频，不是整段时间里最热的；要看哪一天就把截止日期设到那一天。只有一页，没有播放数。 | $0.002 一次 | `douyin.index.creators.videos.list` |
| [抖音巨量算数达人核心指标](https://dataxapi.com/zh/apis/douyin/index/creators/metrics/?ref=gh-douyin-api) | 按抖音账号的数字编号取巨量算数给的达人核心指标：最近一周和最近一个月平均每天新增的点赞、分享、评论数和平台口径的涨粉数，以及各自和上一个周期相比的变化比例。涨粉数不是粉丝净增，比按粉丝增减算出来的大。平台没有数据的账号（各项全是 0）返回“不存在”。 | $0.002 一次 | `douyin.index.creators.metrics` |
| [抖音巨量算数关键词人群画像](https://dataxapi.com/zh/apis/douyin/index/keywords/audience/get/?ref=gh-douyin-api) | 按关键词和起止日期，取抖音上关注这个词的人群画像（巨量算数）：按年龄、性别、省份、城市、城市等级、兴趣各分一组，每组带占比和 TGI。 | $0.002 一次 | `douyin.index.keywords.audience.get` |

### 星图（达人数据和报价）

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [抖音星图达人搜索](https://dataxapi.com/zh/apis/douyin/xingtu/creators/search/?ref=gh-douyin-api) | 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号、昵称、所在地、内容类目、粉丝数；完整档另有植入和定制视频报价、预期 CPM（元）、预估播放数、近 30 天互动率、完播率和播放中位数、电商带货等级、性别和内容标签。其他星图接口要的达人编号从这里取。 | $0.004 一次 | `douyin.xingtu.creators.search` |
| [抖音星图达人传播数据](https://dataxapi.com/zh/apis/douyin/xingtu/creators/metrics/?ref=gh-douyin-api) | 按星图达人编号取这位抖音达人近 30 天或 90 天视频的传播数据：视频数、播放中位数、平均点赞评论分享、互动率、完播率、预期千次播放成本和单次互动成本（人民币元）。数据算的是全部视频，平台不单给商单视频的数。 | $0.004 一次 | `douyin.xingtu.creators.metrics` |
| [抖音星图达人商业报价](https://dataxapi.com/zh/apis/douyin/xingtu/creators/rates/get/?ref=gh-douyin-api) | 按星图达人编号取这位达人各种合作形式的报价和结算方式。 | $0.04 一次 | `douyin.xingtu.creators.rates.get` |
| [抖音星图达人资料](https://dataxapi.com/zh/apis/douyin/xingtu/creators/get/?ref=gh-douyin-api) | 按星图达人编号取这位抖音达人在星图上的资料：昵称、所在地、内容类目、粉丝数、性别；取一个时带抖音账号编号、抖音号、签约机构和内容标签，一次取多个（最多 50 个）时带植入和定制视频报价、预期 CPM（元）和预估播放数。 | $0.004 一次 | `douyin.xingtu.creators.get` |
| [抖音星图达人粉丝画像](https://dataxapi.com/zh/apis/douyin/xingtu/creators/audience/get/?ref=gh-douyin-api) | 按星图达人编号取这位抖音达人的粉丝画像：性别、年龄、省份、城市、城市等级、兴趣、设备、人群、消费品类和消费金额各段的粉丝数和占比。 | $0.004 一次 | `douyin.xingtu.creators.audience.get` |
| [抖音星图达人作品表现](https://dataxapi.com/zh/apis/douyin/xingtu/creators/videos/list/?ref=gh-douyin-api) | 按星图达人编号取一页这位抖音达人的视频，从新到旧，带星图给的表现数据：播放数、点赞数、完播率、互动率、时长。商单和日常视频都在里面，平台不标哪条是商单，也不能只取商单视频。 | $0.004 一次 | `douyin.xingtu.creators.videos.list` |
| [抖音星图达人内容热词](https://dataxapi.com/zh/apis/douyin/xingtu/creators/keywords/get/?ref=gh-douyin-api) | 按星图达人编号取星图从这位抖音达人少量近期视频里提出的词，约 20 个，每个带出现次数（通常只有个位数）。这些词常常只来自一两条视频，可能是一条商单：实测一个新闻媒体号返回的全是护肤品词。它不代表达人的整体内容，看内容方向请用星图内容分布接口。 | $0.002 一次 | `douyin.xingtu.creators.keywords.get` |
| [抖音星图达人星图指数](https://dataxapi.com/zh/apis/douyin/xingtu/creators/scores/get/?ref=gh-douyin-api) | 按星图达人编号取星图给这位抖音达人打的六项指数：星图指数（综合）和传播、种草、转化、合作、性价比五个分项，每项带得分、同类达人的平均分、名次和名次排在前多大比例。 | $0.008 一次 | `douyin.xingtu.creators.scores.get` |
| [抖音星图达人内容分布](https://dataxapi.com/zh/apis/douyin/xingtu/creators/content_mix/get/?ref=gh-douyin-api) | 按星图达人编号取这位抖音达人近期视频的内容分类分布：每一类的视频数和占比。用来看这位达人的内容是不是集中在某个品类。 | $0.004 一次 | `douyin.xingtu.creators.content_mix.get` |
| [抖音星图达人转化能力](https://dataxapi.com/zh/apis/douyin/xingtu/creators/conversion/get/?ref=gh-douyin-api) | 按星图达人编号取这位抖音达人带货视频的转化数据：相关视频数、播放中位数、推荐商品数，和销售额、千次播放成交额、商品价格、点击成本、组件点击次数、点击率各自所在的区间，以及带货品类。区间是平台给的文字，不是精确值；实测多数达人（包括电商等级 L4 的带货达人）各项区间都是空的（null），没有带货数据的达人返回“不存在”。 | $0.004 一次 | `douyin.xingtu.creators.conversion.get` |
| [抖音星图营销活动日历](https://dataxapi.com/zh/apis/douyin/xingtu/campaigns/list/?ref=gh-douyin-api) | 按起止时间取星图营销日历上的活动：平台大事件、电商节点、情绪节点、创意营销、行业活动，每个带名称、介绍、类型、进行到哪一步、招商期和活动期。一次给全，不翻页。 | $0.004 一次 | `douyin.xingtu.campaigns.list` |
| [抖音星图视频数据报告（播放量、完播率）](https://dataxapi.com/zh/apis/douyin/xingtu/videos/get/?ref=gh-douyin-api) | 按视频编号或链接取星图对一条抖音视频的数据报告：播放量和各项互动数，加上完播率、互动率、时长、作者粉丝数和作者的星图达人编号（可接着查这位达人的报价和传播数据）。星图收录的视频才有（多是星图达人的视频）。 | $0.004 一次 | `douyin.xingtu.videos.get` |
| [抖音星图达人粉丝画像（备用版）](https://dataxapi.com/zh/apis/douyin/xingtu/backup/creators/audience/get/?ref=gh-douyin-api) | 抖音星图达人粉丝画像的备用版，原接口取不到时改调：参数和返回相同，价格更高。 | $0.04 一次 | `douyin.xingtu.backup.creators.audience.get` |

### 备用版：原接口取不到时改调

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [抖音用户视频（备用版）](https://dataxapi.com/zh/apis/douyin/backup/users/videos/list/?ref=gh-douyin-api) | 抖音用户视频的备用版，原接口取不到时改调：参数和返回相同，价格更高。 | $0.03 一次 | `douyin.backup.users.videos.list` |
| [抖音视频搜索（备用版）](https://dataxapi.com/zh/apis/douyin/backup/videos/search/?ref=gh-douyin-api) | 抖音视频搜索的备用版，原接口取不到时改调：参数和返回相同，价格更高。 | $0.03 一次 | `douyin.backup.videos.search` |

## 接进 AI（MCP）

一条命令接好的办法在[上面](#让-ai-直接用一条命令接好)。要自己配，先拿 Key。Claude Code：

```bash
claude mcp add --transport http --scope user dataxapi https://api.dataxapi.com/mcp --header "Authorization: Bearer $DATAXAPI_API_KEY"
```

Cursor、Cherry Studio、WorkBuddy 等支持远程 MCP 的客户端：

```json
{
  "mcpServers": {
    "dataxapi": {
      "url": "https://api.dataxapi.com/mcp",
      "headers": {
        "Authorization": "Bearer dx_..."
      }
    }
  }
}
```

接上以后直接用中文问，比如：帮我看看“露营”最近一个月在抖音的热度，再列出点赞最多的 10 条视频。AI 花钱前可以先免费查接口和价格。也可以装成技能：`npx skills add data-x-api/skills`。

## 常见问题

### 抖音数据怎么采集？创作者中心、开放平台、爬虫、数据接口怎么选

5 种办法：自己账号的数据在抖音创作者中心看；开放平台只给授权账号自己的数据；关键词和品牌的热度在巨量算数看；别人的公开视频、评论和账号，量大或要定期取，就自己写爬虫或用数据接口。用 DataXAPI，一条视频的数据 $0.002，一页 20 条评论 $0.002，不用你的抖音账号。DataXAPI 有多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

完整说明：https://dataxapi.com/zh/answers/how-to-collect-douyin-data/?ref=gh-douyin-api

### 抖音评论怎么批量导出，挖用户需求

先列出视频，一页页取每条的评论，把表交给 AI 按需求归类。取一个账号的一页视频，再取这 20 条各 5 页评论，共 101 次调用，每次 $0.002，$0.202，约 2,000 条评论。DataXAPI 有多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

完整说明：https://dataxapi.com/zh/answers/export-douyin-comments-user-needs/?ref=gh-douyin-api

### 抖音开放平台能查别人的视频和评论吗

基本不能。它的视频数据接口要用户授权、权限要审核，看的是授权账号自己发布内容的数据。要查任意公开的视频、账号或评论，开发者一般用第三方数据接口。DataXAPI 有多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

完整说明：https://dataxapi.com/zh/answers/douyin-open-platform-api/?ref=gh-douyin-api

### 巨量星图有 API 接口吗？官方接口能查什么，查别的达人怎么办

2 种接口：巨量引擎开放平台的星图接口要账户授权，只查星图客户自己的任务、订单和投后报表；要按条件查任意达人的报价、粉丝画像和数据，用 DataXAPI 的 11 个读达人和视频的星图接口，达人搜索一页 $0.004，不用授权。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/douyin-xingtu-api/?ref=gh-douyin-api

### 巨量算数关键词指数是什么、能拿到什么？

巨量算数是巨量引擎的内容消费趋势工具，关键词指数是它给一个词按天打的分：搜索指数和综合指数，都是分数，不是次数。DataXAPI 能取抖音端的逐日指数、关联词、搜索人群画像和热点榜，不用登录巨量算数。DataXAPI 有多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

完整说明：https://dataxapi.com/zh/answers/what-is-douyin-keyword-index-ocean-engine/?ref=gh-douyin-api

### 抖音视频的播放地址（下载链接）怎么用 API 拿到？

用抖音视频详情接口 douyin.videos.get，传视频编号或链接，返回的 ext.video_url 就是视频的播放地址，一次 $0.002；视频搜索和账号作品列表返回的每条视频也带这个地址。地址会过期，拿到后尽快用。DataXAPI 有多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

完整说明：https://dataxapi.com/zh/answers/douyin-video-play-url-api/?ref=gh-douyin-api

### 要不要抖音账号、Cookie 或扫码？

不要。只要一把 DataXAPI Key，不碰你的账号，也就不存在账号被风控的问题。

### 和抖音开放平台有什么不同？

开放平台给的是授权给你的账号自己的数据，要申请资质；这里读的是任何人都能看到的公开数据，不用申请。

### 调用出错扣钱吗？

不扣。每次返回里的 `meta.billing.amount` 写明这次扣了多少（美元）。

### 抖音指数是搜索次数吗？

不是。是平台算出的热度分，适合和自己的过去比、和另一个词比。日期是中国时间（UTC+8）的自然日，平台每天的数要晚一到两天才出。

### 为什么只有一个接口有播放数？

抖音只给作者本人看播放数，多数接口拿不到；“抖音视频播放量”这个接口专门读它。

### 怎么翻页？

列表接口一次返回一页，把返回里的 `page.next_cursor` 作为 `cursor` 传回去取下一页，每一页单独计费。

## 相关仓库

- [social-media-monitor](https://github.com/data-x-api/social-media-monitor)：每天自动盯抖音同行账号、关键词和作品，有新的、涨得快的推到飞书、企业微信、钉钉
- [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts)：一批视频链接或一个博主最近 N 条，批量转成逐字稿，可以和小红书、B 站混着贴
- [douyin-index-api](https://github.com/data-x-api/douyin-index-api)：抖音指数和关联词导出 CSV 的完整小工具
- [social-media-export](https://github.com/data-x-api/social-media-export)：按关键词批量导出 15 个平台的帖子和评论，存成 CSV、JSON，断了接着取
- [hot-search-archive](https://github.com/data-x-api/hot-search-archive)：微博热搜历史，连同抖音、知乎、B 站、快手的热榜：每天存档，可以直接下载
- [xiaohongshu-mcp-no-login](https://github.com/data-x-api/xiaohongshu-mcp-no-login)：不用登录的小红书 MCP
- [xiaohongshu-douyin-influencer-rates](https://github.com/data-x-api/xiaohongshu-douyin-influencer-rates)：小红书、抖音达人报价批量查：按类目、粉丝数、报价找，存成 CSV
- [viral-video-finder](https://github.com/data-x-api/viral-video-finder)：给一个关键词找低粉爆款：粉丝不多却火了的内容，按赞是粉丝的几倍排
- 其他平台的接口：[小红书](https://github.com/data-x-api/xiaohongshu-api)、[公众号和微信](https://github.com/data-x-api/wechat-api)、[视频号](https://github.com/data-x-api/wechat-channels-api)、[微博](https://github.com/data-x-api/weibo-api)、[B站](https://github.com/data-x-api/bilibili-api)、[知乎](https://github.com/data-x-api/zhihu-api)、[快手](https://github.com/data-x-api/kuaishou-api)、[AI 回答](https://github.com/data-x-api/ai-answers-api)、[电商](https://github.com/data-x-api/ecommerce-data-api)、[TikTok](https://github.com/data-x-api/tiktok-api)、[X（推特）](https://github.com/data-x-api/x-twitter-api)、[YouTube](https://github.com/data-x-api/youtube-api)、[Reddit](https://github.com/data-x-api/reddit-api)、[Instagram](https://github.com/data-x-api/instagram-api)、[广告库](https://github.com/data-x-api/ad-library-api)
- [全部教程和问答](https://github.com/data-x-api/dataxapi/tree/main/docs/zh)

## License

MIT

<sub>接口和价格取自 DataXAPI 的目录 b69f90945cac4a0f、价格版本 202；以 [dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-douyin-api) 为准。</sub>
