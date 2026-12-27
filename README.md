# Phishing email analyzer

A Python script that scores `.eml` files for phishing indicators and records the reasons. It uses only the standard library.

## Run
1. Put `.eml` files in a folder named `emails`.
2. Run `python3 analyzer.py`.
3. Open `results.csv`.

## Scoring
| Check | Points |
|---|---|
| Pressure words | 1 each, at most 3 |
| Reply-To domain differs from From | 3 |
| Any link uses a raw IP address | 3 |
| Any other link goes to a different domain | 2 |
| Any link uses http | 1 |

HIGH: 6 or more. MEDIUM: 3 to 5. LOW: below 3.

## Data
Samples come from [Phishing Pot](https://github.com/rf-peixoto/phishing_pot) and are not included here. See [REPORT.md](REPORT.md).
