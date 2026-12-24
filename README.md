# 抖音数据接口（Douyin API）：视频、评论、账号、热榜、巨量算数、星图

**抖音数据 API · 抖音评论采集 · 抖音视频播放量 · 抖音用户主页 · 抖音热搜榜 · 抖音指数（巨量算数）· 星图达人数据**

这个仓库是 [DataXAPI](https://dataxapi.com/zh/?ref=gh-douyin-api) 的抖音接口说明和能直接跑的脚本：54 个接口，一把 Key，按次付费，$0.00115 起，**出错不收费**。不用登录平台账号，不用 Cookie，不开浏览器。

[免费拿 Key：试用最多 333 次，不用绑卡](https://dataxapi.com/zh/signin/?button=gh-douyin-api) · [全部接口文档](https://dataxapi.com/zh/apis/?ref=gh-douyin-api) · [接进 AI（MCP）](#接进-aimcp) · [English](#english)

最低充 $10，余额不过期；支持支付宝、微信支付和银行卡。

## 最常用的接口

DataXAPI 的客户近 30 天里调用最多的几个，从多到少：

| 接口 | 拿到什么 | 价格 |
|---|---|---|
| [抖音视频搜索](https://dataxapi.com/zh/apis/douyin/videos/search/?ref=gh-douyin-api) | 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数。 | $0.02 一次 |
| [抖音视频评论](https://dataxapi.com/zh/apis/douyin/videos/comments/list/?ref=gh-douyin-api) | 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间。 | $0.002 一次 |
| [抖音视频播放量](https://dataxapi.com/zh/apis/douyin/videos/metrics/?ref=gh-douyin-api) | 按视频编号取一条抖音视频此刻的数字：播放数、点赞数。 | $0.002 一次 |
| [抖音视频详情](https://dataxapi.com/zh/apis/douyin/videos/get/?ref=gh-douyin-api) | 按视频编号或链接取一条抖音视频或图文：文案、作者、互动数、发布时间。 | $0.002 一次 |
| [抖音用户视频](https://dataxapi.com/zh/apis/douyin/users/videos/list/?ref=gh-douyin-api) | 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间。 | $0.002 一次 |
| [抖音用户资料](https://dataxapi.com/zh/apis/douyin/users/get/?ref=gh-douyin-api) | 按账号编号或主页链接取抖音用户资料：显示名、抖音号、简介、粉丝数、关注数、作品数、获赞总数、是否认证；完整档另有认证说明、是不是企业或店铺认证（蓝 V）、主页有没有商品橱窗、能不能直播带货、是否正在直播和直播间编号。 | $0.002 一次 |
| [抖音用户搜索](https://dataxapi.com/zh/apis/douyin/users/search/?ref=gh-douyin-api) | 按搜索词取一页抖音账号：账号编号、显示名、头像、粉丝数、作品数、获赞总数。 | $0.002 一次 |
| [抖音巨量算数关键词热度趋势](https://dataxapi.com/zh/apis/douyin/index/keywords/history/?ref=gh-douyin-api) | 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数（巨量算数，也就是抖音指数），带本期、上期和去年同期的日均值。指数是平台算出的热度分，不是搜索次数；日期是中国时间（UTC+8）的自然日。 | $0.006 一次 |

## 全部 54 个接口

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
| [抖音评论回复](https://dataxapi.com/zh/apis/douyin/comments/replies/list/?ref=gh-douyin-api) | 按评论编号和它所在的视频编号取一页这条评论下的回复：正文、回复者、点赞数、发布时间。 | $0.002 一次 | `douyin.comments.replies.list` |
| [抖音话题视频](https://dataxapi.com/zh/apis/douyin/hashtags/videos/list/?ref=gh-douyin-api) | 按话题编号取一页带这个话题的抖音视频，可按综合、最多点赞或最新发布排序：文案、作者、互动数、发布时间。 | $0.002 一次 | `douyin.hashtags.videos.list` |
| [抖音达人互动与粉丝趋势](https://dataxapi.com/zh/apis/douyin/users/history/?ref=gh-douyin-api) | 按抖音账号的数字编号取最近 7 天或 30 天的变化（巨量算数）：净增粉丝、新增点赞、评论、分享和发布数，各自和上一个周期相比的变化比例，以及现在的总数；一次最多 5 个账号。给的是一个周期的合计，不是逐日序列。 | $0.002 一次 | `douyin.users.history` |
| [抖音视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/douyin/videos/transcript/get/?ref=gh-douyin-api) | 给一条抖音视频的链接、分享文案或编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同标题、作者和时长；可以区分说话人。每次收费，识别语音的另按视频分钟数收，没人说话不收。5 分钟以内的视频直接返回文字；超过 5 分钟、2 小时以内的先回一个凭证（job），过一会儿带着它再调这个接口取文字，按实际分钟数收，只在取到文字时收。 | $0.002 一次，另按视频每分钟 $0.0038 | `douyin.videos.transcript.get` |
| [抖音相关视频](https://dataxapi.com/zh/apis/douyin/videos/related/?ref=gh-douyin-api) | 按视频编号取抖音在这条视频旁边推荐的一批相关视频：文案、作者、互动数。推荐结果每次可能不同。 | $0.002 一次 | `douyin.videos.related` |
| [抖音话题搜索](https://dataxapi.com/zh/apis/douyin/hashtags/search/?ref=gh-douyin-api) | 按搜索词取一页抖音话题（挑战）：话题编号、名称、简介、播放数、参与人数。拿到编号后可以取话题下的视频。 | $0.02 一次 | `douyin.hashtags.search` |
| [抖音无水印视频和图片下载地址](https://dataxapi.com/zh/apis/douyin/videos/media/get/?ref=gh-douyin-api) | 给一条抖音视频或图文的编号、链接或分享口令，返回它的全部文件地址：无水印视频的各档清晰度（另给一个平台的播放跳转地址）、封面、背景音乐、图文每张图的 JPEG 和实况图视频。地址不用带请求头，签名里写了过期时间的都给出 expires_at，过期了再调一次即可。 | $0.002 一次 | `douyin.videos.media.get` |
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

## 真实返回长什么样

**抖音巨量算数关键词热度趋势**（`douyin.index.keywords.history`，参数 `{"since":"2026-09-01T00:00:00Z","until":"2026-09-30T00:00:00Z","keywords":["咖啡","CityWalk"]}`），录下的真实返回，个人信息换成了 …：

```json
{
  "data": {
    "items": [
      {
        "keyword": "咖啡",
        "points": [
          {
            "date": "2026-09-01T00:00:00Z",
            "search_index": 4542097,
            "composite_index": 1627826
          },
          {
            "date": "2026-09-02T00:00:00Z",
            "search_index": 4430237,
            "composite_index": 1603543
          },
          {
            "date": "2026-09-03T00:00:00Z",
            "search_index": 4439049,
            "composite_index": 1606224
          }
        ]
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 2
  }
}
```

**抖音视频播放量**（`douyin.videos.metrics`，参数 `{"id":"7694940173372575014"}`），录下的真实返回，个人信息换成了 …：

```json
{
  "data": {
    "item": {
      "id": "…",
      "metrics": {
        "likes": 171024,
        "views": 7234165
      }
    }
  }
}
```

每个接口都是同一种结构：列表在 `data.items`，单个在 `data.item`，下一页用 `page.next_cursor`，这次扣了多少在 `meta.billing.amount`，平台不给的字段为 `null` 并在 `meta.unavailable` 里写明。

## 快速开始

1. [拿一把 Key](https://dataxapi.com/zh/signin/?button=gh-douyin-api)（`dx_` 开头），放进环境变量：`export DATAXAPI_API_KEY=dx_...`
2. 调一次接口：

```bash
curl -G "https://api.dataxapi.com/v1/douyin/videos/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'query=露营'
```

3. 或者跑 `examples/` 里的脚本。只用 Python 标准库（3.9 以上）；不加 `--yes` 只报价、不调用，加了才真跑，跑完告诉你实际花了多少：

| 脚本 | 做什么 | 先看要花多少 |
|---|---|---|
| [quickstart.py](examples/quickstart.py) | 按关键词搜视频，存成 CSV（文案、作者、点赞、评论、分享、收藏） | `cd examples && python3 quickstart.py 露营装备 --pages 2` |
| [keyword_index_csv.py](examples/keyword_index_csv.py) | 1 到 5 个关键词的抖音指数（巨量算数），每天一行导出 CSV | `cd examples && python3 keyword_index_csv.py 咖啡 露营 --since 2026-10-01 --until 2026-10-31` |
| [video_metrics_csv.py](examples/video_metrics_csv.py) | 一批视频链接，导出此刻的播放数和点赞数 | `cd examples && python3 video_metrics_csv.py links.txt` |
| [search_updates.py](examples/search_updates.py) | 同词查抖音视频和小红书笔记，列出新发布、首次看到的旧帖与未查完的页（[中英说明和离线演示 / Guide](examples/search_updates.md)） | `cd examples && python3 search_updates.py 咖啡 --max-spend 0.04` |

更完整的小工具：

- [data-x-api/social-media-monitor](https://github.com/data-x-api/social-media-monitor)：每天自动盯抖音同行账号、关键词和作品，有新的、涨得快的推到飞书、企业微信、钉钉
- [data-x-api/bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts)：一批视频链接或一个博主最近 N 条，批量转成逐字稿，可以和小红书、B 站混着贴
- [data-x-api/douyin-index-api](https://github.com/data-x-api/douyin-index-api)：抖音指数和关联词导出 CSV 的完整小工具

## 接进 AI（MCP）

Claude Code：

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

接上以后直接用中文问，比如“帮我看看这个关键词最近一个月在抖音上的热度”。AI 花钱前可以先免费查接口和价格。也可以装成技能：`npx skills add data-x-api/skills`。

## 常见问题

**要不要抖音账号、Cookie 或扫码？**

不要。只要一把 DataXAPI Key，不碰你的账号，也就不存在账号被风控的问题。

**和抖音开放平台有什么不同？**

开放平台给的是授权给你的账号自己的数据，要申请资质；这里读的是任何人都能看到的公开数据，不用申请。

**调用出错扣钱吗？**

不扣。每次返回里的 `meta.billing.amount` 写明这次扣了多少（美元）。

**抖音指数是搜索次数吗？**

不是。是平台算出的热度分，适合和自己的过去比、和另一个词比。日期是中国时间（UTC+8）的自然日，平台每天的数要晚一到两天才出。

**为什么只有一个接口有播放数？**

抖音只给作者本人看播放数，多数接口拿不到；“抖音视频播放量”这个接口专门读它。

**怎么翻页？**

列表接口一次返回一页，把返回里的 `page.next_cursor` 作为 `cursor` 传回去取下一页，每一页单独计费。

## English

The Douyin API from DataXAPI searches Douyin (the Chinese TikTok) videos by keyword and reads any public account, video, comment thread or hot list as JSON. It also has the Douyin trend index (巨量算数) and Xingtu (星图) creator rates. There are 54 endpoints from $0.002 a call, and you need no Douyin account, Chinese phone number or cookie. Errors are not charged.

[Get a key](https://dataxapi.com/signin/?button=gh-douyin-api) (free trial of up to 333 calls, no card) · [All endpoints](https://dataxapi.com/apis/?ref=gh-douyin-api) · [Prices](https://dataxapi.com/prices.json?ref=gh-douyin-api)

### All 54 endpoints

#### Videos, accounts and comments

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin video search](https://dataxapi.com/apis/douyin/videos/search/?ref=gh-douyin-api) | Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption, author with follower count, engagement counts. | $0.02 a call | `douyin.videos.search` |
| [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list/?ref=gh-douyin-api) | Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted. | $0.002 a call | `douyin.videos.comments.list` |
| [Douyin video play count](https://dataxapi.com/apis/douyin/videos/metrics/?ref=gh-douyin-api) | Get a Douyin video's counts as of now, by its ID: plays and likes. | $0.002 a call | `douyin.videos.metrics` |
| [Douyin video detail](https://dataxapi.com/apis/douyin/videos/get/?ref=gh-douyin-api) | Get one Douyin video or image post by ID or link: caption, author, engagement counts, time posted. | $0.002 a call | `douyin.videos.get` |
| [Douyin user videos](https://dataxapi.com/apis/douyin/users/videos/list/?ref=gh-douyin-api) | Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted. | $0.002 a call | `douyin.users.videos.list` |
| [Douyin user profile](https://dataxapi.com/apis/douyin/users/get/?ref=gh-douyin-api) | Get a Douyin user's profile by account ID or profile link: name, handle, bio, follower, following and post counts, total likes, verification; in the full view also what the badge says, whether it is an organisation's or shop's (blue V), whether the profile has a product showcase, whether the account may sell live, and whether it is live now, with the room's ID. | $0.002 a call | `douyin.users.get` |
| [Douyin user search](https://dataxapi.com/apis/douyin/users/search/?ref=gh-douyin-api) | Search Douyin accounts by terms, a page at a time: account ID, display name, avatar, follower count, post count, total likes. | $0.002 a call | `douyin.users.search` |
| [Douyin trending videos](https://dataxapi.com/apis/douyin/videos/trending/?ref=gh-douyin-api) | Get a Douyin video board for the last day: breakouts from small accounts, highest like rate, highest completion rate or highest follow rate, with plays, likes and the author's follower count. | $0.002 a call | `douyin.videos.trending` |
| [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/?ref=gh-douyin-api) | Get a page of the replies under a Douyin comment, by the comment's ID and its video's ID: text, replier, likes, time posted. | $0.002 a call | `douyin.comments.replies.list` |
| [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/?ref=gh-douyin-api) | Get a page of Douyin videos under a hashtag, by the hashtag's ID, in the platform's order, most liked first or newest first: caption, author, engagement counts, time posted. | $0.002 a call | `douyin.hashtags.videos.list` |
| [Douyin creator engagement and follower trends](https://dataxapi.com/apis/douyin/users/history/?ref=gh-douyin-api) | Get how a Douyin account's numbers moved over the last 7 or 30 days, by its numeric ID, from the platform's own index tool: net new followers, new likes, comments, shares and posts, each as a ratio against the period before, and the totals now; up to five accounts in one request. It is one period's sum, not a day-by-day series. | $0.002 a call | `douyin.users.history` |
| [Douyin video transcript (video to text)](https://dataxapi.com/apis/douyin/videos/transcript/get/?ref=gh-douyin-api) | Give a Douyin video's link, share text or ID and get what is said in it: the whole text, each sentence with its start and end time, and ready SRT subtitles, with the title, author and length; speakers can be told apart. Charged a call, plus by the minute of video when its speech is recognised. A video of up to 5 minutes comes back as text; one over 5 minutes and up to 2 hours is answered at once with a job: call again with it a little later for the text, charged by its actual minutes and only when the text is delivered. | $0.002 a call, plus $0.0038 a minute of video | `douyin.videos.transcript.get` |
| [Douyin related videos](https://dataxapi.com/apis/douyin/videos/related/?ref=gh-douyin-api) | Get the batch of videos Douyin recommends beside a video, by its ID: caption, author, engagement counts. The recommendations may differ from call to call. | $0.002 a call | `douyin.videos.related` |
| [Douyin hashtag search](https://dataxapi.com/apis/douyin/hashtags/search/?ref=gh-douyin-api) | Search Douyin hashtags (challenges) by terms, a page at a time: the hashtag's ID, name, description, views and people taking part. With the ID, list the videos under it. | $0.02 a call | `douyin.hashtags.search` |
| [Douyin video downloader, no watermark](https://dataxapi.com/apis/douyin/videos/media/get/?ref=gh-douyin-api) | Give a Douyin video or image post by ID, link or share text and get the address of every file it has: the video without watermark in each quality (with the platform's play address beside it), the cover, the background music, and each picture of an image post as a JPEG with its live photo video. The addresses need no headers; where a signature says when one expires, expires_at says so, and another call gives new ones. | $0.002 a call | `douyin.videos.media.get` |
| [Douyin posts in bulk](https://dataxapi.com/apis/douyin/videos/batch/get/?ref=gh-douyin-api) | Get authors and engagement for up to 20 posts, with an outcome per input. Pay per distinct post delivered, subject to a minimum. | $0.00115 an item, at most $0.023 a call | `douyin.videos.batch.get` |
| [Douyin creator profiles in bulk](https://dataxapi.com/apis/douyin/users/batch/get/?ref=gh-douyin-api) | Get up to 20 creator profiles and follower counts with an outcome per input. Pay per distinct creator delivered, subject to a minimum. | $0.00115 an item, at most $0.023 a call | `douyin.users.batch.get` |

#### Hot lists and search terms

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list/?ref=gh-douyin-api) | Get a Douyin hot list: hot searches, rising topics, topic ranking, top search terms or the music chart, with rank and heat. | $0.002 a call | `douyin.trends.list` |
| [Douyin search suggestions](https://dataxapi.com/apis/douyin/keywords/related/?ref=gh-douyin-api) | Get the suggestions Douyin's search box lists as a keyword is typed into it (autocomplete), in the order it lists them, about 10 at a time. The words and their places only, with no index. | $0.02 a call | `douyin.keywords.related` |
| [Douyin trending keyword history](https://dataxapi.com/apis/douyin/trends/history/list/?ref=gh-douyin-api) | Look back 1 to 168 hours (default 24) for first and last sightings, sample counts and peaks. Up to 300 keywords, so longer periods may be incomplete. | $0.002 a call | `douyin.trends.history.list` |

#### Live

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin live search](https://dataxapi.com/apis/douyin/lives/search/?ref=gh-douyin-api) | Find Douyin streamers by Douyin ID or nickname and whether they are live right now: account ID, Douyin ID, nickname, avatar, followers, whether live, and while live the room's ID and title. A topic word (games, say) usually finds nothing. | $0.02 a call | `douyin.lives.search` |
| [Douyin live room status](https://dataxapi.com/apis/douyin/live/rooms/get/?ref=gh-douyin-api) | Check a Douyin live room by the number in its address: whether it is live, title, host and viewers. | $0.002 a call | `douyin.live.rooms.get` |

#### Music

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin music search](https://dataxapi.com/apis/douyin/music/search/?ref=gh-douyin-api) | Search Douyin music by song, performer or style, about 10 a page: ID, name, author, length, the address of its audio file (mostly an MP3), cover, how many people have posted with it, whether Douyin marks it as commercial music, and whether it is a video's original sound. | $0.02 a call | `douyin.music.search` |
| [Douyin music detail](https://dataxapi.com/apis/douyin/music/get/?ref=gh-douyin-api) | Get one piece of Douyin music by its ID: name, author, length, the address of its audio file (mostly an MP3), cover, whether Douyin marks it as commercial music (in its commercial music library), whether it is a video's original sound, and how many people have posted with it. The ID is that of a video's background music, or an id of the music chart. | $0.002 a call | `douyin.music.get` |
| [Douyin videos using a sound](https://dataxapi.com/apis/douyin/tracks/videos/list/?ref=gh-douyin-api) | List the Douyin videos and image posts that use a sound: caption, author, likes, comments, saves and shares. | $0.002 a call | `douyin.tracks.videos.list` |

#### Douyin shop

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/?ref=gh-douyin-api) | Search the products of Douyin's shop by keyword, in the platform's order, most sold first, or by price either way: product ID, title, the price the card shows in yuan, main picture, shop ID, and whether the card is a plain product, one sold in a video or one sold in a live stream (with the video's or the room's ID). | $0.025 a call | `douyin.shop.products.search` |
| [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/?ref=gh-douyin-api) | Get a product of Douyin's shop by its ID or link: title, current and original price in yuan, units sold, review count, main and detail pictures, shop, variant options, product properties, buyer protections, shipping and where it ships from. | $0.025 a call | `douyin.shop.products.get` |
| [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/?ref=gh-douyin-api) | Page through the buyers' reviews of a product of Douyin's shop by its ID or link, in the platform's order or newest first, all or only the good, middling, bad, with pictures or video, or followed up: text, time, variant bought, pictures, good or bad, helpful votes, views, follow-ups and the shop's reply. | $0.025 a call | `douyin.shop.products.reviews.list` |

#### Douyin AI search

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get/?ref=gh-douyin-api) | Ask Douyin's AI Search a question and get the full answer, with a link to each Douyin video it lists as a source. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. | From $0.03036, at most $0.0762 with every option | `douyin.ai_search.get` |

#### Trend index (巨量算数)

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin trend-index keyword trends](https://dataxapi.com/apis/douyin/index/keywords/history/?ref=gh-douyin-api) | Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range, from 巨量算数 (the Douyin index), with the daily averages of the period, of the one before and of a year earlier. An index is the platform's score of volume, not a count of searches; days are calendar days in China time (UTC+8). | $0.006 a call | `douyin.index.keywords.history` |
| [Douyin trend-index keyword hot videos](https://dataxapi.com/apis/douyin/index/videos/search/?ref=gh-douyin-api) | Get the roughly 20 high-index videos Douyin's index tool puts forward for a keyword: caption, link, author's display name, likes, video index and category. One page only; the author's ID and the publication time are not given, the video endpoint has them. | $0.002 a call | `douyin.index.videos.search` |
| [Douyin trend-index related keywords](https://dataxapi.com/apis/douyin/index/keywords/related/?ref=gh-douyin-api) | Get the keywords related to a keyword on Douyin in one week, from the platform's own keyword tool: those searched together with it and those that appear with it in content, each with its relevance, its place by relevance, its search index and its composite index. An index is the platform's score of volume, not a count of searches. | $0.002 a call | `douyin.index.keywords.related` |
| [Douyin trend-index live hot topics](https://dataxapi.com/apis/douyin/index/trends/list/?ref=gh-douyin-api) | Get the live topic board or the fastest-rising topic board of Douyin's index tool, about 30 entries each: place, name, topic index, number of related videos, their plays and a category. The topic index is the platform's score of heat, not a count of searches. | $0.002 a call | `douyin.index.trends.list` |
| [Douyin trend-index creator follower profile](https://dataxapi.com/apis/douyin/index/creators/audience/get/?ref=gh-douyin-api) | Get who follows a Douyin account from the platform's own index tool, by the account's numeric ID: the share of each segment by gender, age, province, city, city tier, phone brand and interest. Not limited to marketplace creators; shares only, no head counts. | $0.002 a call | `douyin.index.creators.audience.get` |
| [Douyin trend-index brand trends](https://dataxapi.com/apis/douyin/index/brands/history/?ref=gh-douyin-api) | Get a brand's day-by-day search, content and spread indexes on Douyin over a date range, from the platform's own index tool. An index is the platform's score, not a count; days are calendar days in China time (UTC+8). | $0.002 a call | `douyin.index.brands.history` |
| [Douyin trend-index brand comparison](https://dataxapi.com/apis/douyin/index/brands/metrics/?ref=gh-douyin-api) | Get the daily averages of a brand's search, content and spread indexes on Douyin over a date range, from the platform's own index tool, with the averages of every brand in its industry and of the industry's top 3, 5, 10, 15 and 30 to hold them against. An index is the platform's score, not a count. | $0.002 a call | `douyin.index.brands.metrics` |
| [Douyin trend-index creator top videos](https://dataxapi.com/apis/douyin/index/creators/videos/list/?ref=gh-douyin-api) | Get the videos the platform's own index tool lists as a Douyin account's top videos for a span of up to 30 days, by the account's numeric ID: up to twenty, most liked first, each with caption, link, day published, its engagement counts and followers gained. As recorded, the tool picks from what was published on the last day or two of the span, not from all of it: set the end date to the day you want. One page; no view counts. | $0.002 a call | `douyin.index.creators.videos.list` |
| [Douyin trend-index creator core metrics](https://dataxapi.com/apis/douyin/index/creators/metrics/?ref=gh-douyin-api) | Get a Douyin creator's core figures from the platform's own index tool, by the account's numeric ID: new likes, shares and comments a day and the tool's own count of follows a day, on average over the last week and the last month, each as a ratio against the period before. The follows are not the net gain in followers, and come out larger. An account the tool has nothing on (every figure 0) is answered as not found. | $0.002 a call | `douyin.index.creators.metrics` |
| [Douyin trend-index keyword audience](https://dataxapi.com/apis/douyin/index/keywords/audience/get/?ref=gh-douyin-api) | Get who is behind a keyword on Douyin over a date range, from the platform's own keyword tool: the share and TGI of each age group, gender, province, city, city tier and interest. | $0.002 a call | `douyin.index.keywords.audience.get` |

#### Xingtu creator data and rates (星图)

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin Xingtu creator search](https://dataxapi.com/apis/douyin/xingtu/creators/search/?ref=gh-douyin-api) | Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender, or ordered by expected CPM, lowest first:Xingtu creator ID, name, location, content categories, followers; in the full view also what an integrated and a custom video cost, expected CPMs (in yuan), expected views, the last 30 days' interaction and completion ratios and median views, the e-commerce level, gender and content labels. The creator ID the other Xingtu endpoints take comes from here. | $0.004 a call | `douyin.xingtu.creators.search` |
| [Douyin Xingtu creator metrics](https://dataxapi.com/apis/douyin/xingtu/creators/metrics/?ref=gh-douyin-api) | Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes, comments and shares, engagement and completion ratios, expected cost per thousand views and per interaction (in yuan). The figures are of all the videos: the platform gives none for the sponsored ones alone. | $0.004 a call | `douyin.xingtu.creators.metrics` |
| [Douyin Xingtu creator rate card](https://dataxapi.com/apis/douyin/xingtu/creators/rates/get/?ref=gh-douyin-api) | Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled. | $0.04 a call | `douyin.xingtu.creators.rates.get` |
| [Douyin Xingtu creator profile](https://dataxapi.com/apis/douyin/xingtu/creators/get/?ref=gh-douyin-api) | Get a Douyin creator's profile on Xingtu by Xingtu creator ID: name, location, content categories, followers, gender; one ID also gives the Douyin account ID, handle, agency and content labels, several IDs (up to 50) give what an integrated and a custom video cost, their expected CPMs (in yuan) and the views expected of a video instead. | $0.004 a call | `douyin.xingtu.creators.get` |
| [Douyin Xingtu creator audience](https://dataxapi.com/apis/douyin/xingtu/creators/audience/get/?ref=gh-douyin-api) | Get who follows a Douyin creator, by Xingtu creator ID: followers and share in each segment by gender, age, province, city, city tier, interest, device, consumer group, purchase category and purchase amount. | $0.004 a call | `douyin.xingtu.creators.audience.get` |
| [Douyin Xingtu creator video performance](https://dataxapi.com/apis/douyin/xingtu/creators/videos/list/?ref=gh-douyin-api) | Get a page of a Douyin creator's videos by Xingtu creator ID, newest first, with the figures Xingtu gives for each: views, likes, completion and engagement ratios, length. Sponsored and everyday videos come together: the platform neither marks which are sponsored nor gives the sponsored ones alone. | $0.004 a call | `douyin.xingtu.creators.videos.list` |
| [Douyin Xingtu creator content keywords](https://dataxapi.com/apis/douyin/xingtu/creators/keywords/get/?ref=gh-douyin-api) | Get the words Xingtu takes from a few of a Douyin creator's recent videos, by Xingtu creator ID: about twenty, each with how many times it was counted (usually single digits). They often come from one or two videos, which may be a sponsored one: a news outlet's account was found to return nothing but skincare words. They do not stand for the creator's content as a whole; for that, use the Xingtu content mix endpoint. | $0.002 a call | `douyin.xingtu.creators.keywords.get` |
| [Douyin Xingtu creator index scores](https://dataxapi.com/apis/douyin/xingtu/creators/scores/get/?ref=gh-douyin-api) | Get the six scores Xingtu gives a Douyin creator, by Xingtu creator ID: the overall Xingtu score and those for reach, seeding, conversion, cooperation and value for money, each with the score, the average of comparable creators, the rank and how far from the top that rank is. | $0.008 a call | `douyin.xingtu.creators.scores.get` |
| [Douyin Xingtu creator content mix](https://dataxapi.com/apis/douyin/xingtu/creators/content_mix/get/?ref=gh-douyin-api) | Get what a Douyin creator's recent videos are about, by Xingtu creator ID: the number of videos in each of the marketplace's content categories and their share. It shows whether the creator keeps to one subject. | $0.004 a call | `douyin.xingtu.creators.content_mix.get` |
| [Douyin Xingtu creator conversion](https://dataxapi.com/apis/douyin/xingtu/creators/conversion/get/?ref=gh-douyin-api) | Get how well a Douyin creator's product videos sell, by Xingtu creator ID: videos counted, their median views, products recommended, the bands that sales, sales per thousand views, product price, cost per click, product-link clicks and click rate fall in, and the categories of goods. A band is the platform's text, not an exact figure; for most creators tried, a seller of e-commerce level L4 among them, every band was empty (null), and a creator with no selling figures is answered as not found. | $0.004 a call | `douyin.xingtu.creators.conversion.get` |
| [Douyin Xingtu marketing calendar](https://dataxapi.com/apis/douyin/xingtu/campaigns/list/?ref=gh-douyin-api) | Get the campaigns on Xingtu's marketing calendar over a span of time: platform events, e-commerce and seasonal moments, creative and industry campaigns, each with its name, description, kind, stage, sign-up period and running period. All at once, no paging. | $0.004 a call | `douyin.xingtu.campaigns.list` |
| [Douyin Xingtu video report: plays and completion rate](https://dataxapi.com/apis/douyin/xingtu/videos/get/?ref=gh-douyin-api) | Get Xingtu's report on one Douyin video by ID or link: plays and engagement counts, plus the completion rate, interaction rate, length, the author's followers and the author's Xingtu creator ID (to look up the creator's rates and metrics next). Only for videos Xingtu covers (mostly its creators'). | $0.004 a call | `douyin.xingtu.videos.get` |
| [Douyin Xingtu creator audience (backup)](https://dataxapi.com/apis/douyin/xingtu/backup/creators/audience/get/?ref=gh-douyin-api) | The backup of Douyin Xingtu creator audience, to call when the original cannot serve: the same parameters and result, at a higher price. | $0.04 a call | `douyin.xingtu.backup.creators.audience.get` |

#### Backup versions of the endpoints above

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin user videos (backup)](https://dataxapi.com/apis/douyin/backup/users/videos/list/?ref=gh-douyin-api) | The backup of Douyin user videos, to call when the original cannot serve: the same parameters and result, at a higher price. | $0.03 a call | `douyin.backup.users.videos.list` |
| [Douyin video search (backup)](https://dataxapi.com/apis/douyin/backup/videos/search/?ref=gh-douyin-api) | The backup of Douyin video search, to call when the original cannot serve: the same parameters and result, at a higher price. | $0.03 a call | `douyin.backup.videos.search` |

### Quick start

[Create a key](https://dataxapi.com/signin/?button=gh-douyin-api), then:

```bash
export DATAXAPI_API_KEY=dx_...
curl -G "https://api.dataxapi.com/v1/douyin/videos/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'query=露营'
```

The same call in Python:

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.videos.search(query="露营")
print(result["data"])
```

Every endpoint answers in one shape: a list in `data.items` or one object in `data.item`, the next page in `page.next_cursor`, what the call cost in `meta.billing.amount`. A field the platform does not give is `null` and named in `meta.unavailable`.

### Use it in Claude, Cursor or ChatGPT (MCP)

Claude Code:

```bash
claude mcp add --transport http --scope user dataxapi https://api.dataxapi.com/mcp --header "Authorization: Bearer $DATAXAPI_API_KEY"
```

Cursor, in `~/.cursor/mcp.json`:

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

ChatGPT and Claude on the web or desktop: add a custom connector with the address `https://api.dataxapi.com/mcp` and sign in to DataXAPI when asked. No key to paste.

Then ask in plain words, for example: "What is on the Douyin hot list right now, and which entries are about travel?" Your AI can look up endpoints and prices free before it spends anything.

### Questions

**Do I need a Douyin account?**

No. One DataXAPI key is all you need. You sign up with an email address or a Google account.

**Am I charged when a call fails?**

No, errors are not charged. `meta.billing.amount` in each answer is what that call cost, in US dollars.

**How do I get the next page?**

Where an answer has a `page.next_cursor`, send it back as `cursor` with the same parameters. Each page is a call of its own.

**How is this different from the Douyin Open Platform?**

The [Douyin Open Platform](https://developer.open-douyin.com/docs/resource/zh-CN/developer/join/join-into-developer-platform) is for organisations, and what it reads is the data of a Douyin user who authorises your app: their own profile, fans and posts. DataXAPI reads public data: videos by keyword, any account and its videos, and the comments under a video, with no app to register or review.

**Is the Douyin index a number of searches?**

No. It is a heat score the platform works out, good for comparing a keyword with its own past or with another keyword. Days are in China time (UTC+8), and a day's figure appears one to two days later.

## License

MIT

<sub>接口和价格取自 DataXAPI 的目录 f0fd0221c62c6da0、价格版本 149；以 [dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-douyin-api) 为准。</sub>
