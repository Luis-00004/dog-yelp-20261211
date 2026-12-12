# Your Dog's One-Line Yelp Review of Living With You

[![make.fun](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/Luis-00004/dog-yelp-20261211/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/Luis-00004/dog-yelp-20261211/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

## The line

> ★☆☆☆☆ Roommate fake-throws my ball every night, then wonders why I won't co-sign the lease or believe 'walk' means an actual walk.

130 characters, one line, no trailing newline.

## Angle

The fake-throw roommate: the owner is reviewed not as a master but as an untrustworthy housemate whose nightly fake ball-throw is a small, repeated betrayal. That one habit becomes the mechanism for everything after it — a dog who has been lied to about a throw will not co-sign the lease (the roommate frame made literal) and will not believe the word "walk" either. The joke lands early on "fake-throws," the lease line escalates it mid-sentence, and the walk callback closes the trust loop. It avoids the stock food, squirrel, mailman, and good-boy memes, and the one-star Yelp shape frames the verdict before the first word.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # writes to a custom path (for testing)
```

Python standard library only. Output is deterministic: UTF-8, a single line of 130 characters, no trailing newline.
