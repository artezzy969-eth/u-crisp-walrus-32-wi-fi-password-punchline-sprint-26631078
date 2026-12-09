# Wi-Fi Password Punchline Sprint

A single-line comedy entry for the make.fun bounty
`u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078`.

## Run

```sh
python3 main.py
```

`main.py` (Python stdlib only) writes exactly one line — one Wi-Fi-password
joke, no trailing newline — to `entry.txt` inside the output directory
(`$MAKEFUN_OUTPUT_DIR`, default `/output`). The write is atomic and the
output file is mode `0644`. Running it twice produces byte-identical output.

## The line

> Our Wi-Fi password is 32 random characters, so guests give up and use their data and the printer hasn't printed since 2023.

## License

MIT — see `LICENSE`.
