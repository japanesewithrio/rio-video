"""Research 7 (paper only): many classic methods side by side, plus robustness and a yen view.
Same 14 markets, costs and pass rules as research6 (Sharpe >= 0.5 in both halves, >= 60% positive years,
max drawdown at 10% vol <= 25%, luck < 0.01/strategies, Sharpe >= baseline + 0.1).
Also: (a) the 200-day rule with other lengths (does it only work at 200?), (b) every strategy as a JAPAN investor
sees it, in yen (USD assets converted at USD/JPY, like unhedged index funds bought in Japan)."""
import json, datetime as dt, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import research5 as R5  # noqa: E402
import research6 as R6  # noqa: E402

ASSETS = [c for c in R5.MARKETS if not c.endswith("=X")]


def flat(P, W):
    return R6.run_weights_flat(P, W.reindex(P.index).ffill().fillna(0.0))


def month_end_mask(idx):
    s = pd.Series(idx, index=idx)
    return s.groupby([idx.year, idx.month]).transform("max") == s


def sma_monthly(P, n=200, cols=None):
    cols = cols or list(P.columns)
    Q = P[cols]
    ok = (Q > Q.rolling(n).mean()).astype(float)
    me = month_end_mask(P.index)
    W = ok.where(pd.Series(me.values, index=P.index), np.nan).ffill().fillna(0.0)
    return W


def fixed(P, mix):
    W = pd.DataFrame(0.0, index=P.index, columns=P.columns)
    for k, v in mix.items():
        if k in W:
            W[k] = v
    # rebalance monthly: weights constant (rebalance cost counted only via diff which is 0) -> add small monthly cost
    return W


def risk_parity_monthly(P, cols):
    R = P[cols].pct_change(fill_method=None)
    iv = 1 / (R.rolling(60).std())
    W = iv.div(iv.sum(axis=1), axis=0)
    me = pd.Series(month_end_mask(P.index).values, index=P.index)
    return W.where(me, np.nan).ffill().fillna(0.0).reindex(columns=P.columns, fill_value=0.0)


def vol_target(r, target=0.10, cap=1.0):
    k = (target / (r.rolling(60).std() * np.sqrt(252))).clip(upper=cap).shift(1).fillna(0)
    return r * k


def rsi2_spy(P):
    c = P["SPY"]
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1 / 2, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / 2, adjust=False).mean()
    rsi = 100 - 100 / (1 + up / dn.replace(0, np.nan))
    pos = pd.Series(0.0, index=P.index)
    s = 0.0
    sma = c.rolling(200).mean()
    for i in range(len(c)):
        if s == 0 and rsi.iloc[i] < 10 and c.iloc[i] > sma.iloc[i]:
            s = 1.0
        elif s == 1 and rsi.iloc[i] > 70:
            s = 0.0
        pos.iloc[i] = s
    W = pd.DataFrame(0.0, index=P.index, columns=P.columns)
    W["SPY"] = pos
    return W


def turn_of_month_spy(P):
    idx = P.index
    W = pd.DataFrame(0.0, index=idx, columns=P.columns)
    s = pd.Series(range(len(idx)), index=idx)
    grp = s.groupby([idx.year, idx.month])
    first = grp.transform("min")
    last = grp.transform("max")
    hold = ((s - first) < 3) | ((last - s) < 1)  # last day + first 3 days of the month
    W["SPY"] = hold.astype(float).values
    return W


def to_yen(P):
    """USD-priced assets converted to yen (what an unhedged Japan investor gets); FX columns dropped"""
    fx = P["USDJPY=X"]
    Y = P[ASSETS].mul(fx, axis=0)
    return Y


def evaluate(r, base, ntest):
    r = r.dropna()
    a, b = r[r.index < R5.SPLIT], r[r.index >= R5.SPLIT]
    res = {"all": R5.stats(r), "2007-2016": R5.stats(a), "2017-now": R5.stats(b)}
    res["luck_chance"] = R5.luck(r, n=1500)
    sa, sb = res["2007-2016"]["sharpe"] or 0, res["2017-now"]["sharpe"] or 0
    yp = res["all"]["years_positive"].split("/")
    res["pass"] = bool(sa >= 0.5 and sb >= 0.5 and int(yp[0]) >= 0.6 * int(yp[1]) and res["all"]["max_dd_at_10%vol_%"] <= 25
                       and res["luck_chance"] < 0.01 / ntest and (res["all"]["sharpe"] or 0) >= base + 0.1)
    return res


def strategies(P, yen=False):
    cols = list(P.columns)
    S = {}
    hold, _ = R5.portfolio(P, R5.signals(P, "buy_and_hold"))
    S["0 hold, risk-balanced (baseline)"] = hold
    sma, _ = R5.portfolio(P, R6.sig_sma200(P))
    S["A hold above 200-day avg (daily check)"] = sma
    S["B hold above 200-day avg (month-end check)"] = flat(P, sma_monthly(P, 200))
    S["C Faber 5 (stocks US/intl, bonds, commodities, real estate) 10-month rule"] = flat(P, sma_monthly(P, 210, [c for c in ["SPY", "EFA", "IEF", "DBC", "VNQ"] if c in cols]))
    S["D risk parity, monthly (no trend)"] = flat(P, risk_parity_monthly(P, [c for c in cols]))
    S["E risk parity + 200-day rule, monthly"] = flat(P, risk_parity_monthly(P, cols) * sma_monthly(P, 200).reindex(columns=P.columns, fill_value=0))
    if not yen:
        S["F 60/40 US stocks/bonds"] = flat(P, fixed(P, {"SPY": 0.6, "IEF": 0.4}))
        S["G permanent portfolio (25% stocks/long bonds/gold/cash)"] = flat(P, fixed(P, {"SPY": 0.25, "TLT": 0.25, "GLD": 0.25}))
        S["H 60/40 + 10% vol target"] = vol_target(S["F 60/40 US stocks/bonds"])
        S["I RSI-2 dip buying on US stocks"] = flat(P, rsi2_spy(P))
        S["J turn-of-month on US stocks"] = flat(P, turn_of_month_spy(P))
        S["K dual momentum top 3"] = flat(P, R6.dual_momentum(P, 3))
        S["L dual momentum top 6"] = flat(P, R6.dual_momentum(P, 6))
    S["M hold + 200-day rule, whole portfolio at 10% vol"] = vol_target(sma)
    return S


def main():
    P = R5.load()
    out = {"note": __doc__, "made": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"), "end": str(P.index[-1])[:10]}
    for view, PP in (("usd", P), ("yen", to_yen(P))):
        R5.COST.update({c: 0.0005 for c in PP.columns if c not in R5.COST})
        S = strategies(PP, yen=(view == "yen"))
        base = R5.stats(S["0 hold, risk-balanced (baseline)"])["sharpe"]
        n = len(S) - 1
        res = {}
        for k, r in S.items():
            res[k] = evaluate(r, base, n) if not k.startswith("0 ") else {"all": R5.stats(r), "2007-2016": R5.stats(r[r.index < R5.SPLIT]), "2017-now": R5.stats(r[r.index >= R5.SPLIT])}
            s = res[k]["all"]
            print(view, "|", k, "| sharpe", s["sharpe"], res[k]["2007-2016"]["sharpe"], res[k]["2017-now"]["sharpe"], "| ret", s["return_%/yr"],
                  "| vol", s["vol_%"], "| dd", s["max_dd_%"], "| dd@10", s["max_dd_at_10%vol_%"], "| yrs+", s["years_positive"],
                  "| luck", res[k].get("luck_chance"), "| pass", res[k].get("pass"))
        out[view] = res
    rob = {}
    for n in (100, 150, 200, 250, 300):
        r, _ = R5.portfolio(P, (P > P.rolling(n).mean()).astype(float).where(P.notna()))
        s = R5.stats(r)
        rob[str(n)] = {"sharpe": s["sharpe"], "max_dd_at_10%vol_%": s["max_dd_at_10%vol_%"], "years_positive": s["years_positive"]}
        print("robust SMA", n, rob[str(n)])
    out["robustness_sma_length"] = rob
    json.dump(out, open("fx/research7.json", "w"), indent=1, ensure_ascii=False, default=float)


if __name__ == "__main__":
    main()
