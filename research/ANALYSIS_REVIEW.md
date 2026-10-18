> **이전 버전 참고 자료**: 2026-10-18 통합 보고서가 현재 기준입니다. 아래의 과거 숫자는 현재 목표가로 사용하지 않습니다. [현재 보고서](../report/FINAL_REPORT.md) · [이전 원본](../archive/pre-v2/research/ANALYSIS_REVIEW.md)

# Analysis Review — Samsung Electronics

**Review date:** 2026-10-12  
**Latest confirmed actuals in model:** 2Q2026; 3Q2026 consolidated sales / operating profit remain labelled preliminary

## What was weak and what changed

| Area | Review finding | Improvement in this revision | Remaining evidence gate |
|---|---|---|---|
| Loss-making segment PER | Foundry & S.LSI had negative normalized EPS multiplied by a positive 2x PER, producing a negative value contribution. This conflicts with the model’s own rule to exclude negative EPS. | Foundry EPS is now excluded from the PER denominator (`N/M`, zero contribution to PER). The note explicitly says zero means excluded from PER, not zero economic value. Foundry remains separately represented in SOTP scenarios. | Revisit only after earnings are positive and normalized; use an operating-value approach for losses / turnaround scenarios. |
| DCF scope | DCF said “normalised DS margins” while its revenue series appeared company-wide, so the enterprise cash-flow perimeter was unclear. | DCF now explicitly uses consolidated revenue and EBIT margin and is identified as a company-level cash-flow cross-check to segment SOTP. | Reconcile consolidated EBIT to segment profits plus corporate / elimination items when reported segment detail is available. |
| Net cash addition | SOTP and DCF both added KRW 350tn without showing how the 2Q26 reported balance-sheet net cash grows to this 2027 scenario. | DCF now references the single SOTP net-cash input instead of a second embedded hardcode; SOTP labels KRW 350tn as an analyst scenario, not a reported figure. | Build a cash bridge from reported cash/debt through CAPEX, dividends/buybacks, acquisitions, FX and other investing/financing flows. Run a per-share sensitivity on net cash. |
| Memory premium precision | Product pools are separated, but the 5.5x base and product-specific premium / discount turns are still analyst scenario inputs, not observed fair-value multiples. | The workbook’s evidence gates are kept explicit: qualification, yield, shipment, realized margin, cycle normalization, reinvestment and double-count checks. The premium is framed as a scenario, not a peer-derived fact. | Calibrate product multiples against dated segment transactions / comparable memory-cycle data, or show a neutral-base case with HBM uplift only in sensitivities until evidence exists. |
| RIM terminal value | Terminal residual income previously omitted the next-period growth factor. | The terminal RI formula now includes `(1+g)` before capitalization at `CoE-g`; the workbook output is about KRW 173,444/share. | 12% terminal ROE and 2.5% growth remain scenario inputs. |
| 3Q preliminary vs full results | Preliminary group sales / operating profit do not establish segment profitability, net income, cash flow, or balance sheet. | The vintage policy preserves the preliminary label and the 2026-10-29 confirmed-results trigger. | Do not update segment SOTP, net cash or RIM book value from a group-level preliminary release alone. |

## Company-specific thesis to test

Samsung must be valued as several different businesses: **DS memory** has HBM / server DRAM duration plus cyclical DRAM/NAND; **Foundry & S.LSI** depends on node yield, customer loading and capital intensity; **DX** depends on product mix and component cost; **SDC** is display-cycle and utilization-sensitive; **Harman** has auto/audio order and margin dynamics. AI exposure alone does not justify a premium: incremental profit must survive yield loss, depreciation and reinvestment, then convert to free cash flow.

## Peer rule

Use SK hynix / Micron for memory economics, TSMC for foundry operating benchmarks, display peers for OLED-cycle context, and device brands only as demand references for DX. Do not use one conglomerate PER to value all earnings pools. Negative or near-zero EPS is N/M in PER; value turnaround segments through explicit scenario cash flows or operating multiples with a disclosed recovery path.

## Release gate

After confirmed 3Q results, reconcile segment EBIT to consolidated EBIT; refresh net cash and equity attribution; rebuild the cash bridge; and rerun product-mix sensitivities before quoting a single central value. Primary-source starting points: [Samsung Electronics earnings releases](https://www.samsung.com/global/ir/financial-information/earnings-release/), [Samsung earnings presentations](https://www.samsung.com/global/ir/reports-disclosures/earnings-release/), [DART](https://dart.fss.or.kr/).
