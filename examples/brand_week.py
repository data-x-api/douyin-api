"""One page per platform, printed in memory. No files are written."""
import argparse
import csv
import sys

from dataxapi import Api, ApiError, cell, need_key


def shortlist(api, query):
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["platform", "published_at", "likes", "comments", "url"])
    for site, endpoint in [("Douyin", "douyin.videos.search"), ("RedNote", "xiaohongshu.notes.search")]:
        page = api.call(endpoint, query=query, published_within="week", sort="latest", max_price="0.02")
        posts = {p["id"]: p for p in page["data"]["items"] if p.get("id")}

        def score(post):
            m = post.get("metrics") or {}
            return (m.get("likes") or 0) + (m.get("comments") or 0)

        for post in sorted(posts.values(), key=score, reverse=True):
            m = post.get("metrics") or {}
            writer.writerow(map(cell, [site, post.get("published_at"), m.get("likes"), m.get("comments"), post.get("url")]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brand", help="One brand term / 一个品牌词")
    parser.add_argument("--yes", action="store_true")
    parser.add_argument("--english", action="store_true", help="Use English API errors and key instructions")
    args = parser.parse_args()
    if not args.brand.strip():
        parser.error("Provide a brand / 请填品牌词")
    print("Cap / 上限 $0.04 (2 × $0.02)")
    if args.yes:
        need_key("https://dataxapi.com/zh/signin/?button=gh-douyin-api")
        api = Api("gh-douyin-api")
        try:
            shortlist(api, args.brand.strip())
        except ApiError as error:
            sys.exit(str(error))
        finally:
            print(f"Charged / 实扣 ${api.charged}")
