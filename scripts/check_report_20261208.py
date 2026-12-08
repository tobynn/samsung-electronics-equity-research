#!/usr/bin/env python3
"""Check selected report arithmetic against the archived Q3 valuation inputs.

This does not validate management forecasts, individual asset classifications or
share-class allocation. Monetary inputs are KRW billion unless stated otherwise.
"""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
model = json.loads((root / 'data/q3_valuation.json').read_text(encoding='utf-8'))
rows, assumptions = model['rows'], model['assumptions']
for row in rows:
    calc = row['ebit'] * (1 - assumptions['tax']) + row['da'] - row['capex'] - row['dnwc']
    assert abs(calc - row['fcff']) < 0.01, (row['year'], calc, row['fcff'])
pv = sum(row['fcff'] / (1 + assumptions['wacc']) ** (i + 1) for i, row in enumerate(rows))
assert abs(pv - model['DCF']['pv_fcff']) < 0.01
assert abs(605443.984 + 8667.593 - 614111.577) < 0.00001
assert abs(90800.375 + 123973.901 + 48.606 - 214822.882) < 0.00001
assert abs((2027 * 0 + 756000) * .01 * .74 - 5594.4) < 0.01
assert abs(10000 / 1.095 / 6566.563106 * 1000 - 1391.0) < 1
assert abs(model['RIM']['rows'][0]['begin_book'] - model['RIM']['book26'] - 15000) < 0.01
print('PASS: FCFF, present value, balance sheet and sensitivity arithmetic')
print('FLAG: RIM book26 and 2027 begin_book differ by KRW 15 trillion; investigate before using target')
