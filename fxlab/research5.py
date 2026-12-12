"""Research 5 (paper only): diversified daily trend following across many markets.
Idea from research on 'time-series momentum / trend following': it has worked over decades when spread over
stocks, bonds, gold, commodities and currencies, not on one market alone. Rules are textbook and NOT tuned.
Data: Yahoo daily, dividend-adjusted ETFs + FX pairs, from 2007. Signal at today's close, trade at the next close.
Each market sized to ~10%/yr volatility (60-day), no leverage (weight capped at 100%), portfolio = average of markets.
Costs: 0.05% of traded value for ETFs, 0.01% for FX. FX swap/carry NOT counted.
Pass rules (set before looking): Sharpe >= 0.5 in BOTH halves (2007-2016, 2017-now), positive in >= 60% of years,
max drawdown (scaled to 10% vol) <= 25%, luck chance < 0.01/strategies. Buy & hold of the same markets is the benchmark."""
import json, datetime as dt
import numpy as np, pandas as pd, yfinance as yf

MARKETS = {"SPY": "US stocks", "QQQ": "US tech", "EWJ": "Japan stocks", "EFA": "Europe/Asia stocks", "EEM": "Emerging stocks",
           "TLT": "US long bonds", "IEF": "US 7-10y bonds", "GLD": "Gold", "SLV": "Silver", "DBC": "Commodities",
           "VNQ": "Real estate", "USDJPY=X": "USD/JPY", "EURUSD=X": "EUR/USD", "AUDUSD=X": "AUD/USD"}
COST = {k: (0.0001 if k.endswith("=X") else 0.0005) for k in MARKETS}
SPLIT = "2017-01-01"
rng = np.random.default_rng(11)


def load():
    px = {}
    for t in MARKETS:
        try:
            d = yf.download(t, start="2006-01-01", interval="1d", progress=False, auto_adjust=True)
            if isinstance(d.columns, pd.MultiIndex):
                d.columns = d.columns.get_level_values(0)
            c = d["Close"].dropna()
            c = c[c > 0]
            if len(c) > 1000:
                px[t] = c
        except Exception as e:
            print("skip", t, e)
    P = pd.DataFrame(px).sort_index()
    P.index = pd.to_datetime(P.index).tz_localize(None).normalize()
    P = P[~P.index.duplicated()]
    return P.ffill(limit=5)


def signals(P, kind):
    if kind == "tsmom_12m":   # sign of the last 12-month return, checked every day
        return np.sign(P / P.shift(252) - 1)
    if kind == "ema_50_200":
        return np.sign(P.ewm(span=50, adjust=False).mean() - P.ewm(span=200, adjust=False).mean())
    if kind == "breakout_100_50":  # enter on a 100-day high/low, leave on a 50-day low/high
        hi100, lo100 = P.rolling(100).max(), P.rolling(100).min()
        hi50, lo50 = P.rolling(50).max(), P.rolling(50).min()
        out = pd.DataFrame(0.0, index=P.index, columns=P.columns)
        for c in P.columns:
            s, p, a, b, x, y = 0.0, P[c].values, hi100[c].values, lo100[c].values, hi50[c].values, lo50[c].values
            arr = np.zeros(len(p))
            for i in range(len(p)):
                if np.isnan(p[i]) or np.isnan(a[i]):
                    s = 0.0
                elif s == 0 and p[i] >= a[i]:
                    s = 1.0
                elif s == 0 and p[i] <= b[i]:
                    s = -1.0
                elif s == 1 and p[i] <= y[i]:
                    s = 0.0
                elif s == -1 and p[i] >= x[i]:
                    s = 0.0
                arr[i] = s
            out[c] = arr
        return out
    if kind == "buy_and_hold":
        return pd.DataFrame(1.0, index=P.index, columns=P.columns).where(P.notna())
    raise ValueError(kind)


def portfolio(P, sig, long_only_cap=1.0):
    R = P.pct_change(fill_method=None)
    vol = R.rolling(60).std() * np.sqrt(252)
    w = (sig * (0.10 / vol)).clip(-long_only_cap, long_only_cap)
    w = w.shift(1)  # decided at yesterday's close, held today
    w = w.where(P.notna())
    gross = (w * R).sum(axis=1) / w.notna().sum(axis=1).replace(0, np.nan)
    turn = (w.diff().abs() * pd.Series(COST)).sum(axis=1) / w.notna().sum(axis=1).replace(0, np.nan)
    r = (gross - turn).dropna()
    return r[r.index >= "2007-06-01"], w


def stats(r):
    if len(r) < 200:
        return {}
    ann, vol = r.mean() * 252, r.std() * np.sqrt(252)
    eq = (1 + r).cumprod()
    dd = float((1 - eq / eq.cummax()).max())
    k = 0.10 / vol if vol > 0 else 1
    eq10 = (1 + r * k).cumprod()
    dd10 = float((1 - eq10 / eq10.cummax()).max())
    yrs = r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
    return {"return_%/yr": round(100 * ann, 1), "vol_%": round(100 * vol, 1), "sharpe": round(ann / vol, 2) if vol else None,
            "max_dd_%": round(100 * dd, 1), "max_dd_at_10%vol_%": round(100 * dd10, 1), "return_at_10%vol_%/yr": round(100 * ann * k, 1),
            "years_positive": f"{int((yrs > 0).sum())}/{len(yrs)}", "years": {int(y): round(100 * v, 1) for y, v in yrs.items()}}


def luck(r, n=3000, block=20):
    """block bootstrap of the de-meaned daily returns: chance a no-edge strategy shows this Sharpe or more"""
    x = r.values - r.values.mean()
    L = len(x)
    nb = L // block + 1
    obs = r.mean()
    hits = 0
    for _ in range(n):
        st = rng.integers(0, L - block, nb)
        s = np.concatenate([x[i:i + block] for i in st])[:L]
        hits += s.mean() >= obs
    return round(hits / n, 4)


def main():
    P = load()
    out = {"note": __doc__, "made": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"),
           "markets": {t: MARKETS[t] for t in P.columns}, "start": {t: str(P[t].first_valid_index())[:10] for t in P.columns},
           "end": str(P.index[-1])[:10], "strategies": {}}
    kinds = ["tsmom_12m", "ema_50_200", "breakout_100_50", "buy_and_hold"]
    ntest = 3
    for k in kinds:
        r, w = portfolio(P, signals(P, k))
        a, b = r[r.index < SPLIT], r[r.index >= SPLIT]
        res = {"all": stats(r), "2007-2016": stats(a), "2017-now": stats(b)}
        if k != "buy_and_hold":
            res["luck_chance"] = luck(r)
            sa, sb = res["2007-2016"].get("sharpe") or 0, res["2017-now"].get("sharpe") or 0
            yp = res["all"]["years_positive"].split("/")
            res["pass"] = bool(sa >= 0.5 and sb >= 0.5 and int(yp[0]) >= 0.6 * int(yp[1])
                               and res["all"]["max_dd_at_10%vol_%"] <= 25 and res["luck_chance"] < 0.01 / ntest)
            per = {}
            for t in P.columns:
                rr = (w[t] * P[t].pct_change(fill_method=None)).dropna()
                rr = rr[rr.index >= "2007-06-01"]
                per[MARKETS[t]] = round(float(rr.mean() / rr.std() * np.sqrt(252)), 2) if rr.std() > 0 else None
            res["sharpe_per_market"] = per
            res["now"] = {MARKETS[t]: ("buy" if v > 0 else "sell" if v < 0 else "flat") for t, v in signals(P, k).iloc[-1].items()}
        out["strategies"][k] = res
        print(k, {x: res[x] for x in res if x not in ("sharpe_per_market", "now")})
    json.dump(out, open("fx/research5.json", "w"), indent=1, ensure_ascii=False, default=float)


if __name__ == "__main__":
    main()
