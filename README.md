# One Image: The Fridge at 3 A.M.

![make.fun bounty](https://img.shields.io/badge/make.fun-bounty%20entry-blue)
![status](https://img.shields.io/badge/status-submitted-green)
![license](https://img.shields.io/badge/license-MIT-lightgrey)

Entry for the make.fun image bounty
`u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d`
(https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d).

## The image

An egg living a secret nightlife inside the fridge at 3 A.M. — while the
house sleeps, the egg is wide awake in the cold blue light, quietly enjoying
the one hour of the day that belongs to nobody else. The artwork is a single
1024x1024 JPEG, `fridge.jpg`, committed next to `main.py`.

## How it runs

```sh
python3 main.py
```

`main.py` (Python standard library only) reads `fridge.jpg` from its own
directory, validates the JPEG magic bytes (FF D8) and that the file size is
between 10,000 and 1,048,576 bytes, then writes the exact same bytes to
`entry.png` in the output directory (`MAKEFUN_OUTPUT_DIR`, falling back to
`/output`) with mode 0644. If validation fails it exits with a clear message
instead of writing a broken entry.

## License

SPDX-License-Identifier: MIT
