import pandas as pd

def detect_scalper(file_path):
    df = pd.read_csv(file_path)


    df["OpenTime"] = pd.to_datetime(df["OpenTime"])
    df["CloseTime"] = pd.to_datetime(df["CloseTime"])
    df = df.sort_values("OpenTime").reset_index(drop=True)

    df["holding_time_sec"] = (df["CloseTime"] - df["OpenTime"]).dt.total_seconds()

    df["interval_sec"] = df["OpenTime"].diff().dt.total_seconds().fillna(0)


    scalping_trades = df[(df["holding_time_sec"] >= 2) & (df["holding_time_sec"] <= 300)]
    scalping_ratio = len(scalping_trades) / len(df)

    avg_holding_time = df["holding_time_sec"].mean()
    avg_interval = df["interval_sec"].mean()
    avg_profit = df["Profit"].mean()
    main_symbol_ratio = df["Symbol"].value_counts(normalize=True).iloc[0]

    score = 0
    score += scalping_ratio >= 0.4
    score += avg_holding_time <= 300
    score += avg_interval <= 60
    score += avg_profit <= 50
    score += main_symbol_ratio >= 0.8
    is_scalper = score >= 3

    print("===== Scalper Detection Report =====")
    print(f"Total trades: {len(df)}")
    print(f"Scalping ratio: {scalping_ratio:.2f}")
    print(f"Average holding time: {avg_holding_time:.1f} sec")
    print(f"Average interval between trades: {avg_interval:.1f} sec")
    print(f"Average profit per trade: ${avg_profit:.2f}")
    print(f"Main symbol concentration: {main_symbol_ratio:.2f}")
    print(f"\nResult: {'✅ Scalper' if is_scalper else '❌ Non-Scalper'} (score={score}/5)")

    return {
        "is_scalper": is_scalper,
        "score": score,
        "scalping_ratio": scalping_ratio,
        "avg_holding_time": avg_holding_time,
        "avg_interval": avg_interval,
        "avg_profit": avg_profit,
        "main_symbol_ratio": main_symbol_ratio
    }

result = detect_scalper("trades.csv")
