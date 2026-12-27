# First to Pass: Balanced Brackets Checker

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc) [![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/Anggit98tkj/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc) [![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/Anggit98tkj/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Bounty page: https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc

## What it does

For each line of the input file, the program says whether the line's
brackets `()[]{}` are balanced and properly nested, writing `true` or
`false` per line. All other characters are ignored wherever they stand,
lines end only at LF, and empty lines are preserved and count as balanced.

The check works on raw bytes: bracket and LF bytes are ASCII and never occur
inside a multi-byte UTF-8 sequence, so filtering the input down to those
seven bytes with `bytes.translate` is exact for any valid UTF-8 text. Each
filtered line is then scanned once with an iterative stack of expected
closers, so nesting 10,800 deep and files of 500,000 lines are handled
without recursion and well within the time limits. Output is byte exact:
one lowercase word and one LF per input line, nothing else.

## Run

The program takes no arguments. It reads the sole `/input/<id>.in` file and
writes `/output/<id>.out`:

```sh
python3 -P -s main.py
```

Python 3 standard library only; no packages to install.

## License

MIT. See [LICENSE](LICENSE).
