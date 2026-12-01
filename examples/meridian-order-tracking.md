# Synthetic case packet: Meridian order tracking

Independent fictional extension of the Meridian Commerce portfolio; not employer data or actual research.

## Discovery notes
- R01: Shopper could not tell whether a delayed order had shipped.
- R02: Shopper found tracking link only after searching email.
- R03: Support agent reports customers asking about stale status; no measured frequency supplied.
- R04: Shopper successfully used the current tracking link.
- R05: Operations analyst says carrier updates may lag; no latency measurement supplied.

## Feedback records
| ID | Text |
|---|---|
| F01 | My delivery status hasn't changed in two days. |
| F02 | Where is the tracking link? |
| F03 | The tracking page is easy to find. |
| F04 | It says shipped but the carrier says awaiting package. |
| F05 | I had to search my email for the tracking link. |
| F06 | My package arrived damaged. |
| F07 | I don't know when my order will arrive. |
| F08 | The tracking link worked perfectly. |

All eight records are distinct fictional comments, not a representative sample.

## Investment assumptions (illustrative, annual steady state)
- S01: 60,000 eligible tracking-related contacts/year; $8 per avoided contact; 50% of gross avoided-contact value assumed financially realizable.
- S02: Improve tracking link visibility: $40,000 one-time, $10,000 annual recurring, 15% contact reduction.
- S03: Improve status freshness and explanations: $90,000 one-time, $20,000 recurring, 25% reduction.
- S04: AI tracking assistant: $150,000 one-time, $45,000 recurring, 30% reduction.
- S05: Compare each independently against current state; do not add benefits. No measured adoption, delivery timeline or discount rate.

## Approved-for-exercise requirements (fictional)
- P01: Authenticated shoppers can find a tracking link from order details when a carrier URL exists.
- P02: If URL is missing, display an explanatory message and existing support route.
- P03: Do not expose another shopper's order; authorization must be enforced server-side.
- P04: Preserve existing order status and carrier data; no new prediction or AI assistant in scope.
- P05: Measure link discovery and tracking-related contact rate; baseline and target to be determined by product owner.
