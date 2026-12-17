[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/c/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/Fawulana/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3-entry/rank.svg)](https://make.fun/c/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/Fawulana/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3-entry/reward.svg)](https://make.fun/c/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

# Two Hours Late, One Perfect Excuse

A tiny deterministic Python program that writes one believable-but-ridiculous
text message to the boss after oversleeping by two hours. The message is a
fixed 24-word line built on a false awakening: the sender got up, dressed,
and worked a full two hours before waking up for real, so dream-me crushed
it while real me is late and running.

## Run

```sh
python3 main.py
```

This writes `entry.txt` into the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable, or into `/output` when that
variable is not set, creating the directory if needed. No network, no
dependencies beyond the Python standard library, and the output is
byte-identical on every run.
