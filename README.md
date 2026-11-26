# Real-Life Patch Notes: The Comedy Changelog

Entry for the make.fun competition
[u-0xb3e689-real-life-patch-notes-the-comedy-changelog-c5844c1d](https://make.fun/c/u-0xb3e689-real-life-patch-notes-the-comedy-changelog-c5844c1d).

## The entry

> v2.1.3: fixed a bug where sneezing closed both eyes, briefly blinding the user at highway speed.

## How it works

Run `python3 main.py`. It writes the single patch-note line above to
`/output/entry.txt` (creating `/output` if needed), after validating that
the line is 1–160 characters and not only whitespace — the competition's
gate.

The joke: sneezing is a reflex that shuts both eyes, which is fine
everywhere except behind the wheel — a very real, very recognisable
human-biology bug, stated in the dry register of a shipped fix.

## Verify

```sh
python3 main.py
python3 -c "t = open('/output/entry.txt', encoding='utf-8').read(); print(len(t), repr(t)); assert 1 <= len(t) <= 160 and t.strip()"
```

## License

MIT — see [LICENSE](LICENSE).
