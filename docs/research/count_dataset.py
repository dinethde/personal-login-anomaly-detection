"""Counts facts in the RBA file. Standard library only. Reads, never changes, the CSV.
Usage: python3 -I count_dataset.py <csv> <out.json>"""
import csv, json, sys
from collections import Counter

src, out = sys.argv[1:3]
rows = unsorted = bad = 0
prev = ''
miss, dash, flags, month, dev, cty, atkcty = (Counter() for _ in range(7))
succ, norm, allu, rtt_have = (Counter() for _ in range(4))
takeovers = []
with open(src, newline='', encoding='utf-8') as f:
    r = csv.reader(f)
    head = next(r)
    for x in r:
        rows += 1
        if len(x) != 16:
            bad += 1
            continue
        _, t, u, rtt, ip, c, reg, city, asn, ua, br, os_, d, s, a, k = x
        for h, v in zip(head, x):
            if v == '': miss[h] += 1
            elif v == '-': dash[h] += 1
        s, a, k = s == 'True', a == 'True', k == 'True'
        if t < prev: unsorted += 1
        prev = t
        m = t[:7]
        flags[(s, a, k)] += 1
        month[(m, 'all')] += 1
        allu[u] += 1
        dev[d] += 1
        cty[c] += 1
        if rtt: rtt_have[s] += 1
        if a:
            month[(m, 'attack')] += 1
            atkcty[c] += 1
        if k:
            month[(m, 'takeover')] += 1
            takeovers.append(dict(t=t, u=u, past_success=succ[u], country=c, device=d,
                                  success=s, attack=a, rtt=rtt != ''))
        if s:
            succ[u] += 1
            if not a and not k:
                norm[u] += 1
                month[(m, 'normal')] += 1

def bands(C):
    return {n: sum(lo <= v <= hi for v in C.values()) for n, lo, hi in
            [('1', 1, 1), ('2-3', 2, 3), ('4-7', 4, 7), ('8-19', 8, 19), ('20+', 20, 10**9)]}

json.dump(dict(
    rows=rows, bad_rows=bad, unsorted=unsorted, header=head, users=len(allu),
    users_with_success=len(succ), users_with_normal=len(norm),
    flags={f'success={a} attack={b} takeover={c}': n for (a, b, c), n in flags.items()},
    empty=miss, dash=dash, month={f'{a} {b}': n for (a, b), n in sorted(month.items())},
    device=dev, top_country=cty.most_common(8), attack_country=atkcty.most_common(8),
    bands_success=bands(succ), bands_normal=bands(norm),
    normal_users_5plus=sum(v >= 5 for v in norm.values()),
    normal_rows_5plus=sum(v for v in norm.values() if v >= 5),
    normal_users_5_20=sum(5 <= v <= 20 for v in norm.values()),
    normal_rows_5_20=sum(v for v in norm.values() if 5 <= v <= 20),
    rtt_present={str(a): n for a, n in rtt_have.items()},
    takeover_users=len({x['u'] for x in takeovers}), takeovers=takeovers), open(out, 'w'), indent=1)
