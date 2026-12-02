"""Enumerate the game's outcomes using Python 3 and its standard library."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import re

html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")


def game_array(name):
    assignment = re.search(rf"\b{name}\s*=\s*(?=\[)", html)
    values, _ = json.JSONDecoder().raw_decode(html[assignment.end():])
    return values


dice = game_array("dice")
phases = game_array("phaseDice")
floors = game_array("floor")
caps = game_array("caps")


def totals(indices):
    return Counter(map(sum, product(*(dice[i] for i in indices))))


equipment = totals(phases[0] * 3)
tour = totals(phases[2] * 3)
accepted = Counter()
for a, b, out in product(*(dice[i] for i in phases[1])):
    if 2 * (a + b) >= 3 * out:
        accepted[a + b] += 1

tier_counts = Counter()
outcomes = Counter()
for gear, gear_count in equipment.items():
    tier = sum(gear >= floor for floor in floors)
    tier_counts[tier] += gear_count
    cap = caps[tier - 1]
    for rehearsal, rehearsal_count in accepted.items():
        for other, tour_count in tour.items():
            spend = gear + rehearsal + other
            weight = gear_count * rehearsal_count * tour_count
            ordinary = min(35 * spend // 100, cap)
            giving = min(45 * spend // 100, cap)
            outcomes["all"] += weight
            if giving > ordinary:
                outcomes["higher credit"] += weight

for tier in sorted(tier_counts):
    print(f"Tier {tier}: {tier_counts[tier] / sum(equipment.values()):.2%}")
print(f"First rehearsal passes: {sum(accepted.values()) / 216:.2%}")
print(f"Contributing increases credit: {outcomes['higher credit'] / outcomes['all']:.2%}")
