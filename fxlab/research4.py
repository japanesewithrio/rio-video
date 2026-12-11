"""Research 4 (paper only): can Bot A's lessons make a better hourly bot?
Lessons from Bot A live (60 trades, PF 0.74) and fx/backtest.json (PF ~1.0 with costs):
  L1 it trades against the big (daily) trend, L2 its 1.5 ATR stop is hit by normal noise (38/60 stopped),
  L3 hourly noise + costs eat a small edge, L4 it trades in any volatility.
Each variant fixes one or more lessons. Tested on 6 pairs, 2 years of 1h bars (Yahoo), entries at the NEXT bar's open,
costs per pair, gapped stops filled at the open, weekend exit. Results in R (1R = the risk of one trade).
A variant only 'passes' if: pooled PF >= 1.2, both halves positive, >= 4/6 pairs positive, luck chance < 0.05/variants."""
import json, datetime as dt
import numpy as np, pandas as pd, yfinance as yf

PAIRS = {"USDJPY=X": 0.010, "EURJPY=X": 0.020, "GBPJPY=X": 0.030, "EURUSD=X": 0.00010, "GBPUSD=X": 0.00015, "AUDUSD=X": 0.00015}
rng = np.random.default_rng(7)


def load(t):
    d = yf.download(t, period="730d", interval="1h", progress=False, auto_adjust=False)
    if isinstance(d.columns, pd.MultiIndex):
        d.columns = d.columns.get_level_values(0)
    d = d.dropna(subset=["Open", "High", "Low", "Close"])
    d = d[(d["High"] >= d["Low"]) & (d["Close"] > 0)]
    if d.index.tz is None:
        d.index = d.index.tz_localize("UTC")
    return d.tz_convert("UTC")


def ind(d):
    d = d.copy()
    c = d["Close"]
    d["ema20"] = c.ewm(span=20, adjust=False).mean()
    d["ema50"] = c.ewm(span=50, adjust=False).mean()
    x = c.diff()
    up = x.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean()
    dn = (-x.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean()
    d["rsi"] = 100 - 100 / (1 + up / dn.replace(0, np.nan))
    tr = pd.concat([d["High"] - d["Low"], (d["High"] - c.shift()).abs(), (d["Low"] - c.shift()).abs()], axis=1).max(axis=1)
    d["atr"] = tr.rolling(14).mean()
    d["atr_pct"] = d["atr"].rolling(500, min_periods=200).rank(pct=True)
    # daily trend known at the start of the day: yesterday's daily close vs its 50-day EMA (no look-ahead)
    day = c.resample("1D").last().dropna()
    dtr = np.sign(day - day.ewm(span=50, adjust=False).mean()).shift(1)
    d["dtrend"] = dtr.reindex(d.index, method="ffill")
    return d


def to4h(d):
    o = d.resample("4h").agg({"Open": "first", "High": "max", "Low": "min", "Close": "last"}).dropna()
    return o


def run(d, cost, stop=1.5, tp=2.0,  # stop in ATR, tp in R (multiples of the stop distance)
        trend=False, vol=False, long_only=False, sessions=True):
    O, H, L, C = (d[k].values for k in ("Open", "High", "Low", "Close"))
    e20, e50, rsi, atr, ap, dtr = (d[k].values for k in ("ema20", "ema50", "rsi", "atr", "atr_pct", "dtrend"))
    idx = d.index
    pos, pend, out = None, None, []
    for i in range(60, len(d)):
        u = idx[i]
        fri_late = u.weekday() == 4 and u.hour >= 19
        if pend is not None:  # enter at this bar's open
            s, dist = pend
            e = O[i] + s * cost / 2
            pos = {"s": s, "e": e, "stop": e - s * dist, "tp": e + s * tp * dist, "dist": dist, "t": u}
            pend = None
        if pos:
            s = pos["s"]
            ex = None
            if s == 1 and L[i] <= pos["stop"]:
                ex = min(O[i], pos["stop"])
            elif s == -1 and H[i] >= pos["stop"]:
                ex = max(O[i], pos["stop"])
            elif s == 1 and H[i] >= pos["tp"]:
                ex = max(O[i], pos["tp"])
            elif s == -1 and L[i] <= pos["tp"]:
                ex = min(O[i], pos["tp"])
            elif fri_late:
                ex = C[i]
            if ex is not None:
                ex -= s * cost / 2
                out.append((pos["t"], (ex - pos["e"]) * s / pos["dist"]))
                pos = None
        if pos or np.isnan(atr[i]) or atr[i] <= 0:
            continue
        if (u.weekday() == 4 and u.hour >= 15) or (sessions and not (7 <= u.hour <= 20)):
            continue
        sig = 0
        if e20[i] > e50[i] and 50 < rsi[i] < 70 and C[i] > e20[i]:
            sig = 1
        elif e20[i] < e50[i] and 30 < rsi[i] < 50 and C[i] < e20[i]:
            sig = -1
        if sig == 0 or (long_only and sig < 0):
            continue
        if trend and not (dtr[i] == sig):
            continue
        if vol and not (0.2 <= ap[i] <= 0.8):
            continue
        pend = (sig, stop * atr[i])
    return out


def stats(tr, mid):
    r = np.array([x[1] for x in tr]) if tr else np.zeros(0)
    w, l = r[r > 0].sum(), -r[r <= 0].sum()
    eq = np.cumsum(r) if len(r) else np.zeros(1)
    dd = float((np.maximum.accumulate(np.concatenate([[0], eq])) - np.concatenate([[0], eq])).max())
    h1 = sum(x[1] for x in tr if x[0] < mid)
    return {"trades": len(r), "R": round(float(r.sum()), 1), "pf": round(float(w / l), 2) if l > 0 else None,
            "win%": round(100 * float((r > 0).mean()), 1) if len(r) else 0, "max_dd_R": round(dd, 1),
            "R_first_year": round(h1, 1), "R_second_year": round(float(r.sum()) - h1, 1)}


def luck(r, n=4000):
    """chance that a strategy with NO edge (mean 0) shows a mean this high: bootstrap of the de-meaned trades"""
    if len(r) < 20:
        return 1.0
    r = np.asarray(r)
    z = r - r.mean()
    m = z[rng.integers(0, len(z), (n, len(z)))].mean(axis=1)
    return round(float((m >= r.mean()).mean()), 4)


VARIANTS = {
    "A0 Bot A as it is (1h)": dict(),
    "A1 + only with the daily trend (L1)": dict(trend=True),
    "A2 + wider stop 3 ATR, target 2R (L2)": dict(stop=3.0, tp=2.0),
    "A3 trend + wider stop (L1+L2)": dict(trend=True, stop=3.0, tp=2.0),
    "A4 + normal volatility only (L4)": dict(vol=True),
    "A5 trend + wider stop + volatility": dict(trend=True, stop=3.0, tp=2.0, vol=True),
    "A6 buy only (carry side)": dict(long_only=True),
    "B0 same rules on 4h bars (L3)": dict(_4h=True),
    "B1 4h + daily trend (L1+L3)": dict(_4h=True, trend=True),
    "B2 4h + trend + wider stop (L1+L2+L3)": dict(_4h=True, trend=True, stop=3.0, tp=2.0),
}


def main():
    data = {}
    for t in PAIRS:
        try:
            d = load(t)
            if len(d) > 2000:
                data[t] = d
        except Exception as e:
            print("skip", t, e)
    out = {"note": __doc__, "made": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"),
           "pairs": list(data), "bars": {t: len(d) for t, d in data.items()},
           "period": {t: [str(d.index[0])[:16], str(d.index[-1])[:16]] for t, d in data.items()}, "variants": {}}
    nvar = len(VARIANTS)
    for name, kw in VARIANTS.items():
        kw = dict(kw)
        h4 = kw.pop("_4h", False)
        per, pooled = {}, []
        for t, d in data.items():
            dd = ind(to4h(d) if h4 else d)
            mid = dd.index[len(dd) // 2]
            tr = run(dd, PAIRS[t], sessions=not h4, **kw)
            per[t.replace("=X", "")] = stats(tr, mid)
            pooled += tr
        allmid = min(d.index[len(d) // 2] for d in data.values())
        tot = stats(sorted(pooled), allmid)
        r = [x[1] for x in pooled]
        tot["luck_chance"] = luck(r)
        pos_pairs = sum(1 for v in per.values() if v["R"] > 0)
        tot["pairs_positive"] = f"{pos_pairs}/{len(per)}"
        tot["pass"] = bool((tot["pf"] or 0) >= 1.2 and tot["R_first_year"] > 0 and tot["R_second_year"] > 0
                           and pos_pairs >= 4 and tot["luck_chance"] < 0.05 / nvar)
        out["variants"][name] = {"all": tot, "per_pair": per}
        print(name, tot)
    json.dump(out, open("fx/research4.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
