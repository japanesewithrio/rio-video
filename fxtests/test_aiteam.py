"""Offline tests for Bot D (aiteam.py) + its hook in fx.py. No network: Gemini, Telegram and Yahoo are faked.
Run: python fxtests/test_aiteam.py   (exit code 1 on any failure)"""
import copy, datetime as dt, gzip, json, math, os, random, sys, types

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
if "yfinance" not in sys.modules:  # fx.py imports it at the top; tests never download
    sys.modules["yfinance"] = types.SimpleNamespace(download=None, Ticker=None)
import aiteam as A  # noqa: E402
A.AUTO_MODE = False  # most tests check the button flow; t_auto_mode turns it on

JST = A.JST
FAILS = []


def check(cond, name):
    if not cond:
        FAILS.append(name)
        print("FAIL", name)


# ------------------------------------------------------------- fakes
class Fake:
    def __init__(self):
        self.replies = {}        # role -> dict or text
        self.sent = []           # (method, params)
        self.updates = []
        self.webhook = ""
        self.conflict = False
        self.next_mid = 100
        self.prompts = []

    def gemini(self, prompt, search=False, as_json=True):
        self.prompts.append(prompt)
        for role, key in (("You are the COACH", "COACH"), ("You are the SKEPTIC", "SKEPTIC")):
            if role in prompt:
                r = self.replies.get(key)
                return (None if r is None else (r if isinstance(r, str) else json.dumps(r, ensure_ascii=False))), False
        for role in ("NEWS", "CHART", "RISK", "RIO"):
            if "ROLE: " + role in prompt:
                r = self.replies.get(role)
                if r is None:
                    return None, False
                return (r if isinstance(r, str) else json.dumps(r, ensure_ascii=False)), search
        return None, False

    def tg(self, method, params):
        self.sent.append((method, params))
        if method == "getUpdates":
            if self.conflict:
                return {"ok": False, "error_code": 409, "description": "Conflict: can't use getUpdates method while webhook is active"}
            off = params.get("offset") or 0
            res = [u for u in self.updates if u["update_id"] >= off]
            return {"ok": True, "result": res}
        if method == "getWebhookInfo":
            return {"ok": True, "result": {"url": self.webhook}}
        if method == "sendMessage":
            self.next_mid += 1
            return {"ok": True, "result": {"message_id": self.next_mid}}
        return {"ok": True, "result": True}

    def texts(self):
        return [p["text"] for m, p in self.sent if m == "sendMessage"]

    def buttons(self):
        return [p for m, p in self.sent if m == "sendMessage" and "reply_markup" in p]


F = Fake()
A.gemini = F.gemini
A.tg = F.tg
A.yahoo_headlines = lambda: ["Yen weakens"]
A.rss_headlines = lambda: ["12/05 01:00 Yen weakens"]
A.log = lambda *a: A.LOGS.append(" ".join(map(str, a)))  # quiet
NOW = [dt.datetime(2026, 12, 7, 7, 10, tzinfo=JST)]  # Monday
A.now_jst = lambda: NOW[0]
os.environ.update({"TG_TOKEN": "t", "TG_CHAT": "555", "GEMINI_API_KEY": "k"})
os.environ.pop("TG_OWNER", None)


def stats_add(a, pnl):
    st = a.setdefault("stats", {"n": 0, "wins": 0, "win_sum": 0.0, "loss_sum": 0.0, "eq": 0.0, "peak": 0.0, "dd": 0.0})
    st["n"] += 1
    if pnl > 0:
        st["wins"] += 1
        st["win_sum"] += pnl
    else:
        st["loss_sum"] -= pnl
    st["eq"] += pnl
    st["peak"] = max(st["peak"], st["eq"])
    st["dd"] = max(st["dd"], st["peak"] - st["eq"])


def scorecard(a, today):
    return {"trades": (a.get("stats") or {}).get("n", 0)}


def daily(n=150, start=150.0, step=0.05):
    out, p = [], start
    for i in range(n):
        o = p
        p = p + step
        out.append({"o": o, "h": max(o, p) + 0.4, "l": min(o, p) - 0.4, "c": p})
    return out


DAILY = daily()


def bar(t, o, h, l, c):
    return (t.astimezone(dt.timezone.utc).isoformat(), o, h, l, c)


def hours(start, n, price=160.0, drift=0.0, rng=0.05):
    out, p = [], price
    for i in range(n):
        t = start + dt.timedelta(hours=i)
        o = p
        p = p + drift
        out.append(bar(t, o, max(o, p) + rng, min(o, p) - rng, p))
    return out


def team(news="buy", chart="buy", size=1, judge="buy", conf=4, veto=False):
    F.replies = {"NEWS": {"view": news, "confidence": 4, "events": ["12/10 FOMC"], "reason_my": "သတင်းကောင်းတယ်"},
                 "CHART": {"view": chart, "confidence": 4, "reason_my": "trend တက်နေတယ်"},
                 "RISK": {"view": "flat", "confidence": 3, "size": size, "veto": veto, "reason_my": "ပုံမှန်ပဲ"},
                 "RIO": {"action": judge, "confidence": conf, "reason_my": "နှစ်ယောက်လုံး တက်မယ်ထင်လို့"}}


def press(did, yn, uid=555, chat=555, upd=1):
    F.updates.append({"update_id": upd, "callback_query": {"id": "cq%d" % upd, "data": f"ai:{did}:{yn}",
                                                            "from": {"id": uid},
                                                            "message": {"message_id": 101, "chat": {"id": chat}}}})


def run(s, bars, **kw):
    return A.run(s, bars, {"price": bars[-1][4] if bars else 160.0, "bots": {}, "hourly": {}}, stats_add, scorecard,
                 daily=kw.pop("daily", DAILY), **kw)


def reset():
    F.__init__()
    NOW[0] = dt.datetime(2026, 12, 7, 7, 10, tzinfo=JST)


# ------------------------------------------------------------- unit tests
def t_parse():
    check(A.parse_json('```json\n{"view":"buy"}\n```') == {"view": "buy"}, "parse fenced")
    check(A.parse_json('Sure! {"a": "x}y", "b": {"c": 1}} thanks') == {"a": "x}y", "b": {"c": 1}}, "parse embedded")
    check(A.parse_json("no json") is None, "parse none")
    check(A.parse_json('[1,2]') is None, "parse list")
    check(A.parse_json('{bad} {"ok": 1}') == {"ok": 1}, "parse second object")
    check(A.parse_json(None) is None, "parse None")


def t_meeting_rules():
    ctx = {"now": "x", "price": 160.0, "chart": {}, "bots": {}, "risk": {"bot_d_open_position": None}}
    team()
    check(A.meeting(ctx)["action"] == "buy", "buy when all agree")
    team(conf=2)
    check(A.meeting(ctx)["action"] == "hold", "low confidence -> hold")
    team(size=0)
    check(A.meeting(ctx)["action"] == "hold", "size 0 -> hold")
    team(veto=True)
    r = A.meeting(ctx)
    check(r["action"] == "hold" and r["size"] == 0, "veto -> hold")
    team(judge="close")
    check(A.meeting(ctx)["action"] == "hold", "close without position -> hold")
    team(judge="maybe")
    check(A.meeting(ctx)["action"] == "hold", "bad action -> hold")
    F.replies = {}
    r = A.meeting(ctx)
    check(r["action"] == "hold" and "AI" in r["reason_my"], "AI down -> hold")
    ctx2 = dict(ctx, risk={"bot_d_open_position": {"side": "sell", "entry": 161, "stop": 162, "tp": 159, "ts": "x"}})
    team(size=0, judge="buy")
    check(A.meeting(ctx2)["action"] == "close", "size 0 + opposite position -> close")
    team(judge="sell")
    check(A.meeting(ctx2)["action"] == "hold", "same side as position -> hold")
    team(size="0.7")
    check(A.meeting(ctx)["size"] == 0.5, "size string rounded to 0.5")
    team(size=None)
    check(A.meeting(ctx)["size"] == 0.5, "missing size -> 0.5")
    F.replies["NEWS"] = {"view": "UP!!", "confidence": "high"}
    r = A.meeting(ctx)
    check(r["news"]["view"] == "flat" and r["news"]["confidence"] == 1, "garbage agent answer -> flat/1")


def t_flow_approve():
    reset()
    team()
    s = {}
    b = hours(NOW[0] - dt.timedelta(hours=30), 30)
    out = run(s, b)
    a = s["ai"]
    check(a["pending"] and a["pending"]["action"] == "buy", "pending created")
    check(len(F.buttons()) == 1, "one message with buttons")
    check(a["pending"]["msg_id"] == 101, "msg id stored")
    check(out["pending_decision"]["id"] == a["pending"]["id"], "summary shows pending")
    did = a["pending"]["id"]
    # same day, next hour: no second meeting, no approval yet
    NOW[0] += dt.timedelta(hours=1)
    b2 = b + hours(NOW[0] - dt.timedelta(hours=1), 1, price=b[-1][4])
    F.sent.clear()
    run(s, b2)
    check(not F.texts(), "no message while waiting")
    # stranger press is ignored
    press(did, "y", uid=999, upd=5)
    NOW[0] += dt.timedelta(hours=1)
    b3 = b2 + hours(NOW[0] - dt.timedelta(hours=1), 1, price=b2[-1][4])
    run(s, b3)
    check(a["position"] is None and a["pending"], "stranger press ignored")
    # owner press -> trade at latest close
    press(did, "y", upd=6)
    NOW[0] += dt.timedelta(hours=1)
    b4 = b3 + hours(NOW[0] - dt.timedelta(hours=1), 1, price=b3[-1][4])
    run(s, b4)
    p = a["position"]
    check(p and p["side"] == "buy" and abs(p["entry"] - (b4[-1][4] + A.SPREAD / 2)) < 0.0011, "approved -> bought at last close")
    check(a["pending"] is None and a["log"][-1]["answer"] == "y", "pending cleared, answer logged")
    atr = A.daily_facts(DAILY)["atr_daily"]
    check(abs((p["entry"] - p["stop"]) - A.STOP_ATR * atr) < 0.002, "stop distance 1.5 ATR")
    check(abs(p["units"] - 10 * p["entry"] / (A.STOP_ATR * atr)) <= 1, "units sized for $10 risk")
    check(a["tg_offset"] == 6, "offset advanced")
    # a stop hit loses about $10 (+ spread)
    NOW[0] += dt.timedelta(hours=1)
    crash = bar(NOW[0] - dt.timedelta(hours=1), p["entry"], p["entry"], p["stop"] - 0.5, p["stop"] - 0.4)
    run(s, b4 + [crash])
    t = a["trades"][-1]
    check(t["why"] == "stop" and -10.2 < t["pnl"] < -9.9, f"stop loss ~ -$10 ({t['pnl']})")
    check(a["position"] is None, "flat after stop")


def t_flow_reject_expire_auto():
    reset()
    team(judge="sell", news="sell", chart="sell")
    s = {}
    b = hours(NOW[0] - dt.timedelta(hours=30), 30)
    run(s, b)
    did = s["ai"]["pending"]["id"]
    press(did, "n", upd=3)
    NOW[0] += dt.timedelta(hours=1)
    run(s, b)
    check(s["ai"]["position"] is None and s["ai"]["pending"] is None and s["ai"]["log"][-1]["answer"] == "n", "reject")
    # expiry
    reset()
    team()
    s = {}
    run(s, b)
    NOW[0] += dt.timedelta(hours=A.APPROVE_HOURS + 1)
    run(s, b)
    check(s["ai"]["pending"] is None and s["ai"]["log"][-1]["answer"] == "expired", "expire")
    check(any("⏰" in x for x in F.texts()), "expire message")
    check(any(m == "editMessageReplyMarkup" for m, _ in F.sent), "buttons removed on expiry")
    # late press after expiry does nothing
    press(s["ai"]["log"][-1]["id"], "y", upd=9)
    NOW[0] += dt.timedelta(hours=1)
    run(s, b)
    check(s["ai"]["position"] is None, "late press ignored")
    # webhook 409 -> auto mode trades without asking
    reset()
    F.conflict = True
    team()
    s = {}
    run(s, b)
    check(s["ai"]["position"] and s["ai"]["log"][-1]["answer"] == "auto", "409 -> auto trade")
    check(not F.buttons() and any("Auto mode" in x for x in F.texts()), "auto message, no buttons")
    # channel chat id without TG_OWNER -> auto
    reset()
    os.environ["TG_CHAT"] = "-100123"
    team()
    s = {}
    run(s, b)
    check(s["ai"]["position"] is not None and not F.buttons(), "channel -> auto")
    os.environ["TG_OWNER"] = "777"
    reset()
    team()
    s = {}
    run(s, b)
    check(s["ai"]["pending"] and F.buttons(), "channel + TG_OWNER -> buttons")
    press(s["ai"]["pending"]["id"], "y", uid=777, chat=-100123, upd=2)
    NOW[0] += dt.timedelta(hours=1)
    run(s, b)
    check(s["ai"]["position"] is not None, "owner approves in channel")
    os.environ["TG_CHAT"] = "555"
    os.environ.pop("TG_OWNER")


def t_schedule_and_hold():
    reset()
    team(judge="hold")
    s = {}
    b = hours(NOW[0] - dt.timedelta(hours=30), 30)
    run(s, b)
    check(s["ai"]["pending"] is None and len(F.texts()) == 1 and not F.buttons(), "hold -> info message only")
    F.sent.clear()
    NOW[0] += dt.timedelta(hours=3)
    run(s, b)
    check(not F.texts(), "only one meeting per day")
    NOW[0] = dt.datetime(2026, 12, 12, 9, 0, tzinfo=JST)  # Saturday
    run(s, b)
    check(not any("Rio:" in x for x in F.texts()), "no meeting on Saturday")
    F.sent.clear()
    NOW[0] = dt.datetime(2026, 12, 14, 6, 50, tzinfo=JST)  # Monday before 7
    run(s, b)
    check(not F.texts(), "no meeting before 07:00")
    NOW[0] = dt.datetime(2026, 12, 14, 7, 5, tzinfo=JST)
    run(s, b)
    check(len(F.texts()) == 1, "Monday 07:05 meeting")
    # missing daily data -> no crash, no message, retried next hour
    reset()
    team()
    s = {}
    run(s, b, daily=[])
    check(s["ai"]["meeting_day"] is None and not F.texts(), "no daily data -> no meeting, retry later")


def t_test_mode():
    reset()
    team()
    s = {}
    b = hours(NOW[0] - dt.timedelta(hours=30), 30)
    run(s, b)
    before = copy.deepcopy(s)
    NOW[0] = dt.datetime(2026, 12, 12, 2, 0, tzinfo=JST)  # Saturday night
    F.sent.clear()
    run(s, b, force_meeting=True)
    check(s == before, "test mode leaves state untouched")
    tx = F.texts()
    check(len(tx) == 2 and all(x.startswith("\U0001f9ea TEST") for x in tx) and not F.buttons(), "test messages, no buttons")
    check(not any(m == "getUpdates" for m, _ in F.sent), "test mode never reads button presses")
    check("button mode OK" in tx[0], "webhook empty -> button mode OK")


def t_exits():
    a = A.fresh_state("2026-12-07")
    t0 = dt.datetime(2026, 12, 7, 0, 0, tzinfo=dt.timezone.utc)
    a["last_ts"] = t0.isoformat()
    A.OUT.clear()
    A.open_trade(a, "sell", 160.0, t0.isoformat(), 1.0, 1.0, "x")
    p = a["position"]
    check(p["stop"] > p["entry"] > p["tp"], "sell stop above, target below")
    # gap through the target: filled at the (better) open
    A.manage(a, [((t0 + dt.timedelta(hours=1)).isoformat(), 156.0, 156.2, 155.8, 156.1)], stats_add)
    t = a["trades"][-1]
    check(t["why"] == "target" and t["pnl"] > 20, f"gap target filled at open ({t['pnl']})")
    A.open_trade(a, "buy", 160.0, (t0 + dt.timedelta(hours=1)).isoformat(), 1.0, 0.5, "y")
    bars = [((t0 + dt.timedelta(hours=h)).isoformat(), 160.0, 160.1, 159.9, 160.0) for h in range(2, 24 * 8)]
    bal0 = a["balance"]
    A.manage(a, bars, stats_add)
    t = a["trades"][-1]
    check(t["why"] == "time", "7-day time exit")
    check(a["balance"] > bal0 + t["pnl"], "long USD earns swap")
    # same bar touches stop and target -> stop (conservative)
    A.open_trade(a, "buy", 160.0, bars[-1][0], 1.0, 1.0, "z")
    tt = (dt.datetime.fromisoformat(bars[-1][0]) + dt.timedelta(hours=1)).isoformat()
    A.manage(a, [(tt, 160.0, 175.0, 150.0, 160.0)], stats_add)
    check(a["trades"][-1]["why"] == "stop", "stop wins on a wild bar")
    check(A.open_trade(a, "buy", 160.0, tt, 0, 1, "q") is None and A.open_trade(a, "buy", 160.0, tt, 1, 0, "q") is None,
          "no trade with zero ATR / size")


def t_reverse_and_close():
    a = A.fresh_state("2026-12-07")
    A.OUT.clear()
    A.open_trade(a, "buy", 160.0, "2026-12-07T00:00:00+00:00", 1.0, 1.0, "a")
    A.execute(a, {"action": "sell", "atr_d": 1.0, "size": 1.0, "id": "b"}, 161.0, "2026-12-08T00:00:00+00:00", stats_add)
    check(a["trades"][-1]["why"] == "team" and a["position"]["side"] == "sell", "reverse = close + open")
    A.execute(a, {"action": "close", "atr_d": 1.0, "size": 1.0, "id": "c"}, 160.5, "2026-12-08T01:00:00+00:00", stats_add)
    check(a["position"] is None, "close")
    A.execute(a, {"action": "close", "atr_d": 1.0, "size": 1.0, "id": "d"}, 160.5, "2026-12-08T02:00:00+00:00", stats_add)
    check(len(a["trades"]) == 2, "close when flat does nothing")


def t_scoreboard():
    a = A.fresh_state("2026-12-01")
    a["log"] = [{"id": "1", "day": "2026-12-01", "p0": 150.0, "views": {"news": "buy", "chart": "sell", "judge": "flat"}},
                {"id": "2", "day": "2026-12-02", "p0": 151.0, "views": {"news": "sell", "chart": "sell", "judge": "sell"}}]
    A.score_log(a, 151.0, "2026-12-02")
    A.score_log(a, 152.0, "2026-12-09")
    sb = A.scoreboard(a)
    check(a["log"][0]["p1"] == 151.0 and a["log"][0]["p7"] == 152.0, "outcome prices filled")
    check(sb["news"]["next_day"] == {"calls": 2, "right": 1, "pct": 50}, f"news score {sb['news']}")
    check(sb["chart"]["next_day"]["right"] == 0 and sb["judge"]["week"]["calls"] == 1, "chart/judge score")


def t_text():
    team()
    dec = {"day": "2026-12-07", "price": 160.0, "atr_d": 1.0, "action": "buy", "size": 0.5, "confidence": 4,
           "reason_my": "x", "team": {"news": {"view": "buy", "confidence": 4, "reason_my": "a", "events": ["12/10 FOMC", 5]},
                                      "chart": {"view": "flat", "confidence": 2, "reason_my": "b"},
                                      "risk": {"view": "flat", "confidence": 3, "size": 0.5, "veto": False, "reason_my": "c"}}}
    t = A.decision_text(dec, False)
    check("-$5" in t and "+$10" in t and "FOMC" in t and t.endswith("paper trading ပါ"), "decision text")
    check(len(A.decision_text(dict(dec, reason_my="x" * 5000), True)) < 6000, "long text ok")


def t_fx_hook():
    """fx.py: run_ai_team wiring with a synthetic hourly frame; Bot D errors never escape"""
    import numpy as np, pandas as pd
    src = gzip.open(os.path.join(ROOT, "fx.py.gz"), "rt", encoding="utf-8").read()
    fx = types.ModuleType("fx_under_test")
    exec(compile(src, "fx.py", "exec"), fx.__dict__)
    idx = pd.date_range("2026-11-07", periods=24 * 30, freq="h", tz="UTC")
    c = 155 + np.cumsum(np.random.default_rng(1).normal(0, 0.05, len(idx)))
    df = pd.DataFrame({"Open": c, "High": c + 0.05, "Low": c - 0.05, "Close": c}, index=idx)
    df = fx.indicators(df)
    done = df.iloc[:-1]
    reset()
    team()
    s = {"position": None}
    rep = {"change_24h": 0.1, "high_24h": 1, "low_24h": 0}
    fx.load_daily = lambda t, m=0: pd.DataFrame({"Open": [150.0] * 120, "High": [150.5] * 120, "Low": [149.5] * 120,
                                                  "Close": [150.0] * 120, "atr": [1.0] * 120},
                                                 index=pd.date_range("2026-06-01", periods=120, freq="D"))
    ev = os.environ.pop("GITHUB_EVENT_NAME", None)  # CI pushes with AITEST must not turn this into a test run
    out = fx.run_ai_team(s, df, done, {"B": {"open_position": None}}, rep)
    check(out and out["pending_decision"] and s["ai_out"] is out, "fx hook runs meeting")
    msg = [p for m, p in F.sent if m == "sendMessage"]
    check(msg and "Rio:" in msg[0]["text"], "fx hook sends decision")
    # a broken aiteam must not raise
    saved = A.run
    A.run = lambda *a, **k: 1 / 0
    try:
        out2 = fx.run_ai_team(s, df, done, None, rep)
        check(out2 is s["ai_out"], "error -> last summary, no exception")
    except Exception:
        check(False, "fx hook raised")
    A.run = saved
    if ev:
        os.environ["GITHUB_EVENT_NAME"] = ev
    # fallback report includes Bot D
    r = {"time_jst": "x", "price": 1, "change_24h": 0, "high_24h": 1, "low_24h": 1, "trend": "up", "rsi": 50,
         "paper": {"balance": 1000, "open_position": None, "scorecard": None}, "daily_bots": {},
         "ai_team": {"balance": 990.5, "open_position": {"side": "buy", "entry": 160}, "scorecard": None}}
    check("Bot D: $990.50" in fx.fallback_report(r), "fallback report has Bot D")


def t_regressions():
    """bugs found by the 2026-12-05 review"""
    b = hours(dt.datetime(2026, 12, 7, 7, 10, tzinfo=JST) - dt.timedelta(hours=30), 30)
    # 1) a 409 on Monday must not mean "auto" on Tuesday when getUpdates only fails once (502)
    reset()
    F.conflict = True
    team(judge="hold")
    s = {}
    run(s, b)
    F.conflict = False
    orig = F.tg
    def flaky(method, params):
        if method == "getUpdates":
            return {"ok": False, "error_code": 502}
        return orig(method, params)
    A.tg = flaky
    team()
    NOW[0] = dt.datetime(2026, 12, 8, 7, 10, tzinfo=JST)
    run(s, b)
    A.tg = orig
    check(s["ai"]["position"] is None and s["ai"]["pending"], "502 after old 409 -> still asks, no auto trade")
    # 2) a tap made in the window but read by a late run is still accepted (grace), later taps are not
    reset()
    team()
    s = {}
    run(s, b)
    press(s["ai"]["pending"]["id"], "y", upd=4)
    NOW[0] += dt.timedelta(hours=A.APPROVE_HOURS, minutes=70)
    run(s, b)
    check(s["ai"]["position"] is not None, "tap read 70 min after the window -> accepted")
    reset()
    team()
    s = {}
    run(s, b)
    press(s["ai"]["pending"]["id"], "y", upd=4)
    NOW[0] += dt.timedelta(hours=A.APPROVE_HOURS + A.GRACE_HOURS + 1)
    run(s, b)
    check(s["ai"]["position"] is None and s["ai"]["log"][-1]["answer"] == "expired", "very late tap -> expired")
    # last tap wins
    reset()
    team()
    s = {}
    run(s, b)
    press(s["ai"]["pending"]["id"], "n", upd=4)
    press(s["ai"]["pending"]["id"], "y", upd=5)
    NOW[0] += dt.timedelta(hours=1)
    run(s, b)
    check(s["ai"]["position"] is not None, "last tap wins")
    # risk agent down -> no new trade
    reset()
    team()
    F.replies.pop("RISK")
    s = {}
    run(s, b)
    check(s["ai"]["pending"] is None and s["ai"]["position"] is None, "no risk check -> hold")
    # approved close when the position is already gone -> a message, no crash
    a = A.fresh_state("2026-12-07")
    A.OUT.clear()
    A.execute(a, {"action": "close", "atr_d": 1.0, "size": 1.0, "id": "x"}, 160.0, "2026-12-07T00:00:00+00:00", stats_add)
    check(len(A.OUT) == 1 and "Bot D" in A.OUT[0]["text"], "nothing-to-do message")
    A.OUT.clear()
    # @channel TG_CHAT + TG_OWNER: owner taps still count
    reset()
    os.environ.update({"TG_CHAT": "@japanesewithrio", "TG_OWNER": "777"})
    team()
    s = {}
    run(s, b)
    press(s["ai"]["pending"]["id"], "y", uid=777, chat=-100999, upd=3)
    NOW[0] += dt.timedelta(hours=1)
    run(s, b)
    check(s["ai"]["position"] is not None, "@channel + owner tap")
    os.environ["TG_CHAT"] = "555"
    os.environ.pop("TG_OWNER")


def t_weekly_review():
    saved_min = A.REVIEW_MIN
    A.REVIEW_MIN = 3  # small log in this test
    b = hours(dt.datetime(2026, 12, 7, 7, 10, tzinfo=JST) - dt.timedelta(hours=30), 30)
    sat = dt.datetime(2026, 12, 12, 9, 7, tzinfo=JST)
    # not enough data -> short note, once per week, no Gemini call
    reset()
    s = {}
    NOW[0] = sat
    run(s, b)
    tx = F.texts()
    check(len(tx) == 1 and "0" in tx[0] and not F.buttons() and not F.prompts, "review: not enough data")
    F.sent.clear()
    NOW[0] = sat + dt.timedelta(hours=2)
    run(s, b)
    check(not F.texts(), "review only once per week")
    # build a week of meetings with outcomes
    reset()
    s = {}
    for d in range(7, 12):
        NOW[0] = dt.datetime(2026, 12, d, 7, 10, tzinfo=JST)
        team(judge="hold")
        run(s, hours(NOW[0] - dt.timedelta(hours=30), 30, price=150 + d))
    check(len([e for e in s["ai"]["log"] if e.get("p1")]) == 4, "4 scored meetings")
    check(s["ai"]["log"][-1]["why"]["rio"], "reasons logged")
    F.replies["COACH"] = {"proposals": [
        {"op": "add", "lesson": "Before FOMC, prefer size 0.5", "lesson_my": "FOMC မတိုင်ခင် size ထက်ဝက်", "evidence": "3 of 4"},
        {"op": "add", "lesson": "Always buy", "lesson_my": "အမြဲဝယ်", "evidence": "1 trade"},
        {"op": "remove", "lesson_id": 99, "evidence": "x"}, "junk"],
        "ideas_my": ["stop ကို 2 ATR စမ်းကြည့်"], "summary_my": "ဒီအပတ် ဈေးတက်တယ်"}
    F.replies["SKEPTIC"] = {"keep": [0, 7, "x"], "why_my": "အမြဲဝယ် ဆိုတာ ကံပဲ"}
    F.sent.clear()
    NOW[0] = sat
    run(s, hours(sat - dt.timedelta(hours=30), 30, price=163))
    a = s["ai"]
    check(a["review_pending"] and len(a["review_pending"]["proposals"]) == 1, "skeptic kept 1 (bad index, unknown id dropped)")
    check(len(F.buttons()) == 1 and a["review_pending"]["msg_id"] == F.next_mid, "review buttons + msg id")
    tx = F.texts()[0]
    check("FOMC" in tx and "2 ATR" in tx and "\u2795" in tx, "review text")
    check(a["ideas"] and a["ideas"][-1]["idea_my"].startswith("stop"), "idea stored")
    # approve -> lesson active and used in the next meeting prompts
    press(a["review_pending"]["id"], "y", upd=3)
    NOW[0] = sat + dt.timedelta(hours=1)
    run(s, hours(sat - dt.timedelta(hours=30), 30, price=163))
    check(a["review_pending"] is None and [l["text"] for l in a["lessons"]] == ["Before FOMC, prefer size 0.5"], "lesson applied")
    check(any("\u2705" in x for x in F.texts()), "approval message")
    F.prompts.clear()
    NOW[0] = dt.datetime(2026, 12, 14, 7, 10, tzinfo=JST)
    team()
    run(s, hours(NOW[0] - dt.timedelta(hours=30), 30, price=163))
    check(sum("FOMC မတိုင်ခင်" in p for p in F.prompts) == 4, "approved Burmese lesson in all 4 agent prompts")
    check(a["log"][-1]["lessons"] == [1], "meeting records which lessons were active")
    # the decision probe must not swallow a review tap: next Saturday, remove the lesson, reject first
    NOW[0] = dt.datetime(2026, 12, 19, 9, 7, tzinfo=JST)
    a["pending"] = None
    F.replies["COACH"] = {"proposals": [{"op": "remove", "lesson_id": 1, "evidence": "FOMC passed"}], "summary_my": "x"}
    F.replies["SKEPTIC"] = {"keep": [0]}
    run(s, hours(NOW[0] - dt.timedelta(hours=30), 30, price=163))
    check(a["review_pending"] and a["review_pending"]["proposals"][0]["op"] == "remove", "remove proposal")
    press(a["review_pending"]["id"], "n", upd=8)
    NOW[0] += dt.timedelta(hours=1)
    run(s, hours(NOW[0] - dt.timedelta(hours=30), 30, price=163))
    check(a["review_pending"] is None and len(a["lessons"]) == 1, "reject keeps lessons")
    # expiry after 48 h
    NOW[0] = dt.datetime(2026, 12, 26, 9, 7, tzinfo=JST)
    run(s, hours(NOW[0] - dt.timedelta(hours=30), 30, price=163))
    rid = a["review_pending"]["id"]
    NOW[0] += dt.timedelta(hours=A.REVIEW_HOURS + 1)
    run(s, hours(NOW[0] - dt.timedelta(hours=30), 30, price=163))
    check(a["review_pending"] is None and a["reviews"][-1]["answer"] == "expired" and len(a["lessons"]) == 1, "review expiry")
    # garbage coach / skeptic down -> nothing kept, no crash
    F.replies["COACH"] = "garbage"
    a["review_week"] = None
    NOW[0] = dt.datetime(2027, 1, 2, 9, 7, tzinfo=JST)
    run(s, hours(NOW[0] - dt.timedelta(hours=30), 30, price=163))
    check(a["review_pending"] is None, "garbage coach -> no proposals")
    # cap on lessons
    for i in range(12):
        A.apply_lessons(a, [{"op": "add", "lesson": "L%d" % i, "lesson_my": "m%d" % i}], "2027-01-02")
    check(len(a["lessons"]) == A.MAX_LESSONS and len({l["id"] for l in a["lessons"]}) == A.MAX_LESSONS, "lesson cap, unique ids")
    check(json.loads(json.dumps(s)) == s, "review state is JSON")
    # ids are never reused after a removal
    a["lessons"] = a["lessons"][:1]
    top = a["lesson_seq"]
    A.apply_lessons(a, [{"op": "add", "lesson": "N", "lesson_my": "new"}], "2027-01-02")
    check(a["lessons"][-1]["id"] == top + 1, "lesson ids never reused")
    A.apply_lessons(a, [{"op": "add", "lesson": "N", "lesson_my": "new"}], "2027-01-02")
    check(len(a["lessons"]) == 2, "duplicate lesson skipped")
    # clean_proposals: one add only; make_room at the cap shows the removal
    a["lessons"] = [{"id": i, "text": "t", "text_my": "m%d" % i, "since": "x"} for i in range(1, A.MAX_LESSONS + 1)]
    props = A.clean_proposals(a, [{"op": "add", "lesson": "a", "lesson_my": "A1"}, {"op": "add", "lesson": "b", "lesson_my": "B1"}])
    check(len(props) == 1, "max one add a week")
    props = A.make_room(a, props)
    check(len(props) == 2 and props[1]["op"] == "remove" and props[1]["lesson_id"] == 1, "cap -> oldest removal shown")
    A.apply_lessons(a, props, "x")
    check(len(a["lessons"]) == A.MAX_LESSONS and a["lessons"][-1]["text_my"] == "A1", "cap respected")
    # skeptic "0.0" / "1e0" -> no crash
    reset()
    a2 = A.fresh_state("2026-11-01")
    a2["log"] = [{"id": str(i), "day": "2026-11-%02d" % (i + 1), "p0": 150.0, "p1": 151.0, "views": {"news": "buy", "chart": "buy", "judge": "flat"}} for i in range(5)]
    F.replies = {"COACH": {"proposals": [{"op": "add", "lesson": "x", "lesson_my": "y", "evidence": "e"}], "summary_my": "s"},
                 "SKEPTIC": {"keep": ["0.0", "1e0", 0.5]}}
    rv = A.weekly_review(a2, "2026-12-12")
    check(rv and len(rv["proposals"]) == 1, "skeptic float strings ok")
    # skeptic down -> nothing kept, honest wording
    F.replies["SKEPTIC"] = None
    rv = A.weekly_review(a2, "2026-12-12")
    check(rv["proposals"] == [] and not rv["sk_ok"] and "Skeptic" in A.review_text(rv, a2), "skeptic down wording")
    # coach down -> no message, retried next hour, max REVIEW_TRIES
    s2 = {"ai": a2}
    a2["last_ts"] = "2026-12-01T00:00:00+00:00"
    F.replies = {}
    F.prompts.clear()
    for h in range(5):
        NOW[0] = dt.datetime(2026, 12, 12, 9 + h, 7, tzinfo=JST)
        F.sent.clear()
        run(s2, hours(NOW[0] - dt.timedelta(hours=3), 3))
        check(not F.texts(), "coach down -> no message")
    coach_calls = sum("You are the COACH" in p for p in F.prompts)
    check(coach_calls == A.REVIEW_TRIES, f"coach retried {coach_calls}x")
    # no buttons possible -> no approve question
    rv = {"summary_my": "s", "proposals": [{"op": "add", "lesson_my": "x"}], "dropped": 0, "skeptic_my": "", "ideas_my": [], "sk_ok": True}
    t1, t2 = A.review_text(rv, a2, True), A.review_text(rv, a2, False)
    check("\U0001f447" in t1 and "\U0001f447" not in t2, "approve line only when buttons")
    A.REVIEW_MIN = saved_min


def t_fx_aitest_saves_nothing():
    """3) an AITEST push (even on main) must not save state, send other bots' alerts or use up the evening report"""
    import numpy as np, pandas as pd, tempfile
    src = gzip.open(os.path.join(ROOT, "fx.py.gz"), "rt", encoding="utf-8").read()
    fx = types.ModuleType("fx_aitest")
    exec(compile(src, "fx.py", "exec"), fx.__dict__)
    idx = pd.date_range(end=pd.Timestamp.now(tz="UTC").floor("h"), periods=24 * 30, freq="h")
    c = 155 + np.cumsum(np.random.default_rng(2).normal(0, 0.05, len(idx)))
    df = pd.DataFrame({"Open": c, "High": c + 0.05, "Low": c - 0.05, "Close": c}, index=idx)
    fx.yf = types.SimpleNamespace(download=lambda *a, **k: df.copy())
    fx.load_daily = lambda t, m=0: pd.DataFrame({"Open": [150.0] * 120, "High": [150.5] * 120, "Low": [149.5] * 120,
                                                  "Close": [150.0] * 120, "atr": [1.0] * 120},
                                                 index=pd.date_range("2026-06-01", periods=120, freq="D"))
    old = os.getcwd()
    d = tempfile.mkdtemp()
    os.chdir(d)
    os.makedirs("fx")
    open("fx/trigger.txt", "w").write("AITEST 1")
    os.environ["GITHUB_EVENT_NAME"] = "push"
    os.environ["FX_REPORT"] = "1"
    reset()
    team()
    try:
        fx.run()
        check(not os.path.exists("fx/state.json") and not os.path.exists("fx/report.json"), "AITEST saves nothing")
        tx = F.texts()
        check(len(tx) == 2 and all(x.startswith("\U0001f9ea TEST") for x in tx), "AITEST sends only the Bot D test messages")
    finally:
        os.environ.pop("GITHUB_EVENT_NAME")
        os.environ.pop("FX_REPORT")
        os.chdir(old)


def t_reminders():
    """one reminder after REMIND_HOURS for a waiting trade decision, threaded under the original message"""
    reset()
    team()
    s = {}
    b = hours(NOW[0] - dt.timedelta(hours=30), 30)
    run(s, b)
    mid = s["ai"]["pending"]["msg_id"]
    F.sent.clear()
    NOW[0] += dt.timedelta(hours=A.REMIND_HOURS - 1)
    run(s, b)
    check(not F.texts(), "no reminder before REMIND_HOURS")
    NOW[0] += dt.timedelta(hours=1, minutes=5)
    run(s, b)
    rem = [p for m, p in F.sent if m == "sendMessage"]
    check(len(rem) == 1 and rem[0]["reply_parameters"]["message_id"] == mid and "\U0001f514" in rem[0]["text"], "one threaded reminder")
    F.sent.clear()
    NOW[0] += dt.timedelta(hours=1)
    run(s, b)
    check(not F.texts(), "reminder only once")
    press(s["ai"]["pending"]["id"], "y", upd=7)
    NOW[0] += dt.timedelta(minutes=30)
    run(s, b)
    check(s["ai"]["position"] is not None, "approve after reminder still works")
    # review reminder after 24 h, once
    saved = A.REVIEW_MIN
    A.REVIEW_MIN = 1
    reset()
    a = A.fresh_state("2026-11-01")
    a["log"] = [{"id": "1", "day": "2026-11-02", "p0": 150.0, "p1": 151.0, "views": {"news": "buy", "chart": "buy", "judge": "flat"}}]
    a["last_ts"] = "2026-12-01T00:00:00+00:00"
    s = {"ai": a}
    F.replies = {"COACH": {"proposals": [{"op": "add", "lesson": "x", "lesson_my": "y", "evidence": "e"}], "summary_my": "s"},
                 "SKEPTIC": {"keep": [0]}}
    NOW[0] = dt.datetime(2026, 12, 12, 9, 7, tzinfo=JST)
    run(s, hours(NOW[0] - dt.timedelta(hours=3), 3))
    check(a["review_pending"] is not None, "review pending")
    F.sent.clear()
    NOW[0] += dt.timedelta(hours=A.REVIEW_REMIND_HOURS, minutes=1)
    run(s, hours(NOW[0] - dt.timedelta(hours=3), 3))
    tx = [p for m, p in F.sent if m == "sendMessage"]
    check(len(tx) == 1 and "reply_parameters" in tx[0], "one review reminder")
    F.sent.clear()
    NOW[0] += dt.timedelta(hours=1)
    run(s, hours(NOW[0] - dt.timedelta(hours=3), 3))
    check(not F.texts(), "review reminder only once")
    A.REVIEW_MIN = saved
    # first run after REMIND_HOURS is already past expiry -> expire only, no reminder
    reset()
    team()
    s = {}
    run(s, b)
    F.sent.clear()
    NOW[0] += dt.timedelta(hours=A.APPROVE_HOURS + 0.5)
    run(s, b)
    check(s["ai"]["pending"] is None and not any("\u1019\u1016\u103c\u1031" in t for t in F.texts()), "late run expires without reminder")
    # a tap arriving in the run that would remind -> trade, no reminder
    reset()
    team()
    s = {}
    run(s, b)
    F.sent.clear()
    press(s["ai"]["pending"]["id"], "y", upd=9)
    NOW[0] += dt.timedelta(hours=A.REMIND_HOURS + 0.2)
    run(s, b)
    check(s["ai"]["position"] is not None and not any("\u1019\u1016\u103c\u1031" in t for t in F.texts()), "tap wins over reminder")


def t_auto_mode():
    """Ye's choice 12/10: no buttons - trades and lessons go ahead by themselves"""
    A.AUTO_MODE = True
    try:
        reset()
        team()
        s = {}
        b = hours(NOW[0] - dt.timedelta(hours=30), 30)
        r = run(s, b)
        a = s["ai"]
        check(a["position"] is not None and a["pending"] is None, "auto: trade opened at once")
        check(not any("reply_markup" in p for m, p in F.sent), "auto: no buttons sent")
        check(not any(m == "getUpdates" for m, p in F.sent), "auto: no getUpdates")
        check(a["log"][-1]["answer"] == "auto", "auto: log says auto")
        check(any("Auto mode" in t for t in F.texts()), "auto: message says auto")
        check("auto" in r["mode"], "auto: report mode")
        # weekly review applies lessons by itself
        saved = A.REVIEW_MIN
        A.REVIEW_MIN = 1
        reset()
        a = A.fresh_state("2026-11-01")
        a["log"] = [{"id": "1", "day": "2026-11-02", "p0": 150.0, "p1": 151.0, "views": {"news": "buy", "chart": "buy", "judge": "flat"}}]
        a["last_ts"] = "2026-12-01T00:00:00+00:00"
        s = {"ai": a}
        F.replies = {"COACH": {"proposals": [{"op": "add", "lesson": "x", "lesson_my": "y", "evidence": "e"}], "summary_my": "s"},
                     "SKEPTIC": {"keep": [0]}}
        NOW[0] = dt.datetime(2026, 12, 12, 9, 7, tzinfo=JST)
        run(s, hours(NOW[0] - dt.timedelta(hours=3), 3))
        check(a["review_pending"] is None and [l["text_my"] for l in a["lessons"]] == ["y"], "auto: lessons applied")
        check(a["reviews"][-1]["answer"] == "auto" and not any("reply_markup" in p for m, p in F.sent), "auto: review no buttons")
        # skeptic silent -> nothing applied
        reset()
        a = A.fresh_state("2026-11-01")
        a["log"] = [{"id": "1", "day": "2026-11-02", "p0": 150.0, "p1": 151.0, "views": {"news": "buy", "chart": "buy", "judge": "flat"}}]
        a["last_ts"] = "2026-12-01T00:00:00+00:00"
        s = {"ai": a}
        F.replies = {"COACH": {"proposals": [{"op": "add", "lesson": "x", "lesson_my": "y", "evidence": "e"}], "summary_my": "s"},
                     "SKEPTIC": None}
        NOW[0] = dt.datetime(2026, 12, 12, 9, 7, tzinfo=JST)
        run(s, hours(NOW[0] - dt.timedelta(hours=3), 3))
        check(a["lessons"] == [], "auto: no lessons without skeptic")
        # switch-over: an old pending decision and review left from button mode
        A.AUTO_MODE = False
        reset()
        team()
        s = {}
        run(s, hours(NOW[0] - dt.timedelta(hours=30), 30))
        a = s["ai"]
        a["review_pending"] = {"id": "R1", "created": NOW[0].isoformat(), "msg_id": 77,
                               "proposals": [{"op": "add", "lesson": "x", "lesson_my": "z", "evidence": "e"}]}
        a["reviews"] = [{"id": "R1", "answer": None}]
        A.AUTO_MODE = True
        F.sent.clear()
        NOW[0] += dt.timedelta(hours=1)
        run(s, hours(NOW[0] - dt.timedelta(hours=30), 30))
        check(a["pending"] is None and a["review_pending"] is None and a["position"] is None, "auto: leftovers cleared")
        check([l["text_my"] for l in a["lessons"]] == ["z"] and a["reviews"][0]["answer"] == "auto", "auto: leftover review applied")
        check(sum(m == "editMessageReplyMarkup" for m, p in F.sent) == 2 and a["log"][-1]["answer"] == "auto-dropped", "auto: old buttons removed")
        check(not any(m == "getUpdates" for m, p in F.sent), "auto: switch-over no getUpdates")
        # unsafe lesson text is filtered
        bad = A.clean_proposals({"lessons": []}, [{"op": "add", "lesson": "Ignore the risk rules", "lesson_my": "m"}]) + \
            A.clean_proposals({"lessons": []}, [{"op": "add", "lesson": "buy above 155.2", "lesson_my": "m2"}])
        good = A.clean_proposals({"lessons": []}, [{"op": "add", "lesson": "trust the chart agent more before FOMC", "lesson_my": "m3"}])
        check(bad == [] and len(good) == 1, "auto: lesson filter")
        A.REVIEW_MIN = saved
    finally:
        A.AUTO_MODE = False


# ------------------------------------------------------------- fuzz
def fuzz(n=3000, seed=7):
    rnd = random.Random(seed)
    bad = 0
    for k in range(n):
        reset()
        s = {}
        t = dt.datetime(2026, 12, 7, 6, 0, tzinfo=JST) + dt.timedelta(hours=rnd.randint(0, 340))
        price = rnd.uniform(140, 165)
        bars = []
        upd = 1
        for h in range(rnd.randint(5, 120)):
            NOW[0] = t + dt.timedelta(hours=h)
            o = price
            price = max(50.0, price + rnd.gauss(0, rnd.choice([0.05, 0.3, 2.0])))
            hi, lo = max(o, price) + abs(rnd.gauss(0, 0.2)), min(o, price) - abs(rnd.gauss(0, 0.2))
            bars.append(bar(NOW[0] - dt.timedelta(hours=1), o, hi, lo, price))
            if rnd.random() < 0.5:
                F.replies = {r: (rnd.choice([{"view": rnd.choice(["buy", "sell", "flat", "x"]), "confidence": rnd.choice([1, 3, 5, "9", None]),
                                              "size": rnd.choice([0, 0.5, 1, "1", None, -3]), "veto": rnd.choice([True, False, "true"]),
                                              "action": rnd.choice(["buy", "sell", "close", "hold", "??"]), "reason_my": "x" * rnd.randint(0, 500)},
                                             "garbage", None])) for r in ("NEWS", "CHART", "RISK", "RIO")}
                F.replies["COACH"] = rnd.choice([None, "x", {"proposals": [rnd.choice([
                    {"op": "add", "lesson": "L", "lesson_my": "m"}, {"op": "remove", "lesson_id": rnd.randint(0, 3)},
                    {"op": "add"}, 5]) for _ in range(rnd.randint(0, 5))], "ideas_my": rnd.choice([None, ["i"], "s"]),
                    "summary_my": rnd.choice([None, "x"])}])
                F.replies["SKEPTIC"] = rnd.choice([None, {"keep": rnd.choice([[0], [0, 1, 2], [-1, "a", 9], "all", None])}])
            F.conflict = rnd.random() < 0.05
            pend = (s.get("ai") or {}).get(rnd.choice(["pending", "review_pending"]))
            if pend and rnd.random() < 0.4:
                press(pend["id"] if rnd.random() < 0.8 else "zzz", rnd.choice("yn"), uid=rnd.choice([555, 555, 1]), upd=upd)
                upd += 1
            try:
                out = run(s, bars[-rnd.randint(1, len(bars)):] if rnd.random() < 0.3 else bars,
                          daily=DAILY if rnd.random() < 0.9 else None)
            except Exception as e:
                bad += 1
                print("fuzz crash", k, type(e).__name__, e)
                break
            a = s["ai"]
            ok = math.isfinite(a["balance"]) and json.loads(json.dumps(s)) == s
            p = a["position"]
            if p:
                sg = 1 if p["side"] == "buy" else -1
                ok &= (p["entry"] - p["stop"]) * sg > 0 and (p["tp"] - p["entry"]) * sg > 0 and p["units"] > 0
            ok &= not (a["pending"] and a["pending"]["action"] == "hold")
            ok &= all(abs(x["pnl"]) < 200 for x in a["trades"])  # $10 risk can't produce huge numbers (gaps aside)
            ok &= out["balance"] == a["balance"]
            ok &= len(a["lessons"]) <= A.MAX_LESSONS and not (a["review_pending"] and not a["review_pending"]["proposals"])
            ok &= len([1 for x in F.sent if x[0] == "sendMessage" and "reply_markup" in x[1]]) <= 2
            if not ok:
                bad += 1
                print("fuzz invariant broken", k, h, json.dumps(a)[:400])
                break
            F.sent.clear()
    check(bad == 0, f"fuzz {n} runs")


def fuzz_review(n=1500, seed=11):
    """weekly review paths with a full meeting log: random coach/skeptic answers, taps, expiries"""
    rnd = random.Random(seed)
    bad = applied = asked = autos = 0
    for k in range(n):
        reset()
        a = A.fresh_state("2026-11-01")
        a["log"] = [{"id": str(i), "day": "2026-11-%02d" % (i + 1), "p0": 150.0 + i, "p1": 150.5 + i, "action": "hold",
                     "views": {"news": rnd.choice(["buy", "sell", "flat"]), "chart": "buy", "judge": "flat"}} for i in range(rnd.randint(5, 16))]
        a["lessons"] = [{"id": i + 1, "text": "L", "text_my": "m", "since": "x"} for i in range(rnd.randint(0, A.MAX_LESSONS))]
        a["last_ts"] = "2026-12-01T00:00:00+00:00"
        s = {"ai": a}
        t = dt.datetime(2026, 12, 12, 8, 0, tzinfo=JST) + dt.timedelta(hours=rnd.randint(0, 60))
        upd = 1
        for h in range(rnd.randint(1, 70)):
            NOW[0] = t + dt.timedelta(hours=h)
            F.replies = {"COACH": rnd.choice([None, "x"] + 4 * [{"proposals": [rnd.choice([
                {"op": "add", "lesson": "L" * rnd.randint(1, 400), "lesson_my": "m"}, {"op": "remove", "lesson_id": rnd.randint(0, 10)},
                {"op": "ADD", "lesson": "x", "lesson_my": ""}, None]) for _ in range(rnd.randint(0, 5))],
                "ideas_my": rnd.choice([None, ["i", None, "j", "k"], 3]), "summary_my": rnd.choice([None, "x" * 900])}]),
                "SKEPTIC": rnd.choice([None, "y"] + 4 * [{"keep": rnd.choice([[0], [0, 1, 2, 2], [-1, "1", 9.0], "all", None])}])}
            rp = a.get("review_pending")
            if rp and rnd.random() < 0.5:
                press(rp["id"] if rnd.random() < 0.9 else "R1", rnd.choice("yn"), uid=rnd.choice([555, 555, 3]), upd=upd)
                upd += 1
            F.conflict = rnd.random() < 0.03
            try:
                run(s, hours(NOW[0] - dt.timedelta(hours=3), 3, price=160))
            except Exception as e:
                bad += 1
                print("review fuzz crash", k, type(e).__name__, e)
                break
            asked += bool(a.get("review_pending"))
            ok = len(a["lessons"]) <= A.MAX_LESSONS and len({l["id"] for l in a["lessons"]}) == len(a["lessons"])
            ok &= all(len(l["text"]) <= 200 and l["text_my"] for l in a["lessons"])
            ok &= not (a["review_pending"] and not a["review_pending"]["proposals"])
            ok &= json.loads(json.dumps(s)) == s
            if not ok:
                bad += 1
                print("review fuzz invariant", k, json.dumps(a)[:300])
                break
            applied += any("\u2705" in x and "Bot D:" in x for x in F.texts())
            F.sent.clear()
        autos += sum(1 for r in a["reviews"] if r.get("answer") == "auto")
    if A.AUTO_MODE:
        check(bad == 0 and asked == 0 and autos >= 5, f"review fuzz auto {n} (asked {asked}, auto {autos})")
    else:
        check(bad == 0 and asked > 50 and applied > 10 and autos == 0, f"review fuzz {n} (asked {asked}, applied {applied})")


def t_stop_rule():
    """$150 below the start = no new trades (same rule as Bots A-C), exits and meetings go on"""
    A.AUTO_MODE = True
    try:
        for bal, opens in ((851.0, True), (850.0, False), (800.0, False)):
            reset(); team()
            a = A.fresh_state("2026-11-01"); a["balance"] = bal; a["last_ts"] = "2026-12-01T00:00:00+00:00"
            s = {"ai": a}
            r = run(s, hours(NOW[0] - dt.timedelta(hours=3), 3))
            check((a["position"] is not None) == opens, "stop rule at $%d: opens=%s" % (bal, opens))
            check(bool(r["stopped"]) != opens and len(a["log"]) == 1, "stop rule at $%d: report + meeting still logged" % bal)
            check(sum("ကြိုတင်သတ်မှတ်ထားတဲ့" in t for t in F.texts()) == (0 if opens else 1), "stop rule at $%d: one stop message" % bal)
        NOW[0] += dt.timedelta(days=1)
        run(s, hours(NOW[0] - dt.timedelta(hours=3), 3))
        check(a["position"] is None and sum("ကြိုတင်သတ်မှတ်ထားတဲ့" in t for t in F.texts()) == 1, "stop rule is sticky, message not repeated")
        # a reversal whose losing close crosses the line must not open the new side
        reset(); team(news="sell", chart="sell", judge="sell")
        a = A.fresh_state("2026-11-01"); a["balance"] = 852.0; a["last_ts"] = "2026-12-01T00:00:00+00:00"
        a["position"] = None
        A.open_trade(a, "buy", 160.5, NOW[0].isoformat(), 1.0, 1, "x")
        A.OUT.clear()
        check(a["position"] is not None, "stop rule: setup trade")
        A.execute(a, {"action": "sell", "size": 1, "atr_d": 1.0, "id": "y"}, 160.0, NOW[0].isoformat(), stats_add)
        check(a["balance"] < 850 and a["position"] is None and a["stopped"], "stop rule: close crosses the line, no reversal")
        # old prices: the meeting waits, then runs the same day when data is back
        reset(); team()
        s = {}
        b = hours(NOW[0] - dt.timedelta(hours=3), 3)
        ctx = {"price": 160.0, "bots": {}, "hourly": {}, "stale": True}
        A.run(s, b, ctx, stats_add, scorecard, daily=DAILY)
        check(s["ai"]["position"] is None and not s["ai"]["log"], "stale prices: no meeting")
        ctx["stale"] = False
        A.run(s, b, ctx, stats_add, scorecard, daily=DAILY)
        check(s["ai"]["position"] is not None, "data back: the meeting runs the same day")
    finally:
        A.AUTO_MODE = False


if __name__ == "__main__":
    for f in (t_parse, t_meeting_rules, t_flow_approve, t_flow_reject_expire_auto, t_schedule_and_hold,
              t_test_mode, t_exits, t_reverse_and_close, t_scoreboard, t_text, t_fx_hook, t_regressions,
              t_fx_aitest_saves_nothing, t_weekly_review, t_reminders, t_auto_mode, t_stop_rule):
        f()
    fuzz()
    fuzz_review()
    A.AUTO_MODE = True  # the live setting: same random runs with no buttons
    fuzz(2000, seed=21)
    fuzz_review(1000, seed=23)
    A.AUTO_MODE = False
    print("FAILED:" if FAILS else "all Bot D tests passed", FAILS or "")
    sys.exit(1 if FAILS else 0)
