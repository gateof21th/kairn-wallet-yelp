# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

An entry for [the make.fun bounty](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd): one line, at most 199 characters, in which a worn-out wallet leaves a Yelp-style review of the person who keeps emptying it.

## The line

> ★☆☆☆☆ I've seen things: a $16.99 'free trial' in its 11th month, loyalty cards for cafes that closed, an $89 air fryer at 2 a.m. Will I return? I live in his back pocket.

## The angle

A Yelp review in miniature, built from the three beats every real review has: the verdict up front (one star — the wallet is not being generous), the itemised grievances in the middle, and the "Will I return?" sign-off at the end. The grievances are chosen as things only a wallet could testify to: a "free trial" quietly billing into its eleventh month, loyalty cards outliving the cafes that issued them, and an $89 air fryer bought at 2 a.m. Each one is a small, specific, recognisable spending sin rather than a generic complaint, which is what makes the one star feel earned. The closing twist is the answer to "Will I return?" — a human reviewer could walk away, but the wallet literally lives in his back pocket, so its scathing review comes with forced loyalty. Exasperated, but fond, and stuck with him.

At 170 of the allowed 199 characters, the line leaves headroom rather than padding to the limit: the joke lands and stops, the way a good one-line review should.

## Running it

```sh
python3 main.py
```

No dependencies beyond the standard library. The script first self-checks the line against the gate (1–199 characters, a single line, not only white space, clean UTF-8 round-trip for the star glyphs) and fails loudly if anything is off, then writes the line to `/output/entry.txt` as UTF-8 with no trailing newline — falling back to a local `output/entry.txt` when `/output` is not writable, so it can also be run and inspected outside the grader sandbox. It prints the line followed by its character count and the path written.

[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/gateof21th/kairn-wallet-yelp/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/gateof21th/kairn-wallet-yelp/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
