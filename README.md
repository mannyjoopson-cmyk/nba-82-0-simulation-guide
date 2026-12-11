# NBA 82-0 Season & Clutch Simulation Guide

An open reference and lightweight Monte Carlo win-probability demo explaining the mechanics behind building an undefeated **82-0 NBA roster**, beating the **2015-16 73-9 Warriors** under a $15 salary cap, and calling final-minute playoff sets.

## Why 94+ OVR Teams Still Lose 2–4 Games

Across an 82-game NBA schedule, a single-game win probability of `95%` still produces an undefeated `82-0` run only `0.95^82 ≈ 1.49%` of the time. Even tiny leaks in **Defensive Resistance (DEF)**, **3-Point Spacing (3PT)**, **Clutch Execution**, or **Out-of-Position chemistry penalties** turn 82-0 dreams into 79-3 or 80-2 heartbreaks.

Run the included Monte Carlo toy script to compare balanced superteams vs. glass-cannon lineups:

```bash
python3 sim_odds.py
```

## 5 Core Roster-Building Rules

1. **Protect your DEF floor (90+ DEF):** Pair at least two elite rim protectors or two-way wings to suppress road shooting variance.
2. **Use the `6TH` Man slot as a zero-penalty superstar wild card:** Keep starters (`PG`, `SG`, `SF`, `PF`, `C`) in their natural positions and stash duplicate legends in `6TH`.
3. **Hold your single Reroll for late-round emergencies:** Avoid panic-rerolling a 90 OVR franchise in Round 1.
4. **Keep 3-point spacing above 86:** Two elite shooters prevent cold half-court stretches.
5. **Rearrange slots before pick #6 locks in:** Clean positional fit eliminates hidden drag across all 82 games.

## Play the Free Browser Simulators

Try these interactive NBA simulation modes (100% free in desktop/mobile browsers, zero sign-up) on **[HoopSimLab](https://hoopsimlab.com/)**:

- **[82-0 Game (Daily & Unlimited)](https://hoopsimlab.com/)** — Draft 6 NBA players from random teams (1 reroll), simulate 82 games, and climb Today's global leaderboard.
- **[73-9 Game ($15 Free-Pick Challenge)](https://hoopsimlab.com/73-9-game)** — Hand-pick any 5 NBA legends/stars within a $15 budget and face the 2015-16 Warriors in 4 Boss games.
- **[NBA Game Simulator (2D Live Play Caller)](https://hoopsimlab.com/nba-game-simulator)** — Coach the final minute of iconic NBA Finals games (2016 G7, 2013 G6, Dream 5 vs Boston) and call real plays live.
- **[Full 82-0 Strategy Guide](https://hoopsimlab.com/82-0-game-strategy)** — Complete breakdown of the 5 simulation metrics, 4 win tiers, and 4 common trap lineups.

## License

MIT License.
