# Test report

## Test set
200 phishing samples from Phishing Pot (sample-1 to sample-200).

## Results
| Verdict | Emails | Share |
|---|---|---|
| HIGH | 28 | 14% |
| MEDIUM | 132 | 66% |
| LOW | 40 | 20% |

The 40 LOW results are false negatives, since every sample is phishing.

## Limitations
- Short, English-only word list.
- No SPF, DKIM, DMARC or attachment checks.
- Genuine third-party links can be flagged.
