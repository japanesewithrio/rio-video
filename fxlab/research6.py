"""Research 6 (paper only): many ways to run the same 14 markets, incl. mixes of 'hold' and 'trend'.
Same data, costs and checks as research5. All rules are textbook, not tuned. Long-only ones can be done with a
normal (cash) brokerage account; long/short ones need shorting. Pass rules (set before looking): Sharpe >= 0.5 in BOTH
halves, positive in >= 60% of years, max drawdown at 10% vol <= 25%, luck chance < 0.01/strategies,
and Sharpe at least 0.1 above the plain 'hold, risk-balanced' baseline (else just holding is better)."""
import json, datetime as dt, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import research5 as R5  # noqa: E402


def sig_sma200(P):
    return (P > P.rolling(200).mean()).astype(float).where(P.notna())


def sig_multi(P):  # average of 1, 3 and 12-month trend signs (smoother)
    return (np.sign(P / P.shift(21) - 1) + np.sign(P / P.shift(63) - 1) + np.sign(P / P.shift(252) - 1)) / 3


def dual_momentum(P, top=4):
    """every month-end: hold the 'top' markets with the best 12-month return, only if that return is positive"""
    m = P.resample("ME").last()
    mom = m / m.shift(12) - 1
    W = pd.DataFrame(0.0, index=m.index, columns=m.columns)
    for d, row in mom.iterrows():
        good = row[row > 0].sort_values(ascending=False).head(top)
        if len(good):
            W.loc[d, good.index] = 1.0
    W = W.reindex(P.index, method="ffill").fillna(0.0)
    return W


def run_weights_flat(P, W):
    """W = fraction of the money in each market (sums to <= 1), decided at month end, held from the next day"""
    R = P.pct_change(fill_method=None).fillna(0.0)
    w = W.div(W.sum(axis=1).clip(lower=1), axis=0).shift(1).fillna(0.0)
    cost = (w.diff().abs() * pd.Series(R5.COST)).sum(axis=1)
    r = (w * R).sum(axis=1) - cost
    return r[r.index >= "2007-06-01"]


def main():
    P = R5.load()
    hold, _ = R5.portfolio(P, R5.signals(P, "buy_and_hold"))
    eq1n = run_weights_flat(P, pd.DataFrame(1.0, index=P.index, columns=P.columns).where(P.notna()).fillna(0.0))
    ts, _ = R5.portfolio(P, R5.signals(P, "tsmom_12m"))
    ema, _ = R5.portfolio(P, R5.signals(P, "ema_50_200"))
    ts_long, _ = R5.portfolio(P, R5.signals(P, "tsmom_12m").clip(lower=0))
    sma, _ = R5.portfolio(P, sig_sma200(P))
    multi, _ = R5.portfolio(P, sig_multi(P))
    multi_long, _ = R5.portfolio(P, sig_multi(P).clip(lower=0))
    dm = run_weights_flat(P, dual_momentum(P))
    idx = hold.index
    al = lambda x: x.reindex(idx).fillna(0.0)
    S = {
        "0 hold, risk-balanced (baseline)": hold,
        "1 hold, equal money (1/14 each)": eq1n,
        "2 hold only above 200-day average (long-only)": sma,
        "3 12-month trend, long-only": ts_long,
        "4 1/3/12-month trend mix, long+short": multi,
        "5 1/3/12-month trend mix, long-only": multi_long,
        "6 dual momentum: best 4 markets, monthly (long-only)": dm,
        "7 mix 70% hold + 30% 12m trend": 0.7 * hold + 0.3 * al(ts),
        "8 mix 50% hold + 50% 12m trend": 0.5 * hold + 0.5 * al(ts),
        "9 mix 70% hold + 30% EMA trend": 0.7 * hold + 0.3 * al(ema),
        "10 mix 70% hold + 30% trend mix": 0.7 * hold + 0.3 * al(multi),
        "11 mix 50% hold + 50% long-only trend mix": 0.5 * hold + 0.5 * al(multi_long),
    }
    base = R5.stats(hold)["sharpe"]
    ntest = len(S) - 1
    out = {"note": __doc__, "made": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"), "end": str(P.index[-1])[:10],
           "markets": list(P.columns), "strategies": {}}
    for k, r in S.items():
        r = r.dropna()
        a, b = r[r.index < R5.SPLIT], r[r.index >= R5.SPLIT]
        res = {"all": R5.stats(r), "2007-2016": R5.stats(a), "2017-now": R5.stats(b)}
        if not k.startswith("0 "):
            res["luck_chance"] = R5.luck(r)
            sa, sb = res["2007-2016"]["sharpe"] or 0, res["2017-now"]["sharpe"] or 0
            yp = res["all"]["years_positive"].split("/")
            res["pass"] = bool(sa >= 0.5 and sb >= 0.5 and int(yp[0]) >= 0.6 * int(yp[1]) and res["all"]["max_dd_at_10%vol_%"] <= 25
                               and res["luck_chance"] < 0.01 / ntest and (res["all"]["sharpe"] or 0) >= base + 0.1)
        res["corr_with_hold"] = round(float(np.corrcoef(r.reindex(idx).fillna(0), hold)[0, 1]), 2)
        out["strategies"][k] = res
        s = res["all"]
        print(k, "| sharpe", s["sharpe"], res["2007-2016"]["sharpe"], res["2017-now"]["sharpe"], "| %/yr@10vol", s["return_at_10%vol_%/yr"],
              "| dd@10", s["max_dd_at_10%vol_%"], "| yrs+", s["years_positive"], "| luck", res.get("luck_chance"), "| pass", res.get("pass"))
    json.dump(out, open("fx/research6.json", "w"), indent=1, ensure_ascii=False, default=float)


if __name__ == "__main__":
    main()
