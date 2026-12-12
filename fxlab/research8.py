"""Research 8 (paper only): does Bot E's stop rule (sell everything for good at -15% from the start) help or hurt?
Same engine rules as Bot E in fx.py: SPY 60 / IEF 40, scaled to 10% volatility (60 days, cap 100%), rebalanced monthly or when a
weight drifts > 5 points, 0.05% cost, cash earns 0. Every month since 2007 is used as a start date, each start is held 5 years.
Stop choices were fixed BEFORE looking: none, -15% from start (now), -25% from start. Overlapping windows are not independent."""
import json, os, sys
import datetime as dt
import numpy as np, pandas as pd, yfinance as yf

MIX, LOOK, TARGET, DRIFT, COST = np.array([0.6, 0.4]), 60, 0.10, 0.05, 0.0005
STOPS = {"no stop": None, "-15% from start (now)": 0.15, "-25% from start": 0.25}


def load():
    cols = {}
    for t in ("SPY", "IEF", "USDJPY=X"):
        d = yf.download(t, start="2006-01-01", interval="1d", progress=False, auto_adjust=True)
        if isinstance(d.columns, pd.MultiIndex):
            d.columns = d.columns.get_level_values(0)
        c = d["Close"].dropna()
        c.index = pd.to_datetime(c.index).tz_localize(None).normalize()
        cols[t] = c[c > 0]
    P = pd.DataFrame({"SPY": cols["SPY"], "IEF": cols["IEF"]}).dropna()
    fx = cols["USDJPY=X"].reindex(P.index, method="ffill")
    return P[P.index.date < dt.datetime.now(dt.timezone.utc).date()], fx


def scales(P):
    rp = (P.pct_change() * MIX).sum(axis=1, min_count=2)
    return (TARGET / (rp.rolling(LOOK).std() * np.sqrt(252))).clip(upper=1.0).values


def run(P, k, i0, i1, stop=None, start=1000.0):
    """equity in USD for closes i0..i1"""
    p, months = P.values, P.index.strftime("%Y-%m").values
    vals, cash, month, out, stopped = np.zeros(2), start, None, [], False
    for i in range(i0, i1 + 1):
        if i > i0:
            vals = vals * p[i] / p[i - 1]
        eq = cash + vals.sum()
        if not stopped:
            tgt = k[i] * MIX
            if month != months[i] or np.abs(vals / eq - tgt).max() > DRIFT:
                eq -= np.abs(tgt - vals / eq).sum() * eq * COST
                vals, month = tgt * eq, months[i]
                cash = eq - vals.sum()
            if stop is not None and eq <= start * (1 - stop):
                stopped, vals, cash = True, np.zeros(2), eq
        out.append(eq)
    return np.array(out), stopped


def maxdd(e):
    return float((1 - e / np.maximum.accumulate(e)).max())


def main():
    P, fx = load()
    k = scales(P)
    first = LOOK + 2
    ms = pd.Series(range(len(P)), index=P.index)
    starts = [int(x) for x in ms.groupby(P.index.strftime("%Y-%m")).min() if x >= first]
    H = 252 * 5
    starts = [s for s in starts if s + H < len(P)]
    out = {"note": __doc__, "from": str(P.index[first].date()), "end": str(P.index[-1].date()), "starts": len(starts), "usd": {}, "yen": {}}
    for view in ("usd", "yen"):
        for name, st in STOPS.items():
            fin, dds, hit = [], [], 0
            for s in starts:
                e, was = run(P, k, s, s + H, st)
                if view == "yen":
                    f = fx.values[s:s + H + 1]
                    e = e * f / f[0]
                fin.append(e[-1]); dds.append(maxdd(e)); hit += was
            fin = np.array(fin)
            out[view][name] = {"stopped_out_of_starts": f"{hit}/{len(starts)}", "median_end_$1000": round(float(np.median(fin))), "worst_end": round(float(fin.min())),
                               "best_end": round(float(fin.max())), "lost_money_%": round(100 * float((fin < 1000).mean()), 1), "worst_drawdown_%": round(100 * max(dds), 1),
                               "median_drawdown_%": round(100 * float(np.median(dds)), 1)}
    e, _ = run(P, k, first, len(P) - 1)
    out["full_period"] = {"end_$1000": round(float(e[-1])), "max_drawdown_%": round(100 * maxdd(e), 1)}
    six = [run(P, k, s, s + 126)[0] for s in starts]
    out["six_month_gate"] = {"profit_after_6m_%": round(100 * float(np.mean([x[-1] > 1000 for x in six])), 1),
                             "dd_over_10%_within_5y_%": round(100 * float(np.mean([maxdd(run(P, k, s, s + H)[0]) > 0.10 for s in starts])), 1)}
    json.dump(out, open("fx/research8.json", "w"), indent=1)
    print(json.dumps({a: b for a, b in out.items() if a != "note"}, indent=1))


if __name__ == "__main__":
    main()
