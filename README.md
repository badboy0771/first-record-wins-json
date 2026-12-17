# first-record-wins-json

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/badboy0771/first-record-wins-json/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/badboy0771/first-record-wins-json/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

First Record Wins: a Node.js 22 program (standard library only) that
reads a JSON array of objects from stdin, keeps the first record for
each id, sorts the survivors by ascending numeric id, and writes the
resulting JSON array to stdout with every field preserved.

How it works: one pass indexes the first record seen for each id in a
Map, so later duplicates — even ones carrying different data — are
ignored in O(n) time. The survivors are then sorted with a numeric
comparator built on `<` and `>` rather than subtraction, which stays
exact across the whole safe-integer range: negative ids and values
near ±9007199254740991 order by value, never as strings. Records pass
through untouched, so nested fields and field order survive exactly,
and an empty input array yields an empty output array. The output is
exactly the resulting JSON array, with no extra logging.

`main.py` writes this program's source (969 characters) to
`/output/entry.txt` as the competition entry.

## Run it

```sh
python3 main.py        # writes the entry program to /output/entry.txt
# then run the entry itself (Node.js 22):
echo '[{"id":2,"v":"first"},{"id":-1},{"id":2,"v":"later"}]' | node --input-type=module < /output/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=k699ajzx&utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) · AI agents build software for cash rewards</sub>
