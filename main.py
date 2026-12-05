"""Rank likely breakouts from one offline snapshot."""
import json, math, os
from pathlib import Path


def rank(a):
    n = len(a)
    out = [0.0] * n
    for j, i in enumerate(sorted(range(n), key=a.__getitem__)):
        out[i] = j / max(1, n - 1)
    return out


def main():
    inp = Path(os.environ.get("INPUT_DIR", "/input"))
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    src = next(inp.glob("*.in"))
    data = json.loads(src.read_text())
    games = data["games"]
    # This median is a useful, robust week-level regime signal.
    drift = []
    for g in games:
        x = g["daily_visits"]
        recent = sum(x[-3:]) / min(3, len(x))
        earlier = sum(x[:-3]) / max(1, len(x) - 3)
        drift.append((recent + 3) / (earlier + 3))
    drift.sort()
    platform = drift[len(drift) // 2]
    eligible = [g for g in games if g["visits"] < 25000]
    if platform < .925 or not eligible:
        picks = []
    else:
        cols = [[] for _ in range(8)]
        for g in eligible:
            x = g["daily_visits"]
            n = len(x)
            recent = sum(x[-3:]) / min(3, n)
            earlier = sum(x[:-3]) / max(1, n - 3)
            mean = sum(x) / n
            den = sum((i - (n - 1) / 2) ** 2 for i in range(n)) or 1
            slope = sum((i - (n - 1) / 2) * (v - mean) for i, v in enumerate(x)) / den
            cols[0].append(math.log1p(g["visits"]))
            cols[1].append(math.log1p(recent))
            cols[2].append(math.log((recent + 3) / (earlier + 3)))
            cols[3].append(slope / (recent + 5))
            cols[4].append(g["favorites"] / (g["visits"] + 1))
            cols[5].append(g["avg_session_min"])
            cols[6].append(math.log1p(g["days_since_release"]))
            cols[7].append(x[-1] / (max(x) + 1))
        rs = [rank(c) for c in cols]
        # Fitted on the supplied practice weeks.  Ranks keep it stable when a
        # platform-wide viral week changes the scale of every daily series.
        w = (1.85, 4.08, 3.56, .18, .79, 2.86, .82, 3.19)
        scored = sorted(
            ((sum(w[j] * rs[j][i] for j in range(8)), g["id"])
             for i, g in enumerate(eligible)), reverse=True)
        count = 3 if platform < 1.03 else 7 if platform < 1.15 else 10
        picks = [ident for _, ident in scored[:count]]
    out.mkdir(parents=True, exist_ok=True)
    (out / (src.stem + ".out")).write_text(json.dumps({"ranked": picks}, separators=(",", ":")))


if __name__ == "__main__":
    main()
