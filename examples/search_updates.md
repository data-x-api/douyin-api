# 同一个词，抖音和小红书有哪些更新？

[English guide](#english-guide)

例如，昨天搜过“咖啡”，今天又看到一篇上周发的笔记。它会列在“首次看到的旧帖”。只有之前没见过、发布时间可信且晚于该平台上次观察的内容，才列为“新发布”。

只需 Python 3.9 以上和 [search_updates.py](search_updates.py)。在脚本所在目录运行。

## 先离线看两轮

```sh
python3 search_updates.py
python3 -B -m unittest -v test_search_updates
```

第一条命令用**虚构数据**演示两轮，第二条用同目录的 [test_search_updates.py](test_search_updates.py) 测试边界。两条都不联网、不需要 Key、不写真实进度，实际支出为零。输出里 `simulated` 下的费用也是假设值。

| 模拟轮次 | 抖音视频 | 小红书笔记 | 模拟费用 |
|---|---|---|---|
| 第一次 | 1 条基线 | 1 条基线 | $0.04 |
| 第二次 | 1 条新发布、1 条日期待核、1 次重复 | 1 条首次看到的旧帖、2 次重复（含跨页） | $0.06 |

## 自己发起一次

先在自己的环境里设置 `DATAXAPI_API_KEY`，使用[你自己的 Key](https://dataxapi.com/zh/console/keys/?ref=gh-douyin-api-search-updates)。不要把 Key 写进脚本。先看报价，确认后才执行第二条。

```sh
python3 search_updates.py 咖啡 --max-spend 0.04
python3 search_updates.py 咖啡 --max-spend 0.04 --yes
```

上面的命令每轮最多花 $0.04，两轮合计最多 $0.08。若把每轮上限调到 `0.06`，有机会多取一页，两轮最多花 $0.12。

每次 `--yes` 只授权一轮。下次想看更新时，在相同的本机用户下用同一个词再执行一次，另给本轮预算。换词会单独建基线。同一个词请等上一轮结束再跑。按 Ctrl+C 停止，脚本不在后台运行。

- 按 [抖音视频](https://dataxapi.com/zh/apis/douyin/videos/search/?ref=gh-douyin-api-search-updates)和[小红书笔记](https://dataxapi.com/zh/apis/xiaohongshu/notes/search/?ref=gh-douyin-api-search-updates)各 $0.02 一页算。先查余额、Key 的权限和限额。两边首屏至少预留 $0.04，**两轮都只取首屏要预留 $0.08**。
- 两边都用同一个 `query`，按 `sort=latest` 从第一页开始，不传 `limit`。每次请求设 `X-Max-Price: 0.02`。两边首屏都取到、费用明确且额度足够时，只给有有效游标的优先平台再取一页。默认优先小红书，改用 `--priority douyin` 可优先抖音。
- 读终端里的 JSON。每个平台单列 `pages`、逐页回执 `receipts`、上次观察时间 `previous` 和清单 `rows`。清单有原始字符串编号、首次看到时间、发布时间、标题或文案和可用链接。时间用 UTC。相同编号在不同平台分别计。
- `baseline` 只建基线。此后分为 `new` 新发布、`older_first_seen` 首次看到的旧帖（含等时）、`unknown_date` 日期待核。缺可靠编号的 `missing_id` 不进已见清单。重复只计入 `duplicates`。
- `empty` 代表返回空列表，`unavailable` 是未取得，`partial` 是补页失败但保留首屏。失败侧的时间和已见清单不推进，首屏下次可能再出现。仍有未读页时看 `coverage=incomplete`。即使这次已到末页，`first_gap` 仍保留最早一次覆盖缺口。搜索结果会变化，末页也不能证明搜全。
- `charged_usd` 汇总已确认金额，成功按 `meta.billing.amount`，报错按 `charged` 和 `amount`。结算不明或请求途中中断时立即停，不重试。`pending_max_usd` 是还可能扣的上限。先用同一账户带授权查询 `GET /v1/calls?idempotency_key=…`，填入输出的 `check_idempotency_key`，核清 `state` 和 `charged` 再决定是否开新一轮。
- 本机用户主目录的 `.dataxapi/search-updates/` 按条件摘要分文件，只存各平台的观察时间、已见编号及首次看到时间、最早缺口。删除会重建基线。请求以 `X-Source: gh-douyin-api-search-updates` 标明示例来源。

## English guide

Compare Douyin videos and Xiaohongshu notes for one query. An older post that surfaced today counts as **first seen**, even if it tops today's results. Run these commands from the examples directory with Python 3.9+.

```sh
python3 search_updates.py                                    # two synthetic rounds, offline
python3 -B -m unittest -v test_search_updates                 # offline checks
python3 search_updates.py coffee --max-spend 0.04             # quote only
```

The demo spends nothing and keeps no state. Round one establishes a baseline on each platform. In round two, Douyin has one new video, one unknown date and one duplicate. Xiaohongshu has one older note seen for the first time and two duplicate appearances. All amounts inside `simulated` are fictional.

For one live round, set `DATAXAPI_API_KEY` in your environment with [your own key](https://dataxapi.com/console/keys/?ref=gh-douyin-api-search-updates). Run this only when you approve the budget for that round.

```sh
python3 search_updates.py coffee --max-spend 0.04 --yes
```

The command above caps each round at $0.04, or $0.08 for two rounds. Raising the per-round limit to `0.06` can fetch one extra page per round and costs at most $0.12 for two rounds.

Run again later with the same query and local user to compare. Each invocation authorizes one round. Different queries get separate baselines. Wait for a run to finish before starting another for the same query. Ctrl+C stops the script. Nothing runs in the background.

- [Douyin](https://dataxapi.com/apis/douyin/videos/search/?ref=gh-douyin-api-search-updates) and [Xiaohongshu](https://dataxapi.com/apis/xiaohongshu/notes/search/?ref=gh-douyin-api-search-updates) each cost up to $0.02 per page. The script checks your available balance, key scope and limits, reserving $0.04 for both first pages. Allow $0.08 for two first-page rounds. Both searches start at page one with the same `query`, `sort=latest`, no `limit` and `X-Max-Price: 0.02`. After both succeed with known charges, an unexpired cursor and enough budget allow one extra page on Xiaohongshu. Use `--priority douyin` to change sides.
- The JSON shows `pages`, `receipts`, `previous` and `rows` per platform. Rows include the original string ID, first sighting, publication time, title or caption, and link when available. Times are UTC. After `baseline`, only unseen IDs published after that platform's previous observation qualify as `new`. Check `older_first_seen`, `unknown_date` and `missing_id` separately. IDs are compared within each platform. Missing IDs stay out of history. Repeat appearances count toward `duplicates`.
- `empty` means an empty list. `unavailable` means no usable page. With `partial`, the extra page failed and the first page is shown. The failed side keeps its earlier checkpoint, so rows may reappear. Unread pages leave `coverage=incomplete`. The earliest `first_gap` persists even after a later run reaches the end. Search results can change.
- `charged_usd` sums confirmed charges from `meta.billing.amount` or the error's `charged` and `amount`. An interrupted request or uncertain charge stops the run without retrying. `pending_max_usd` is the additional amount at risk. Use the same account to check `GET /v1/calls?idempotency_key=…` with the reported `check_idempotency_key` and verify `state` and `charged` before another round.
- Only observation times, IDs with first sightings and the earliest gap are saved under `.dataxapi/search-updates/` in your home directory, keyed by a hash of the search conditions. Deleting the files resets history. Requests carry `X-Source: gh-douyin-api-search-updates`.
