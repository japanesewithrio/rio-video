"""Research 8 (paper only).
Part 1 - news days: does Bot A's A3 rule set do better if it stays out around central-bank decisions?
  Event dates from official calendars: FOMC (federalreserve.gov) and BoJ (boj.or.jp; 2024 dates from the BoJ's
  published schedule, typed from memory - check before reuse). Event time: FOMC 19:00 UTC, BoJ 03:00 UTC on the decision day.
  F1 = no new trades from 12h before to 12h after an event that touches the pair; F2 = F1 + close open trades 1h before.
Part 2 - a yen version of Bot E: portfolios a Japan resident can actually buy (TOPIX ETF 1306.T, Japan bond ETF 2510.T,
  gold in yen 1540.T, US ETFs converted to yen), all with the same pass rules as research7."""
import json, datetime as dt, os, sys
import numpy as np, pandas as pd, yfinance as yf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import research4 as R4  # noqa: E402
import research5 as R5  # noqa: E402
import research7 as R7  # noqa: E402

FOMC = ["2024-01-31", "2024-03-20", "2024-05-01", "2024-06-12", "2024-07-31", "2024-09-18", "2024-11-07", "2024-12-18",
        "2025-01-29", "2025-03-19", "2025-05-07", "2025-06-18", "2025-07-30", "2025-09-17", "2025-10-29", "2025-12-10",
        "2026-01-28", "2026-03-18", "2026-04-29", "2026-06-17", "2026-07-29", "2026-09-16", "2026-10-28", "2026-12-09"]
BOJ = ["2024-01-23", "2024-03-19", "2024-04-26", "2024-06-14", "2024-07-31", "2024-09-20", "2024-10-31", "2024-12-19",
       "2025-01-24", "2025-03-19", "2025-05-01", "2025-06-17", "2025-07-31", "2025-09-19", "2025-10-30", "2025-12-19",
       "2026-01-23", "2026-03-19", "2026-04-28", "2026-06-16", "2026-07-31", "2026-09-18", "2026-10-30", "2026-12-18"]


def events_for(pair):
    ev = []
    if "USD" in pair:
        ev += [pd.Timestamp(d + " 19:00", tz="UTC") for d in FOMC]
    if "JPY" in pair:
        ev += [pd.Timestamp(d + " 03:00", tz="UTC") for d in BOJ]
    return sorted(ev)


def run_ev(d, cost, ev, mode):
    """research4.run with trend + 3 ATR stop + 2R target (A3), plus the news-day rule"""
    O, H, L, C = (d[k].values for k in ("Open", "High", "Low", "Close"))
    e20, e50, rsi, atr, dtr = (d[k].values for k in ("ema20", "ema50", "rsi", "atr", "dtrend"))
    idx = d.index
    evs = np.array([e.value for e in ev], dtype="int64") if ev else np.array([], dtype="int64")
    near = lambda u, a, b: len(evs) and np.any((evs - u.value >= -a * 3600e9) & (evs - u.value <= b * 3600e9))
    pos, pend, out = None, None, []
    for i in range(60, len(d)):
        u = idx[i]
        fri_late = u.weekday() == 4 and u.hour >= 19
        if pend is not None:
            s, dist = pend
            e = O[i] + s * cost / 2
            pos = {"s": s, "e": e, "stop": e - s * dist, "tp": e + s * 2.0 * dist, "dist": dist, "t": u}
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
            elif fri_late or (mode == "F2" and near(u, 0, 1)):  # F2: event within the next hour -> close at this bar's close
                ex = C[i]
            if ex is not None:
                ex -= s * cost / 2
                out.append((pos["t"], (ex - pos["e"]) * s / pos["dist"]))
                pos = None
        if pos or np.isnan(atr[i]) or atr[i] <= 0:
            continue
        if (u.weekday() == 4 and u.hour >= 15) or not (7 <= u.hour <= 20):
            continue
        if mode in ("F1", "F2") and near(u, 12, 12):
            continue
        sig = 0
        if e20[i] > e50[i] and 50 < rsi[i] < 70 and C[i] > e20[i]:
            sig = 1
        elif e20[i] < e50[i] and 30 < rsi[i] < 50 and C[i] < e20[i]:
            sig = -1
        if sig == 0 or dtr[i] != sig:
            continue
        pend = (sig, 3.0 * atr[i])
    return out


def part1():
    data = {}
    for t in R4.PAIRS:
        try:
            x = R4.load(t)
            if len(x) > 2000:
                data[t] = R4.ind(x)
        except Exception as e:
            print("skip", t, e)
    res = {}
    for mode in ("A3", "F1", "F2"):
        per, pooled = {}, []
        for t, d in data.items():
            tr = run_ev(d, R4.PAIRS[t], events_for(t.replace("=X", "")), mode)
            per[t.replace("=X", "")] = R4.stats(tr, d.index[len(d) // 2])
            pooled += tr
        allmid = min(d.index[len(d) // 2] for d in data.values())
        tot = R4.stats(sorted(pooled), allmid)
        tot["luck_chance"] = R4.luck([x[1] for x in pooled])
        tot["pairs_positive"] = f"{sum(1 for v in per.values() if v['R'] > 0)}/{len(per)}"
        res[mode] = {"all": tot, "per_pair": per}
        print("news", mode, tot)
    return res


def load_yen():
    P = R5.load()
    fx = P["USDJPY=X"]
    Y = P[[c for c in P.columns if not c.endswith("=X")]].mul(fx, axis=0)
    for t in ("1306.T", "2510.T", "1540.T"):
        try:
            d = yf.download(t, start="2006-01-01", interval="1d", progress=False, auto_adjust=True)
            if isinstance(d.columns, pd.MultiIndex):
                d.columns = d.columns.get_level_values(0)
            c = d["Close"].dropna()
            c.index = pd.to_datetime(c.index).tz_localize(None).normalize()
            Y[t] = c[c > 0].reindex(Y.index).ffill(limit=5)
            print("loaded", t, str(c.index[0])[:10], len(c))
        except Exception as e:
            print("skip", t, e)
    return Y


def part2():
    Y = load_yen()
    R5.COST.update({c: 0.0005 for c in Y.columns})
    have = lambda *c: all(x in Y.columns and Y[x].notna().sum() > 1000 for x in c)
    S = {}
    S["0 100% US stocks in yen (hold)"] = R7.flat(Y, R7.fixed(Y, {"SPY": 1.0}))
    S["1 60/40 US stocks/US bonds in yen + vol control (= Bot E in yen)"] = R7.vol_target(R7.flat(Y, R7.fixed(Y, {"SPY": 0.6, "IEF": 0.4})))
    if have("2510.T"):
        S["2 60% US stocks + 40% Japan bonds, vol control"] = R7.vol_target(R7.flat(Y, R7.fixed(Y, {"SPY": 0.6, "2510.T": 0.4})))
    if have("1306.T", "2510.T"):
        S["3 40% US + 20% Japan stocks + 40% Japan bonds, vol control"] = R7.vol_target(R7.flat(Y, R7.fixed(Y, {"SPY": 0.4, "1306.T": 0.2, "2510.T": 0.4})))
        S["4 same as 3 without vol control (simple)"] = R7.flat(Y, R7.fixed(Y, {"SPY": 0.4, "1306.T": 0.2, "2510.T": 0.4}))
    if have("1306.T", "2510.T", "1540.T"):
        S["5 40% US + 20% Japan stocks + 30% Japan bonds + 10% gold, vol control"] = R7.vol_target(
            R7.flat(Y, R7.fixed(Y, {"SPY": 0.4, "1306.T": 0.2, "2510.T": 0.3, "1540.T": 0.1})))
    S["6 world stocks 60 (US 40, Europe/Asia 15, emerging 5) + US bonds 40, vol control"] = R7.vol_target(
        R7.flat(Y, R7.fixed(Y, {"SPY": 0.4, "EFA": 0.15, "EEM": 0.05, "IEF": 0.4})))
    base = R5.stats(S["1 60/40 US stocks/US bonds in yen + vol control (= Bot E in yen)"])["sharpe"]
    n = len(S) - 1
    res = {}
    for k, r in S.items():
        r = r.dropna()
        r = r[r != 0].index.min() and r[r.index >= r[r != 0].index.min()]
        res[k] = R7.evaluate(r, base - 0.1, n)  # here 'pass' means: our rules + at least as good as Bot E in yen
        s = res[k]["all"]
        print("yen", k, "| sharpe", s["sharpe"], res[k]["2007-2016"].get("sharpe"), res[k]["2017-now"].get("sharpe"), "| ret", s["return_%/yr"],
              "| dd", s["max_dd_%"], "| yrs+", s["years_positive"], "| pass", res[k]["pass"], "| from", str(r.index[0])[:10])
    return res


def main():
    out = {"note": __doc__, "made": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"), "fomc": FOMC, "boj": BOJ}
    out["news_days"] = part1()
    out["yen_portfolios"] = part2()
    json.dump(out, open("fx/research8.json", "w"), indent=1, ensure_ascii=False, default=float)


if __name__ == "__main__":
    main()
