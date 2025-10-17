{
"user_id": "u123",

"ultra_ratio": 0.12, // Ultra-short trading (e.g., ≤2s)
"scalper_ratio": 0.48, // Scalping (2s~5min)
"day_ratio": 0.30, // Day trading (5min~8h, no overnight)
"swing_ratio": 0.10, // Swing trading (>8h)

"ultra_detail": {
"ultra_0_1_ratio": 0.03, // Within 0.1s
"ultra_0_5_ratio": 0.04, // Within 0.5s
"ultra_1_0_ratio": 0.03, // Within 1.0s
"ultra_1_5_ratio": 0.015, // Within 1.5s
"ultra_2_0_ratio": 0.005 // Within 2.0s
},
"scalper_detail": {
"scalper_fast_ratio": 0.28, // 2s~1min
"scalper_slow_ratio": 0.20 // 1min~5min
},
"day_detail": {
"day_quick_ratio": 0.18, // 5min~30min
"day_classic_ratio": 0.12 // 30min~8h
},
"swing_detail": {
"swing_short_ratio": 0.08, // 8h~3d
"swing_long_ratio": 0.02 // >3d
},

"session_stats": {
"Au_open_trades": 28, // Trades opened during Sydney/Au session open
"EU_open_trades": 41, // Trades opened during Europe session open
"US_open_trades": 31, // Trades opened during US session open
"Fri_close_trades": 6, // Trades closed before Friday market close
"Mon_open_trades": 12 // Trades opened just after Monday market open
},

"order_type_stats": {
"pending_order_count": 33, // Number of pending orders
"market_order_count": 94, // Number of market orders
"pending_order_ratio": 0.26, // Ratio of pending orders to total
"market_order_ratio": 0.74 // Ratio of market orders to total
},

"instrument_stats": {
"XAU_trade_count": 60, // Number of gold trades
"XAG_trade_count": 18, // Number of silver trades
"XAU_profit": 342.8, // Gold profit
"XAG_profit": 62.3 // Silver profit
},

"lots_stats": {
"total_lots": 7.2, // Total lots traded
"avg_lots_per_trade": 0.12, // Average lots per trade
"max_lots": 0.5, // Largest single trade lots
"min_lots": 0.01, // Smallest single trade lots
"max_lots_1min": 3.2, // Max volume in any 1-min window
"max_lots_6min": 8.6, // Max volume in any 6-min window
"max_lots_10min": 12.4 // Max volume in any 10-min window
},

"profit_1w": 110.5, // Profit for past 1 week
"profit_1m": 420.8, // Profit for past 1 month
"profit_3m": 1098.3, // Profit for past 3 months
"profit_overall": 2254.2, // Overall profit

"max_duration": 70000, // Longest holding time (seconds)
"mean_duration": 1450, // Mean holding time
"min_duration": 0.08, // Shortest holding time
"median_duration": 45, // Median holding time
"std_duration": 1200, // Stddev of holding time
"ultra_avg_profit": 8.2, // Avg profit for ultra trades
"scalper_avg_profit": 15.8, // Avg profit for scalper trades
"day_avg_profit": 29.5, // Avg profit for day trades
"swing_avg_profit": 81.2, // Avg profit for swing trades

"ea_stats": {
"has_ea_trades": true, // Whether EA trades exist
"ea_trade_count": 42, // EA trades count
"manual_trade_count": 75, // Manual trades count
"ea_ratio": 0.36, // EA trade ratio
"ea_profit": 391.5, // EA total profit
"manual_profit": 845.2 // Manual total profit
}
}
