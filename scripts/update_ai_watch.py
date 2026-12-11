#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI WATCH 데이터 자동 갱신 — 무료 공개 시세 소스만 사용한다.

  python scripts/update_ai_watch.py [--dry-run] [--no-html] [--json PATH] [--html PATH]

동작
  1) assets/ai-watch-data.json 을 읽는다.
  2) `tk`(상장 티커)가 있는 항목만 주가·등락률·시가총액·일별 종가 시계열을 다시 받아 갱신한다.
  3) 수집에 실패하면 기존 값을 그대로 두고 fetch_status / error_log 에 실패 시각과 사유를 남긴다.
     (실패한 값을 최신 데이터처럼 덮어쓰지 않는다.)
  4) JSON을 저장하고, ai-watch.html 안의 데이터 블록(/* AI_WATCH_DATA_BEGIN */ ~ END)을 같은 내용으로 교체한다.

소스
  - 미국 상장: api.nasdaq.com (info / summary / historical) — 비공식 공개 JSON, 지연 시세
  - 대체/홍콩: query1.finance.yahoo.com v8 chart (range=1y, interval=1d)

한계(자동화 불가)
  - Similarweb 웹 트래픽·앱 다운로드: 유료 API. 사이트 공개 페이지를 수동 확인해야 한다.
  - 비상장사 기업가치: 투자 라운드 발표 시점에만 바뀐다. 공식 발표를 사람이 확인해 JSON에 넣는다.
"""
import argparse
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON_PATH = os.path.join(ROOT, "assets", "ai-watch-data.json")
HTML_PATH = os.path.join(ROOT, "ai-watch.html")
BEGIN = "/* AI_WATCH_DATA_BEGIN */"
END = "/* AI_WATCH_DATA_END */"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")


def now_kst():
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).isoformat(timespec="seconds")


def http_json(url, timeout=25):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "application/json,text/plain,*/*",
        "Accept-Language": "en-US,en;q=0.9",
    })
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def num(s):
    if s is None:
        return None
    s = str(s).replace("$", "").replace(",", "").replace("%", "").replace("HK$", "").strip()
    if s in ("", "N/A", "-", "--"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def us_quote(ticker):
    """Nasdaq 공개 엔드포인트: 가격·등락률·시가총액."""
    info = http_json(f"https://api.nasdaq.com/api/quote/{ticker}/info?assetclass=stocks")
    p = (info.get("data") or {}).get("primaryData") or {}
    price = num(p.get("lastSalePrice"))
    chg = num(p.get("percentageChange"))
    asof_raw = p.get("lastTradeTimestamp") or ""
    summary = http_json(f"https://api.nasdaq.com/api/quote/{ticker}/summary?assetclass=stocks")
    sd = (summary.get("data") or {}).get("summaryData") or {}
    mcap = num((sd.get("MarketCap") or {}).get("value"))
    if price is None:
        raise ValueError("no price in nasdaq response")
    try:
        asof = dt.datetime.strptime(asof_raw, "%b %d, %Y").strftime("%Y-%m-%d")
    except ValueError:
        asof = asof_raw or None
    return {"price": price, "chg": chg, "mcap_usd": mcap, "asof": asof, "provider": "Nasdaq"}


def us_history(ticker, year=1):
    start = (dt.date.today() - dt.timedelta(days=366 * year)).isoformat()
    j = http_json("https://api.nasdaq.com/api/quote/%s/historical?assetclass=stocks&fromdate=%s&limit=400"
                  % (ticker, start))
    rows = (((j.get("data") or {}).get("tradesTable") or {}).get("rows")) or []
    out = []
    for r in rows:
        c = num(r.get("close"))
        if c is None:
            continue
        try:
            d = dt.datetime.strptime(r["date"], "%m/%d/%Y").strftime("%Y-%m-%d")
        except (KeyError, ValueError):
            continue
        out.append([d, c])
    out.sort(key=lambda x: x[0])
    return out


def yahoo_quote(ticker):
    j = http_json("https://query1.finance.yahoo.com/v8/finance/chart/%s?range=5d&interval=1d" % ticker)
    res = (j.get("chart") or {}).get("result") or []
    if not res:
        raise ValueError("no yahoo result")
    meta = res[0]["meta"]
    price = meta.get("regularMarketPrice")
    chg = meta.get("regularMarketChangePercent")
    if price is None:
        raise ValueError("no yahoo price")
    ts = meta.get("regularMarketTime")
    asof = dt.datetime.utcfromtimestamp(ts).strftime("%Y-%m-%d") if ts else None
    return {"price": float(price), "chg": float(chg) if chg is not None else None,
            "mcap_usd": None, "asof": asof, "provider": "Yahoo Finance"}


def yahoo_history(ticker):
    j = http_json("https://query1.finance.yahoo.com/v8/finance/chart/%s?range=1y&interval=1d" % ticker)
    res = (j.get("chart") or {}).get("result") or []
    if not res:
        raise ValueError("no yahoo result")
    r = res[0]
    ts = r.get("timestamp") or []
    close = ((r.get("indicators") or {}).get("quote") or [{}])[0].get("close") or []
    out = []
    for i, t in enumerate(ts):
        c = close[i] if i < len(close) else None
        if c is None:
            continue
        d = dt.datetime.utcfromtimestamp(t).strftime("%Y-%m-%d")
        out.append([d, round(float(c), 4)])
    return out


def fetch_ticker(ticker):
    """미국 티커는 Nasdaq → Yahoo 순, 그 외는 Yahoo 우선."""
    errors = []
    is_us = "." not in ticker
    order = (us_quote, yahoo_quote) if is_us else (yahoo_quote, us_quote)
    quote = None
    for fn in order:
        try:
            quote = fn(ticker)
            break
        except (urllib.error.URLError, urllib.error.HTTPError, ValueError, KeyError, TimeoutError) as e:
            errors.append("%s: %s" % (fn.__name__, e))
    series = []
    horder = (us_history, yahoo_history) if is_us else (yahoo_history, us_history)
    for fn in horder:
        try:
            series = fn(ticker)
            if len(series) > 5:
                break
            errors.append("%s: too few rows (%d)" % (fn.__name__, len(series)))
        except (urllib.error.URLError, urllib.error.HTTPError, ValueError, KeyError, TimeoutError) as e:
            errors.append("%s: %s" % (fn.__name__, e))
    return quote, series, errors


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=JSON_PATH)
    ap.add_argument("--html", default=HTML_PATH)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-html", action="store_true")
    args = ap.parse_args()

    with open(args.json, encoding="utf-8") as f:
        data = json.load(f)
    data.setdefault("fetch_status", {})
    data.setdefault("error_log", [])
    stamp = now_kst()

    # 티커 중복 제거(여러 제품이 같은 모기업을 쓸 수 있음)
    tickers = {}
    for cat in data["data"].values():
        for it in cat["items"]:
            if it.get("tk"):
                tickers.setdefault(it["tk"], []).append(it)

    ok = 0
    for tk, items in sorted(tickers.items()):
        quote, series, errors = fetch_ticker(tk)
        if quote is None:
            data["fetch_status"][tk] = {"ok": False, "at": stamp, "error": "; ".join(errors)[:400]}
            data["error_log"].append({"at": stamp, "ticker": tk, "reason": "; ".join(errors)[:400]})
            data["error_log"] = data["error_log"][-40:]
            print("[FAIL] %s : %s" % (tk, errors[:1]), file=sys.stderr)
            continue
        for it in items:
            m = it.setdefault("m", {})
            st = m.setdefault("stk", {})
            st.update({
                "v": quote["price"],
                "chg": quote["chg"],
                "asof": quote["asof"],
                "basis": "종가(지연 시세)",
                "tk": tk,
                "src": {"n": quote["provider"], "u": "https://finance.yahoo.com/quote/%s/" % tk
                        if quote["provider"].startswith("Yahoo") else
                        "https://www.nasdaq.com/market-activity/stocks/%s" % tk.lower()},
            })
            # 상장 모기업 시가총액은 기업가치(val)로도 쓴다(상장사 기준).
            if quote.get("mcap_usd"):
                v = m.setdefault("val", {})
                v.update({"v": round(quote["mcap_usd"] / 1e9, 2), "chg": None, "asof": quote["asof"],
                          "basis": "상장 모기업 시가총액",
                          "src": {"n": "Nasdaq 시가총액",
                                  "u": "https://www.nasdaq.com/market-activity/stocks/%s" % tk.lower()}})
            if series:
                it["series"] = series
        data["fetch_status"][tk] = {"ok": True, "at": stamp, "price": quote["price"], "chg": quote["chg"],
                                    "asof": quote["asof"], "provider": quote["provider"],
                                    "points": len(series)}
        ok += 1
        print("[OK] %s %s %+.2f%% asof %s, %d pts" % (tk, quote["price"], quote["chg"] or 0, quote["asof"], len(series)))

    data["updated_at"] = stamp
    data["fetch_summary"] = {"ok": ok, "fail": len(tickers) - ok, "tickers": len(tickers), "at": stamp}

    if args.dry_run:
        print(json.dumps(data.get("fetch_summary"), ensure_ascii=False))
        return 0

    with open(args.json, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("saved", args.json)

    if not args.no_html and os.path.exists(args.html):
        with open(args.html, encoding="utf-8") as f:
            html = f.read()
        if BEGIN in html and END in html:
            payload = {k: data[k] for k in ("updated_at", "metric_basis", "fetch_status",
                                            "fetch_summary", "error_log", "data", "news") if k in data}
            block = BEGIN + "\n  var DATASET = " + json.dumps(payload, ensure_ascii=False,
                                                              separators=(",", ":")) + ";\n  " + END
            head, rest = html.split(BEGIN, 1)
            _, tail = rest.split(END, 1)
            html = head + block + tail
            with open(args.html, "w", encoding="utf-8") as f:
                f.write(html)
            print("patched", args.html)
        else:
            print("markers not found in html; skipped", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
