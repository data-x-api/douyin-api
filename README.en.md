# Douyin API: search videos, read comments, play counts, creators, the trend index and Xingtu rates

English | [简体中文](README.md)

The Douyin API from DataXAPI searches Douyin (the Chinese TikTok) videos by keyword and reads any public account, video, comment thread or hot list as JSON. It also has the Douyin trend index (巨量算数) and Xingtu (星图) creator rates. There are 56 endpoints from $0.002 a call, and you need no Douyin account, Chinese phone number or cookie. Errors are not charged.

[Get a key](https://dataxapi.com/signin/?button=gh-douyin-api) ($0.10 of free trial credit, up to 50 calls here, no card) · [All endpoints](https://dataxapi.com/apis/?ref=gh-douyin-api) · [Prices](https://dataxapi.com/pricing/?ref=gh-douyin-api) · [Connect your AI in one command](#let-your-ai-use-it-one-command)

## What you can do

| Task | Endpoint | Price | Guide |
|---|---|---|---|
| Search Douyin videos by keyword | [`douyin.videos.search`](https://dataxapi.com/apis/douyin/videos/search/?ref=gh-douyin-api) | $0.02 a call | [Read](https://dataxapi.com/guides/douyin-api-python/) |
| Export the comments under a video | [`douyin.videos.comments.list`](https://dataxapi.com/apis/douyin/videos/comments/list/?ref=gh-douyin-api) | $0.002 a call | [Read](https://dataxapi.com/guides/douyin-video-comments/) |
| Play count of a video from its link | [`douyin.videos.metrics`](https://dataxapi.com/apis/douyin/videos/metrics/?ref=gh-douyin-api) | $0.002 a call |  |
| Every video of an account | [`douyin.users.videos.list`](https://dataxapi.com/apis/douyin/users/videos/list/?ref=gh-douyin-api) | $0.002 a call | [Read](https://github.com/data-x-api/douyin-user-videos-export) |
| What is said in a video | [`douyin.videos.transcript.get`](https://dataxapi.com/apis/douyin/videos/transcript/get/?ref=gh-douyin-api) | $0.002 a call, plus $0.0038 a minute of video |  |
| Daily search interest of a keyword (巨量算数) | [`douyin.index.keywords.history`](https://dataxapi.com/apis/douyin/index/keywords/history/?ref=gh-douyin-api) | $0.006 a call | [Read](https://dataxapi.com/guides/douyin-keyword-trends/) |
| A creator's ad rates on Xingtu (星图) | [`douyin.xingtu.creators.rates.get`](https://dataxapi.com/apis/douyin/xingtu/creators/rates/get/?ref=gh-douyin-api) | $0.04 a call | [Read](https://dataxapi.com/guides/douyin-xingtu-creator-rates/) |
| The hot search list now | [`douyin.trends.list`](https://dataxapi.com/apis/douyin/trends/list/?ref=gh-douyin-api) | $0.002 a call |  |

## Let your AI use it: one command

Works for Claude Code, Codex, Cursor and WorkBuddy. [Sign up](https://dataxapi.com/signin/?button=gh-douyin-api) (free trial, no card), install Node.js 20 or later, open the client once and quit it, then run:

```bash
npx -y dataxapi@latest connect
```

Check the code in your browser and approve. There is no key to copy. It backs up your config and adds only the DataXAPI entry; add `--undo` to remove it. Open the client again and ask:

> What is on the Douyin hot list right now, and which entries are about travel?

Looking up endpoints and prices is free, so you can have it quote first. For other clients, see [manual setup](#use-it-in-claude-cursor-or-chatgpt-mcp).

## No code: export free on the site

Open the page, paste a link and save the CSV. **No sign-up**, free, with a daily limit:

- [Douyin comment export](https://dataxapi.com/tools/douyin-comment-export/?ref=gh-douyin-api): the first 100
- [Douyin creator video export](https://dataxapi.com/tools/douyin-creator-videos-export/?ref=gh-douyin-api): the latest 40

To export while you browse, use the [browser extension](https://dataxapi.com/tools/browser-extension/?ref=gh-douyin-api): one click saves comments, posts and search results to Excel, pay per use past the free part.

## Quick start

[Create a key](https://dataxapi.com/signin/?button=gh-douyin-api), put it in `DATAXAPI_API_KEY`, then:

```bash
# Douyin video search: $0.02 a call
curl -G "https://api.dataxapi.com/v1/douyin/videos/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'query=露营'
```

The same call in Python:

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # DATAXAPI_API_KEY
result = dx.douyin.videos.search(query="露营")
for item in result["data"]["items"]:
    print(item)
print(result["meta"]["billing"]["amount"])
```

## Which Douyin creator posts are still gaining engagement?

For a weekly creator report on Dec 26, 2026, we used DataXAPI to pull one public page per Douyin creator (`douyin.users.videos.list`, 3 × $0.002). We took the three newest posts per page and refreshed likes and comments in one `douyin.videos.batch.get` call (9 × $0.00115). The first CSV cost $0.01635. The cap per run is $0.029, including up to $0.023 for the batch.

The pages held 4, 20 and 23 posts. Here is one masked row per creator. Week one sets the baseline. Next week the script checks last week’s picks again, even if they drop off page one. It matches creator and post IDs and subtracts the previous counts. At most 18 posts go into the batch. Missing counts stay blank.

| Post | Likes | Comments | Change in likes |
| --- | --- | --- | --- |
| A1 | 6 | 0 | — |
| B1 | 2743 | 169 | — |
| C1 | 48 | 2 | — |

Use Python 3.9+ and set `DATAXAPI_API_KEY`. Run `git clone https://github.com/data-x-api/douyin-api.git` once and work from the `douyin-api` directory. Omit `--yes` for a free estimate.

Put up to three Douyin `sec_uid` values starting with MS4w in `creators.txt`, one per line. Xingtu IDs won’t work. Keep the CSV intact and run the command yourself next week on the same day in the same folder. You get one snapshot per calendar week.

`python3 examples/creator_week.py creators.txt --english --yes`

Ask your AI “Use DataXAPI to pull one page per creator. Batch the newest three from each with last week’s picks. Show changes in likes and comments by post, with links. Cap spending at $0.029.”

A post gets one more check after it leaves the newest three. Skip this sample if you need to track specific placements indefinitely, verify sponsorship or attribute sales.

## Which new brand mentions on Douyin and RedNote should I open first?

On Dec 26, 2026 we used DataXAPI to search for 瑞幸咖啡 (Luckin Coffee) over the past week, newest first. One page of `douyin.videos.search` and one of `xiaohongshu.notes.search` cost $0.02 each. Deduplicating by platform and post ID left 6 Douyin videos and 20 RedNote posts with timestamps, engagement and original links. We spent $0.04, the cap for this run.

Rank each platform separately by likes plus comments, then open the top two to check relevance. Links are masked here. The script prints the table to your terminal and saves no posts.

| Platform | Posted UTC | Likes | Comments | Link |
| --- | --- | --- | --- | --- |
| Douyin | 12-25 08:22 | 532 | 53 | A |
| Douyin | 12-25 09:01 | 9 | 2 | B |
| RedNote | 12-26 01:52 | 9 | 8 | C |
| RedNote | 12-25 23:05 | 7 | 0 | D |

Use Python 3.9+ and set `DATAXAPI_API_KEY`. Run `git clone https://github.com/data-x-api/douyin-api.git` once and work from the `douyin-api` directory. Omit `--yes` for a free estimate.

Substitute your own brand and rerun the command yourself next week. These one-page samples can overlap. Don’t use them to estimate total mentions or share of voice.

`python3 examples/brand_week.py "瑞幸咖啡" --english --yes`

Ask your AI “Use DataXAPI to search one page per platform for this brand on Douyin and RedNote over the past week. Deduplicate by platform and ID. Show the top two by likes plus comments on each with timestamps and links. Save no posts. Spend up to $0.04.”

## What you get

A real call of 2026-12-25, `douyin.videos.search` with `query=露营装备`: 7 items for $0.02. Some of them:

| Content | Published | Likes | Comments | Saves | Shares |
|---|---|---:|---:|---:|---:|
| 第一次露营装备千万别多买！就这几样够用了！ | 2026-06-12 | 5601 | 337 | 2848 | 1861 |
| 国庆自驾游露营装备收藏！双人行军床和帐篷，防雨防风、防潮防寒，不挑地形，… | 2026-09-05 | 574 | 64 | 282 | 326 |
| 立春了，新年别瞎买露营装备了！这套“全能炊具套装”，让你在户外也能实现美… | 2026-02-04 | 21,349 | 746 | 15,198 | 8441 |
| 手把手教学，看完轻松搞定帐篷的搭建和收纳#帐篷 #教程 #户外 #露营 | 2026-06-11 | 480 | 19 | 392 | 262 |
| 露营ing | 2025-12-13 | 1180 | 128 | 804 | 969 |

Fields of each item: `id`, `url`, `type`, `title`, `text`, `lang`, `published_at`, `author.id`, `author.username`, `author.name`, `author.avatar_url`, `author.followers`, `metrics.likes`, `metrics.comments`, `metrics.shares`, `metrics.favorites`, `hashtags`.

Every endpoint answers in one shape: a list in `data.items` or one object in `data.item`, the next page in `page.next_cursor`, what the call cost in `meta.billing.amount`. A field the platform does not give is `null` and named in `meta.unavailable`.

## All 56 endpoints

### Videos, accounts and comments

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
| [Douyin video transcript (video to text)](https://dataxapi.com/apis/douyin/videos/transcript/get/?ref=gh-douyin-api) | Give a Douyin video's link, share text or ID and get what is said in it: the whole text, each sentence with its start and end time, and ready SRT subtitles, with the title, author and length; speakers can be told apart. Charged a call, plus by the minute of video when its speech is recognised. A video of up to 5 minutes comes back as text; one over 5 minutes and up to 2 hours is answered at once with a job: call again with it a little later for the text, charged by its actual minutes and only when the text is delivered. | $0.002 a call, plus $0.0038 a minute of video | `douyin.videos.transcript.get` |
| [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/?ref=gh-douyin-api) | Get a page of the replies under a Douyin comment, by the comment's ID and its video's ID: text, replier, likes, time posted. | $0.002 a call | `douyin.comments.replies.list` |
| [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/?ref=gh-douyin-api) | Get a page of Douyin videos under a hashtag, by the hashtag's ID, in the platform's order, most liked first or newest first: caption, author, engagement counts, time posted. | $0.002 a call | `douyin.hashtags.videos.list` |
| [Douyin creator engagement and follower trends](https://dataxapi.com/apis/douyin/users/history/?ref=gh-douyin-api) | Get how a Douyin account's numbers moved over the last 7 or 30 days, by its numeric ID, from the platform's own index tool: net new followers, new likes, comments, shares and posts, each as a ratio against the period before, and the totals now; up to five accounts in one request. It is one period's sum, not a day-by-day series. | $0.002 a call | `douyin.users.history` |
| [Douyin related videos](https://dataxapi.com/apis/douyin/videos/related/?ref=gh-douyin-api) | Get the batch of videos Douyin recommends beside a video, by its ID: caption, author, engagement counts. The recommendations may differ from call to call. | $0.002 a call | `douyin.videos.related` |
| [Douyin hashtag search](https://dataxapi.com/apis/douyin/hashtags/search/?ref=gh-douyin-api) | Search Douyin hashtags (challenges) by terms, a page at a time: the hashtag's ID, name, description, views and people taking part. With the ID, list the videos under it. | $0.02 a call | `douyin.hashtags.search` |
| [Douyin video downloader, no watermark](https://dataxapi.com/apis/douyin/videos/media/get/?ref=gh-douyin-api) | Give a Douyin video or image post by ID, link or share text and get the address of every file it has: the video without watermark in each quality (with the platform's play address beside it), the cover, the background music, and each picture of an image post as a JPEG with its live photo video. The addresses need no headers; where a signature says when one expires, expires_at says so, and another call gives new ones. | $0.002 a call | `douyin.videos.media.get` |
| [Douyin hot video comment keywords](https://dataxapi.com/apis/douyin/videos/comment_keywords/list/?ref=gh-douyin-api) | Rank comment keywords on a hot video by relative weight. | $0.0025 a call | `douyin.videos.comment_keywords.list` |
| [Douyin hot video likes by province](https://dataxapi.com/apis/douyin/videos/like_provinces/list/?ref=gh-douyin-api) | Get provincial shares of likes on one hot video. | $0.003 a call | `douyin.videos.like_provinces.list` |
| [Douyin posts in bulk](https://dataxapi.com/apis/douyin/videos/batch/get/?ref=gh-douyin-api) | Get authors and engagement for up to 20 posts, with an outcome per input. Pay per distinct post delivered, subject to a minimum. | $0.00115 an item, at most $0.023 a call | `douyin.videos.batch.get` |
| [Douyin creator profiles in bulk](https://dataxapi.com/apis/douyin/users/batch/get/?ref=gh-douyin-api) | Get up to 20 creator profiles and follower counts with an outcome per input. Pay per distinct creator delivered, subject to a minimum. | $0.00115 an item, at most $0.023 a call | `douyin.users.batch.get` |

### Hot lists and search terms

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list/?ref=gh-douyin-api) | Get a Douyin hot list: hot searches, rising topics, topic ranking, top search terms or the music chart, with rank and heat. | $0.002 a call | `douyin.trends.list` |
| [Douyin search suggestions](https://dataxapi.com/apis/douyin/keywords/related/?ref=gh-douyin-api) | Get the suggestions Douyin's search box lists as a keyword is typed into it (autocomplete), in the order it lists them, about 10 at a time. The words and their places only, with no index. | $0.02 a call | `douyin.keywords.related` |
| [Douyin trending keyword history](https://dataxapi.com/apis/douyin/trends/history/list/?ref=gh-douyin-api) | Look back 1 to 168 hours (default 24) for first and last sightings, sample counts and peaks. Up to 300 keywords, so longer periods may be incomplete. | $0.002 a call | `douyin.trends.history.list` |

### Live

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin live search](https://dataxapi.com/apis/douyin/lives/search/?ref=gh-douyin-api) | Find Douyin streamers by Douyin ID or nickname and whether they are live right now: account ID, Douyin ID, nickname, avatar, followers, whether live, and while live the room's ID and title. A topic word (games, say) usually finds nothing. | $0.02 a call | `douyin.lives.search` |
| [Douyin live room status](https://dataxapi.com/apis/douyin/live/rooms/get/?ref=gh-douyin-api) | Check a Douyin live room by the number in its address: whether it is live, title, host and viewers. | $0.002 a call | `douyin.live.rooms.get` |

### Music

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin music search](https://dataxapi.com/apis/douyin/music/search/?ref=gh-douyin-api) | Search Douyin music by song, performer or style, about 10 a page: ID, name, author, length, the address of its audio file (mostly an MP3), cover, how many people have posted with it, whether Douyin marks it as commercial music, and whether it is a video's original sound. | $0.02 a call | `douyin.music.search` |
| [Douyin music detail](https://dataxapi.com/apis/douyin/music/get/?ref=gh-douyin-api) | Get one piece of Douyin music by its ID: name, author, length, the address of its audio file (mostly an MP3), cover, whether Douyin marks it as commercial music (in its commercial music library), whether it is a video's original sound, and how many people have posted with it. The ID is that of a video's background music, or an id of the music chart. | $0.002 a call | `douyin.music.get` |
| [Douyin videos using a sound](https://dataxapi.com/apis/douyin/tracks/videos/list/?ref=gh-douyin-api) | List the Douyin videos and image posts that use a sound: caption, author, likes, comments, saves and shares. | $0.002 a call | `douyin.tracks.videos.list` |

### Douyin shop

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/?ref=gh-douyin-api) | Search the products of Douyin's shop by keyword, in the platform's order, most sold first, or by price either way: product ID, title, the price the card shows in yuan, main picture, shop ID, and whether the card is a plain product, one sold in a video or one sold in a live stream (with the video's or the room's ID). | $0.025 a call | `douyin.shop.products.search` |
| [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/?ref=gh-douyin-api) | Get a product of Douyin's shop by its ID or link: title, current and original price in yuan, units sold, review count, main and detail pictures, shop, variant options, product properties, buyer protections, shipping and where it ships from. | $0.025 a call | `douyin.shop.products.get` |
| [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/?ref=gh-douyin-api) | Page through the buyers' reviews of a product of Douyin's shop by its ID or link, in the platform's order or newest first, all or only the good, middling, bad, with pictures or video, or followed up: text, time, variant bought, pictures, good or bad, helpful votes, views, follow-ups and the shop's reply. | $0.025 a call | `douyin.shop.products.reviews.list` |

### Douyin AI search

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get/?ref=gh-douyin-api) | Ask Douyin's AI Search a question and get the full answer, with a link to each Douyin video it lists as a source. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. | From $0.03036, at most $0.0762 with every option | `douyin.ai_search.get` |

### Trend index (巨量算数)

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

### Xingtu creator data and rates (星图)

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

### Backup versions of the endpoints above

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Douyin user videos (backup)](https://dataxapi.com/apis/douyin/backup/users/videos/list/?ref=gh-douyin-api) | The backup of Douyin user videos, to call when the original cannot serve: the same parameters and result, at a higher price. | $0.03 a call | `douyin.backup.users.videos.list` |
| [Douyin video search (backup)](https://dataxapi.com/apis/douyin/backup/videos/search/?ref=gh-douyin-api) | The backup of Douyin video search, to call when the original cannot serve: the same parameters and result, at a higher price. | $0.03 a call | `douyin.backup.videos.search` |

## Use it in Claude, Cursor or ChatGPT (MCP)

The one-command way is [above](#let-your-ai-use-it-one-command). To set it up by hand, get a key first. Claude Code:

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

## Questions

### Do I need a Douyin account?

No. One DataXAPI key is all you need. You sign up with an email address or a Google account.

### How is this different from the Douyin Open Platform?

The [Douyin Open Platform](https://developer.open-douyin.com/docs/resource/zh-CN/developer/join/join-into-developer-platform) is for organisations, and what it reads is the data of a Douyin user who authorises your app: their own profile, fans and posts. DataXAPI reads public data: videos by keyword, any account and its videos, and the comments under a video, with no app to register or review.

### Is the Douyin index a number of searches?

No. It is a heat score the platform works out, good for comparing a keyword with its own past or with another keyword. Days are in China time (UTC+8), and a day's figure appears one to two days later.

### How do I collect Douyin data? The creator center, the open platform, scrapers and data APIs

5 ways: your own account's numbers are in Douyin's creator center; the open platform gives only an authorising account's own data; keyword and brand heat is in Ocean Engine's index (巨量算数); for other people's public videos, comments and accounts, in quantity or on a schedule, write a scraper or use a data API. With DataXAPI a video's data is $0.002 and a page of 20 comments $0.002, with no Douyin account of yours. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.1, charged at each endpoint’s price.

The whole answer: https://dataxapi.com/answers/how-to-collect-douyin-data/?ref=gh-douyin-api

### Does Douyin Xingtu have an API? What the official one reads, and how to read any creator

2 kinds of API: Ocean Engine's open platform has Xingtu endpoints that, with the account's authorisation, read a client's own tasks, orders and post-campaign reports. To read any creator's rates, audience and figures, DataXAPI has Xingtu endpoints for creators and videos, the search at $0.004 a page, with no authorisation. The $0.1 trial credit is spent at each endpoint’s price. Failed calls are free.

The whole answer: https://dataxapi.com/answers/douyin-xingtu-api/?ref=gh-douyin-api

### How do I check a keyword's heat on Douyin and Xiaohongshu before advertising?

2 official indexes answer it: on Douyin, the trend index (巨量算数); on Xiaohongshu, the search index in PGY (蒲公英). Both can be looked up by hand on their own sites. For dozens of keywords or a regular check, DataXAPI reads both on one key, at $0.006 for up to 5 Douyin keywords and $0.04 for one Xiaohongshu keyword. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.1, charged at each endpoint’s price.

The whole answer: https://dataxapi.com/answers/douyin-xiaohongshu-keyword-heat/?ref=gh-douyin-api

### Will using a data API get my Xiaohongshu or Douyin account banned?

A call to DataXAPI goes out on our key and does not touch your platform account or cookie, so the call involves no account of yours. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.1, charged at each endpoint’s price.

The whole answer: https://dataxapi.com/answers/will-data-api-get-my-account-banned/?ref=gh-douyin-api

### Am I charged when a call fails?

No, errors are not charged. `meta.billing.amount` in each answer is what that call cost, in US dollars.

### How do I get the next page?

Where an answer has a `page.next_cursor`, send it back as `cursor` with the same parameters. Each page is a call of its own.

## Related repositories

- [social-media-export](https://github.com/data-x-api/social-media-export): export posts and comments from 15 platforms by keyword to CSV and JSON
- [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts): transcripts of YouTube, TikTok and Chinese videos in bulk
- [social-media-monitor](https://github.com/data-x-api/social-media-monitor): watch accounts and keywords every day, reports to Slack or Discord
- [hot-search-archive](https://github.com/data-x-api/hot-search-archive): the hot search lists of Weibo, Douyin, Zhihu, Bilibili and Kuaishou, archived every day, free to download
- [xiaohongshu-mcp-no-login](https://github.com/data-x-api/xiaohongshu-mcp-no-login): a Xiaohongshu (RedNote) MCP server that needs no login
- [xiaohongshu-douyin-influencer-rates](https://github.com/data-x-api/xiaohongshu-douyin-influencer-rates): find RedNote and Douyin influencers with their rates, to CSV
- [viral-video-finder](https://github.com/data-x-api/viral-video-finder): viral videos in any niche from creators with few followers, ranked by outlier score
- Other platforms: [Xiaohongshu (RedNote)](https://github.com/data-x-api/xiaohongshu-api), [WeChat](https://github.com/data-x-api/wechat-api), [WeChat Channels](https://github.com/data-x-api/wechat-channels-api), [Weibo](https://github.com/data-x-api/weibo-api), [Bilibili](https://github.com/data-x-api/bilibili-api), [Zhihu](https://github.com/data-x-api/zhihu-api), [Kuaishou](https://github.com/data-x-api/kuaishou-api), [AI answers](https://github.com/data-x-api/ai-answers-api), [E-commerce](https://github.com/data-x-api/ecommerce-data-api), [TikTok](https://github.com/data-x-api/tiktok-api), [X (Twitter)](https://github.com/data-x-api/x-twitter-api), [YouTube](https://github.com/data-x-api/youtube-api), [Reddit](https://github.com/data-x-api/reddit-api), [Instagram](https://github.com/data-x-api/instagram-api), [Ad libraries](https://github.com/data-x-api/ad-library-api)
- [Guides and every endpoint's page](https://github.com/data-x-api/dataxapi)

## License

MIT

<sub>Endpoints and prices from the DataXAPI catalog 25282316053e765a, price book 196; [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-douyin-api) has the current ones.</sub>
