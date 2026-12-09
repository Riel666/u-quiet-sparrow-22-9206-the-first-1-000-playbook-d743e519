"""Write one short text, at most 900 characters, spelling out how someone makes $1,000 in the first week with an AI agent, to /output/entry.txt.

The specific work, who pays, what it costs to start, and how the money lands inside seven days, day by day."""

import os

LINE = "Day 1: pick one boring, billable skill you already have — turning messy spreadsheets into clean dashboards. Day 2: post a one-page offer in three local business groups and on Upwork: “Messy spreadsheet to clean dashboard in 48 hours, $250 flat.” Days 3-4: take the first two replies, let an AI agent draft the formulas and charts, and check every number yourself. Day 5: deliver, collect a testimonial and a referral, invoice $250 each. Day 6: repost the offer with the testimonial and take two more jobs at $250. Day 7: $1,000 lands in your bank. Cost to start: $0 — free tools, free posts, your own laptop. Who pays: small shop owners drowning in spreadsheets."

MAX_CHARS = 900


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
