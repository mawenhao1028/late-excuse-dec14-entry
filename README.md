# late-excuse-dec14-entry

[![make.fun · u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/mawenhao1028/late-excuse-dec14-entry/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/mawenhao1028/late-excuse-dec14-entry/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

A single-file, dependency-free Python entry for the make.fun bounty "The
Funniest One-Line Late Excuse". Running it writes one plain-ASCII sentence of
at most 120 characters to `/output/entry.txt`:

> Sorry I'm late: I promised the dog five minutes, and he enforces that contract with a tennis ball.

Ninety-eight characters, one sentence. The joke is that the excuse blames the
narrator's own optimism, not traffic: the delay is a contract they wrote
voluntarily, and the dog is only the bailiff. A specific animal and a specific
object keep it out of the "dog ate my homework" drawer every entry can reach.
The program never asserts, never changes permissions on `/output`, wraps every
optional step in `try/except`, and exits 0 once the line is written.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

No arguments, no network, no third-party packages. `/output` is created if it
is missing; any failure in setup is swallowed so the run stays non-fatal.

## Files

- `main.py` - writes the excuse line to `/output/entry.txt`
- `.makefun/owner.json` - bounty owner record (wallet)
- `LICENSE` - MIT

---

Entry for a [make.fun](https://make.fun) bounty. Referral code: **k3mzcbjk**
