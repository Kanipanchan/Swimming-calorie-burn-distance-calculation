# swim_calculator_flexible.py

METS = {
    "swim": {
        "fr":  {"easy": 6.5, "mod": 8.0, "hard": 9.5},
        "fly": {"easy": 8.0, "mod": 10.0, "hard": 12.0},
        "br":  {"easy": 7.0, "mod": 8.5, "hard": 10.0},
        "ba":  {"easy": 6.5, "mod": 8.0, "hard": 9.0},
    },
    "kick": {
        "fr":  {"easy": 7.5, "mod": 9.0, "hard": 10.5},
        "fly": {"easy": 8.5, "mod": 10.5, "hard": 12.5},
        "br":  {"easy": 7.5, "mod": 9.0, "hard": 10.5},
        "ba":  {"easy": 7.0, "mod": 8.5, "hard": 10.0},
    },
    "pull": {
        "fr":  {"easy": 6.0, "mod": 7.5, "hard": 9.0},
        "fly": {"easy": 7.0, "mod": 8.5, "hard": 10.5},
        "br":  {"easy": 6.5, "mod": 8.0, "hard": 9.5},
        "ba":  {"easy": 6.0, "mod": 7.5, "hard": 8.5},
    },
    "scull": {
        "fr":  {"easy": 5.5, "mod": 6.5, "hard": 7.5},
        "fly": {"easy": 6.0, "mod": 7.0, "hard": 8.0},
        "br":  {"easy": 5.5, "mod": 6.5, "hard": 7.5},
        "ba":  {"easy": 5.5, "mod": 6.5, "hard": 7.5},
    }
}

INTENSITIES = {"easy", "mod", "hard"}
STROKES = {"fr", "fly", "br", "ba"}
MODES = {"swim", "kick", "pull", "scull"}


def parse_line(line):
    tokens = line.lower().split()

    numbers = [int(t) for t in tokens if t.isdigit()]
    words = [t for t in tokens if not t.isdigit()]

    # デフォルト
    intensity = "easy"
    stroke = "fr"
    mode = "swim"
    reps = 1
    distance = None

    for w in words:
        if w in INTENSITIES:
            intensity = w
        elif w in STROKES:
            stroke = w
        elif w in MODES:
            mode = w

    if len(numbers) == 1:
        distance = numbers[0]
    elif len(numbers) >= 2:
        distance = min(numbers)
        reps = max(numbers)

    if distance is None:
        raise ValueError("距離が判別できません")

    return {
        "distance": distance,
        "reps": reps,
        "intensity": intensity,
        "stroke": stroke,
        "mode": mode
    }


def calculate(menu, weight):
    total_distance = 0
    total_cal = 0

    for m in menu:
        d = m["distance"] * m["reps"]
        total_distance += d

        time_hr = ((d / 100) * 2) / 60
        met = METS[m["mode"]][m["stroke"]][m["intensity"]]
        total_cal += met * weight * time_hr

    return total_distance, total_cal


def main():
    print("=== 水泳 柔軟入力対応カロリー計算 ===")

    weight = 63
    bmr = 1550

    print("\n自由入力OK（例）:")
    print("50 easy fr swim 6")
    print("6 50 fr easy")
    print("25 fly kick")
    print("終了: end\n")

    menu = []

    while True:
        line = input("> ")
        if line == "end":
            break

        try:
            parsed = parse_line(line)
            menu.append(parsed)
        except Exception as e:
            print("⚠ 解釈できませんでした:", e)

    dist, swim_cal = calculate(menu, weight)
    total = bmr + 450 + swim_cal

    print("\n=== 結果 ===")
    print(f"総距離: {dist} m")
    print(f"水泳消費: {swim_cal:.0f} kcal")
    print(f"総消費: {total:.0f} kcal")

    print("\n=== 摂取目安 ===")
    print(f"維持     : {total:.0f} kcal")
    print(f"絞り気味 : {total - 300:.0f} kcal")
    print(f"回復重視 : {total + 200:.0f} kcal")


if __name__ == "__main__":
    main()
