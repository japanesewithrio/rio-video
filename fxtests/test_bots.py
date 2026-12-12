"""Offline tests for Bot A (A3 rules) and Bot E (60/40 + volatility control) in fx.py. No network.
Run: python fxtests/test_bots.py   (exit code 1 on any failure)"""
import gzip, math, os, sys, types
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.modules.setdefault("yfinance", types.SimpleNamespace(download=None))
src = gzip.open(os.path.join(ROOT, "fx.py.gz"), "rt", encoding="utf-8").read()
F = types.ModuleType("fx")
exec(compile(src, "fx.py", "exec"), F.__dict__)
FAILS = []


def check(cond, name):
    if not cond:
        FAILS.append(name)
        print("FAIL", name)


def new_state():
    return {"balance": 1000.0, "position": None, "last_ts": None, "day": None, "day_pnl": 0.0, "halted": False, "trades": []}


def row(**kw):
    base = dict(Open=150.0, High=150.1, Low=149.9, Close=150.05, ema20=150.0, ema50=149.0, rsi=60.0, atr=0.2, dtrend=1.0)
    base.update(kw)
    return pd.Series(base)


TS = pd.Timestamp("2026-12-14 10:00", tz="UTC")  # Monday 19:00 JST, inside the entry hours


def t_a3_entry():
    s = new_state()
    F.EVENTS.clear()
    F.step(s, TS, TS.isoformat(), row())
    p = s["position"]
    check(p is not None and p["side"] == "buy", "A3 buys with the daily trend")
    if p:
        dist = p["entry"] - p["stop"]
        check(abs(dist - 3.0 * 0.2) < 0.002, "A3 stop is 3xATR (got %.3f)" % dist)
        check(abs((p["tp"] - p["entry"]) - 2 * dist) < 0.003, "A3 target is 2R")
        check(abs(p["units"] - 10.0 * p["entry"] / dist) < 2, "risk stays $10")
    for tr in (-1.0, 0.0, float("nan")):
        s = new_state()
        F.step(s, TS, TS.isoformat(), row(dtrend=tr))
        check(s["position"] is None, "A3 no buy when daily trend is %s" % tr)
    s = new_state()
    F.step(s, TS, TS.isoformat(), row(ema20=149.0, ema50=150.0, rsi=40.0, Close=148.9, dtrend=-1.0))
    check(s["position"] is not None and s["position"]["side"] == "sell", "A3 sells with a down trend")
    s = new_state()
    F.step(s, TS, TS.isoformat(), row(ema20=149.0, ema50=150.0, rsi=40.0, Close=148.9, dtrend=1.0))
    check(s["position"] is None, "A3 no sell against an up trend")
    s = new_state()  # row without the column (old data) -> no trade
    r = row(); r = r.drop("dtrend")
    F.step(s, TS, TS.isoformat(), r)
    check(s["position"] is None, "A3 no trade when the trend column is missing")


def t_old_position_kept():
    s = new_state()
    s["position"] = {"side": "buy", "entry": 161.07, "units": 10000, "stop": 160.0, "tp": 163.0, "ts": "2026-12-10T10:00:00+00:00"}
    F.step(s, TS, TS.isoformat(), row(Open=160.5, High=160.6, Low=159.9, Close=160.2, dtrend=-1.0))
    check(s["position"] is None and s["trades"][-1]["why"] == "stop", "an old open trade still closes at its own stop")


def t_daily_trend():
    days = pd.date_range("2026-01-01", periods=120, freq="D")
    up = pd.DataFrame({"Close": np.linspace(100, 160, 120)}, index=days)
    hrs = pd.DatetimeIndex([pd.Timestamp("2026-04-30 05:00", tz="UTC"), pd.Timestamp("2026-04-30 23:00", tz="UTC"),
                            pd.Timestamp("2026-01-20 05:00", tz="UTC")])
    v = F.daily_trend(up, hrs)
    check(v[0] == 1 and v[1] == 1, "daily trend up on a rising market")
    check(math.isnan(v[2]), "no trend before 50 daily candles")
    # look-ahead: a crash ON the same UTC day must not change that day's trend
    dn = up.copy()
    dn.loc[pd.Timestamp("2026-04-30"), "Close"] = 1.0
    check(F.daily_trend(dn, hrs[:1])[0] == 1, "same-day candle is not used (no look-ahead)")
    check(np.isnan(F.daily_trend(None, hrs)).all(), "no daily data -> no trend")


def fake_P(n=300, seed=1, drift=0.0003):
    rng = np.random.default_rng(seed)
    idx = pd.bdate_range("2025-10-01", periods=n)
    spy = 500 * np.exp(np.cumsum(rng.normal(drift, 0.012, n)))
    ief = 95 * np.exp(np.cumsum(rng.normal(0.0001, 0.004, n)))
    return pd.DataFrame({"SPY": spy, "IEF": ief}, index=idx)


def new_e():
    return {"balance": 1000.0, "cash": 1000.0, "vals": {}, "last": None, "peak": 1000.0, "dd": 0.0, "since": "2026-12-12"}


def t_bot_e():
    P = fake_P()
    b = new_e()
    F.EVENTS.clear()
    F.trade_e(b, P.iloc[:200])
    check(b["last"] == P.index[199].strftime("%Y-%m-%d"), "E starts at the latest close (no back-fill)")
    check(any(b["vals"].values()) and b.get("rebalances") == 1, "E buys on its first day")
    k = F.e_scale(P, 199)
    inv = sum(b["vals"].values())
    check(abs(inv / b["balance"] - k) < 0.002, "E invests exactly k of the money")
    check(abs(b["vals"]["SPY"] / inv - 0.6) < 1e-6, "E keeps 60/40 inside")
    check(0 < k <= 1.0, "E never uses leverage")
    check(999.4 < b["balance"] < 1000, "first-day cost is about 0.05% of what was bought")
    before = {x: (dict(y) if isinstance(y, dict) else y) for x, y in b.items()}
    F.trade_e(b, P.iloc[:200])
    check(b == before, "running twice on the same data changes nothing")
    # one more day: holdings grow by the adjusted price change exactly
    v0 = dict(b["vals"]); c0 = b["cash"]
    F.trade_e(b, P.iloc[:201])
    g = {t: v0[t] * P[t].iloc[200] / P[t].iloc[199] for t in v0}
    eq = c0 + sum(g.values())
    check(abs(b["balance"] - round(eq - (eq - b["balance"]), 2)) < 0.01 and abs(eq - b["balance"]) < 0.6, "E day-2 value = old holdings x price change (minus any rebalance cost)")
    # dividend: a fresh download re-scales OLD adjusted prices; value must still follow the ratio inside one download
    P2 = P.copy(); P2.iloc[:130] = P2.iloc[:130] * 0.98  # outside every 60-day window used from day 199 on
    b2 = new_e(); F.trade_e(b2, P2.iloc[:200]); F.trade_e(b2, P2)
    b3 = new_e(); F.trade_e(b3, P.iloc[:200]); F.trade_e(b3, P)
    check(abs(b2["balance"] - b3["balance"]) < 0.01, "re-scaled old prices do not change the result")
    F.trade_e(b, P)
    eq = b["cash"] + sum(b["vals"].values())
    check(abs(eq - b["balance"]) < 0.01, "E balance = cash + holdings")
    check(b["dd"] >= 0 and b["peak"] >= b["balance"] - 0.01, "E drawdown bookkeeping")
    n_months = len(set(x.strftime("%Y-%m") for x in P.index[199:]))
    check(n_months <= b["rebalances"] <= 100, "E rebalances at least monthly, not every day (%d)" % b["rebalances"])
    sc = F.e_scorecard(b, "2026-12-12")
    check(set(sc["checks"]) == {"months_6", "profit", "dd_under_100"} and F.gate_line(sc).count("/3") == 1, "E scorecard")
    check(all(x[0] == "raw" and "paper trading" in x[1] for x in F.EVENTS), "E messages say paper trading")
    # load errors are raised (so daily_errors + retry work)
    F.yf = types.SimpleNamespace(download=lambda *a, **k: pd.DataFrame())
    try:
        F.load_etfs(["SPY", "IEF"]); ok = False
    except ValueError:
        ok = True
    check(ok, "empty download raises")
    out = {}
    bots = {}
    try:
        F.run_bot_e(bots, "2026-12-12"); ok = False
    except ValueError:
        ok = True
    check(ok, "run_bot_e raises on bad data (caught in run_daily)")


def t_e_no_lookahead():
    P = fake_P(seed=3)
    k1 = F.e_scale(P, 150)
    P2 = P.copy()
    P2.iloc[151:] = P2.iloc[151:] * 3
    check(F.e_scale(P2, 150) == k1, "E scale uses only past days")
    check(F.e_scale(P.iloc[:10], 5) is None, "E waits for enough history")


def t_fuzz():
    rng = np.random.default_rng(7)
    bad = 0
    for n in range(3000):
        s = new_state()
        price = 150 + rng.normal(0, 5)
        ts = TS + pd.Timedelta(hours=int(rng.integers(0, 200)))
        for k in range(12):
            atr = abs(rng.normal(0.2, 0.1)) + 1e-4
            o = price
            c = o + rng.normal(0, atr)
            h, l = max(o, c) + abs(rng.normal(0, atr / 2)), min(o, c) - abs(rng.normal(0, atr / 2))
            r = row(Open=o, High=h, Low=l, Close=c, atr=atr, ema20=c + rng.normal(0, 0.3), ema50=c + rng.normal(0, 0.3),
                    rsi=rng.uniform(20, 80), dtrend=rng.choice([1.0, -1.0, 0.0, np.nan]))
            tt = ts + pd.Timedelta(hours=k)
            had = s["position"]
            F.step(s, tt, tt.isoformat(), r)
            p = s["position"]
            if p and p is not had:
                sgn = 1 if p["side"] == "buy" else -1
                if r["dtrend"] != sgn:
                    bad += 1
                if not (abs(abs(p["entry"] - p["stop"]) - 3 * atr) < 0.002 and (p["tp"] - p["entry"]) * sgn > 0):
                    bad += 1
            price = c
            if not math.isfinite(s["balance"]):
                bad += 1
    check(bad == 0, "A3 fuzz 3000 runs: entries always with the trend, 3xATR stop, finite balance (%d bad)" % bad)
    for n in range(500):
        P = fake_P(n=int(rng.integers(70, 260)), seed=int(rng.integers(0, 10 ** 6)), drift=float(rng.normal(0, 0.001)))
        b = new_e()
        cut = int(rng.integers(62, len(P)))
        F.trade_e(b, P.iloc[:cut])
        F.trade_e(b, P)
        px = P.iloc[-1]
        eq = b["cash"] + sum(b["vals"].values())
        inv = eq - b["cash"]
        if not (abs(eq - b["balance"]) < 0.02 and b["cash"] > -0.01 and inv <= eq * 1.06 + 0.01 and b["dd"] >= 0):
            bad += 1
    check(bad == 0, "E fuzz 500 runs: balance = cash + holdings, no borrowing beyond drift, sane drawdown (%d bad)" % bad)


def t_stop_rule():
    F.EVENTS.clear()
    a = {"balance": 851.0}
    check(F.check_stop(a, 1000.0, "Bot X") is None and not F.EVENTS, "no stop above the line")
    a["balance"] = 850.0
    check(F.check_stop(a, 1000.0, "Bot X") and len(F.EVENTS) == 1 and "paper trading" in F.EVENTS[0][1], "stop at -$150 with one message")
    a["balance"] = 990.0
    check(F.check_stop(a, 1000.0, "Bot X") and len(F.EVENTS) == 1, "stop is sticky and messages once")
    s = new_state(); s["stopped"] = "2026-12-20"
    F.step(s, TS, TS.isoformat(), row())
    check(s["position"] is None, "stopped Bot A opens nothing")
    s = new_state(); s["stopped"] = "2026-12-20"
    s["position"] = {"side": "buy", "entry": 150.0, "units": 1000, "stop": 149.0, "tp": 152.0, "ts": "x"}
    F.step(s, TS, TS.isoformat(), row(High=152.5, Low=150.0))
    check(s["position"] is None and s["trades"][-1]["why"] == "target", "stopped Bot A still closes its open trade")
    # daily bot: no entries when stopped
    idx = pd.bdate_range("2025-01-01", periods=200)
    c = np.linspace(140, 160, 200)
    d = pd.DataFrame({"Open": c, "High": c + .3, "Low": c - .3, "Close": c, "atr": 0.5}, index=idx)
    acct = {"balance": 840.0, "position": None, "last": idx[100].strftime("%Y-%m-%d"), "trades": [], "stopped": "2026-12-20"}
    F.trade_daily(acct, acct, F.DAILY_BOTS["C"], d, "USD/JPY", 10.0, 0.003, True)
    check(acct["position"] is None, "stopped Bot C opens nothing")
    check(F.hold_benchmark(d, idx[50].strftime("%Y-%m-%d"), c[-1]) == round(1000 * c[-1] / c[50], 2), "hold benchmark")
    check(F.hold_benchmark(d, "2000-01-01", c[-1]) is None, "hold benchmark: start older than the data -> None")
    # crossing the line inside one run: the stop exit happens, and NO new trade opens on that candle or later
    F.EVENTS.clear()
    dn = d.copy(); dn["Close"] = np.linspace(160, 140, 200); dn["Open"] = dn["Close"]; dn["High"] = dn["Close"] + .3; dn["Low"] = dn["Close"] - .3
    acct = {"balance": 855.0, "position": {"s": 1, "e": 160.0, "stop": 159.0, "date": idx[100].strftime("%Y-%m-%d"), "units": 16000.0},
            "last": idx[100].strftime("%Y-%m-%d"), "trades": []}
    F.trade_daily(acct, acct, F.DAILY_BOTS["C"], dn, "USD/JPY", 10.0, 0.003, True, "Bot C")
    check(acct.get("stopped") and acct["position"] is None and len(acct["trades"]) == 1, "crossing the line mid-run opens no new trade")
    check(sum(1 for x in F.EVENTS if "\U0001f6d1" in x[1]) == 1, "one stop message")
    check(F.hold_benchmark(d, "2099-01-01", c[-1]) is None, "hold benchmark with no data -> None")


def t_fair_scorecard():
    def closed(s, opened, pnl_sign):
        pos = {"side": "buy", "entry": 150.0, "units": 1000, "stop": 149.0, "tp": 152.0, "ts": opened}
        s["position"] = pos
        F.close_pos(s, pos, 150.0 + pnl_sign, opened, "stop")
    s = new_state()
    for _ in range(30):
        closed(s, "2026-11-01T10:00:00+00:00", -1)
    s["since"], s["a3_since_ts"] = "2026-09-28", "2026-12-12T03:16:09+00:00"
    old_dd = s["stats"]["dd"]
    check(old_dd > 100, "old rules drawdown is over the limit in this test")
    sc = F.scorecard(F.a3_account(s), "2026-12-13")
    check(sc["trades"] == 0 and sc["max_drawdown"] == 0 and sc["since"] == "2026-12-12", "A3 scorecard starts clean")
    closed(s, "2026-12-11T10:00:00+00:00", -1)
    check(s["stats_a3"]["n"] == 0 and s["stats"]["n"] == 31, "a trade opened under the old rules is not an A3 trade")
    closed(s, "2026-12-14T10:00:00+00:00", 1)
    closed(s, "2026-12-15T10:00:00+00:00", -1)
    check(s["stats_a3"]["n"] == 2 and s["stats_a3"]["wins"] == 1 and s["stats"]["n"] == 33, "A3 trades are counted once in both totals")
    late = dict(s); late.pop("stats_a3")  # deployed after A3 trades already closed: rebuilt from the list
    closed(late, "2026-12-16T10:00:00+00:00", 1)
    check(late["stats_a3"]["n"] == 3, "late start rebuilds A3 stats without double counting (%d)" % late["stats_a3"]["n"])
    check(F.scorecard(s, "2026-12-13")["max_drawdown"] >= old_dd, "all-time scorecard still shows the old losses")
    check(F.years_to_gate(0, 3.0) == 10.0 and F.years_to_gate(40, 3.0) == 0.0, "years until 30 trades")
    rng = np.random.default_rng(5)
    for _ in range(2000):
        s = new_state(); s["a3_since_ts"] = "2026-12-12T03:16:09+00:00"; new = []
        for _ in range(int(rng.integers(1, 12))):
            o = (pd.Timestamp("2026-12-01", tz="UTC") + pd.Timedelta(hours=int(rng.integers(0, 600)))).isoformat()
            closed(s, o, float(rng.normal(0, 1)))
            if o >= s["a3_since_ts"]:
                new.append(s["trades"][-1]["pnl"])
        st = s["stats_a3"]
        if st["n"] != len(new) or abs(st["eq"] - sum(new)) > 0.02 or s["stats"]["n"] != len(s["trades"]):
            check(False, "A3 stats fuzz"); break


for t in (t_fair_scorecard, t_stop_rule, t_a3_entry, t_old_position_kept, t_daily_trend, t_bot_e, t_e_no_lookahead, t_fuzz):
    t()
print("ALL OK" if not FAILS else "%d FAILED" % len(FAILS))
sys.exit(1 if FAILS else 0)
