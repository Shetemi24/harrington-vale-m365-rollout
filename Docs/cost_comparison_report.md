# Cost Comparison Report: Calling Plan vs Operator Connect vs Direct Routing (3 Years)

**Currency:** GBP. **Users:** 60 across Manchester and Leeds. **Horizon:** 36 months.

> **Important:** Every unit price below is a planning assumption, not a quote. Verify current Microsoft list prices and carrier quotes before presenting to the firm. Change the values in the Assumptions table and re run `scripts/cost_model.py`.

## Assumptions

| Item | Value | Applies to |
|---|---|---|
| Teams Phone Standard licence, per user per month | £6.50 | All three options |
| Domestic Calling Plan, per user per month | £9.00 | Calling Plan |
| Operator Connect carrier bundle, per user per month | £5.00 | Operator Connect |
| SIP trunk, per user per month | £4.00 | Direct Routing |
| SBC (hosted, resilient pair) per month | £250 | Direct Routing |
| One off setup and number porting | CP £0, OC £500, DR £3000 | Per option |

Resource accounts (reception, two auto attendants, three queues) use the free Teams Phone Resource Account licence. Calling Plan outbound from queues additionally needs a Domestic Calling Plan or Pay As You Go Calling Plan licence assigned to the resource account. Include this in the final quote.

## Three year comparison

| Option | Monthly run cost | 3 year total |
|---|---|---|
| Calling Plan | £930 | £33,480 |
| Operator Connect | £690 | £25,340 |
| Direct Routing | £880 | £34,680 |

Lowest 3 year cost under these assumptions: **Operator Connect**.

## Pros and cons

| Option | Pros | Cons |
|---|---|---|
| Calling Plan | Single vendor and invoice. No telephony infrastructure. Fastest to deploy. Simple for a 60 person firm with no telecom specialist. | Highest per user cost. Limited number porting flexibility and fewer carrier features. Minute caps on plans. |
| Operator Connect | Carrier managed integration in the Teams admin centre. Competitive minutes. Keeps existing carrier relationship and numbers. Low setup effort. | Depends on a carrier that supports Operator Connect. Two contracts. Carrier SLA governs call quality. |
| Direct Routing | Maximum flexibility. Can connect legacy analogue devices and survivable branch gateways. Works with any SIP carrier. | Needs an SBC, certificates, and SIP expertise. Highest setup and support burden. Most operational risk for a small IT team. |

## Recommendation

For a 60 person firm retiring a PBX, Operator Connect is the best balance of cost and operational simplicity if the firm's current carrier is a certified operator. If not, choose Calling Plan for simplicity. Direct Routing only makes sense if analogue devices, call recording partners, or unusual carrier terms require it.

## Related Teams Phone dependencies

* Compliance recording for the 10 named partners is policy based and needs a Microsoft certified compliance recording partner application. Teams Premium covers meeting features such as watermarking and advanced protection, not call recording. Verify licensing with Microsoft before the design is signed off.
* Emergency calling: configure emergency addresses and dynamic emergency calling per office. Required by UK regulation.
