#!/usr/bin/env python3
"""Quick Monte Carlo estimator for 82-game NBA team win distribution."""
import random

def simulate_season(ovr=95.0, defense=91.0, three_pt=88.0, clutch=90.0, oop_penalties=0, trials=1000):
    # Single-game win probability model illustrating why 94+ OVR teams still drop trap games
    base_p = 0.50 + (ovr - 80.0) * 0.022 + (defense - 85.0) * 0.008 + (three_pt - 82.0) * 0.004 + (clutch - 85.0) * 0.005
    base_p -= oop_penalties * 0.035
    p = max(0.15, min(0.985, base_p))
    wins = [sum(1 for _ in range(82) if random.random() < p) for _ in range(trials)]
    undefeated = sum(1 for w in wins if w == 82)
    return {
        "single_game_win_prob": round(p, 4),
        "avg_wins": round(sum(wins) / trials, 2),
        "best_wins": max(wins),
        "undefeated_82_0_pct": round((undefeated / trials) * 100, 2),
    }

if __name__ == "__main__":
    print("Balanced Superteam (95 OVR, 92 DEF, 0 OOP):", simulate_season(95, 92, 89, 92, 0))
    print("Glass Cannon (96 OVR, 76 DEF, 0 OOP):      ", simulate_season(96, 76, 92, 88, 0))
    print("Out-of-Position (95 OVR, 90 DEF, 2 OOP):   ", simulate_season(95, 90, 88, 90, 2))
