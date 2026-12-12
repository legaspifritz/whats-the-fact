"""Simulate Fact duel games to see how much the Legendary decides the winner.
Both sides pick like the computer: the stat and call with the best odds against a random card."""
import json, random, sys
from bisect import bisect_left, bisect_right
D = json.load(open(sys.argv[1]))

def prep(deck):
    cards = D[deck]['cards']; ns = len(D[deck]['stats'])
    cols = [sorted(c[2 + i] for c in cards) for i in range(ns)]
    def odds(v, i, d):          # chance this value beats a random card on stat i
        lo, hi = bisect_left(cols[i], v), bisect_right(cols[i], v); n = len(cols[i]) - 1
        below, above, eq = lo, len(cols[i]) - hi, hi - lo - 1
        return ((below if d == 'hi' else above) + eq * .5) / n
    best = {}
    for k, c in enumerate(cards):
        best[k] = max(((odds(c[2 + i], i, d), i, d) for i in range(ns) for d in ('hi', 'lo')))[1:]
    return cards, best

def game(deck, rule, n=24, cap=400, maxr=0):
    cards, best = prep(deck)
    n = min(n, len(cards)); n -= n % 2
    ids = random.sample(range(len(cards)), n)
    piles = [ids[0::2], ids[1::2]]
    legend = random.choice(ids); holder0 = 0 if legend in piles[0] else 1
    charges = {'once': 1, 'twice': 2, 'none': 0}.get(rule, 10 ** 9)
    turn, pot, rounds, triggers = random.randint(0, 1), [], 0, 0
    while piles[0] and piles[1] and rounds < (maxr or cap):
        rounds += 1
        c = [piles[0][0], piles[1][0]]; i, d = best[c[turn]]
        a, b = cards[c[0]][2 + i], cards[c[1]][2 + i]
        res = -1 if a == b else (0 if (a > b) == (d == 'hi') else 1)
        auto = c[1 - turn] == legend and charges > 0
        if auto: res = 1 - turn; charges -= 1; triggers += 1
        piles[0].pop(0); piles[1].pop(0)
        if res < 0: pot += c; continue
        w, l = res, 1 - res
        if auto and rule == 'switch':        # the Legendary wins the round, then changes sides
            piles[w] += [c[l]] + pot; piles[l].append(legend)
        elif auto and rule == 'switchrand':  # changes sides, hidden somewhere in the other pile
            piles[w] += [c[l]] + pot; piles[l].insert(random.randint(0, len(piles[l])), legend)
        elif auto and rule == 'switchnt':    # changes sides, hidden in the other pile but never on top
            piles[w] += [c[l]] + pot; piles[l].insert(random.randint(1, len(piles[l])) if piles[l] else 0, legend)
        elif auto and rule == 'block':       # wins the round and the turn, but takes no card
            piles[w].append(c[w]); piles[l].append(c[l]); piles[l] += []
        else:
            piles[w] += [c[w], c[l]] + pot
        pot = []; turn = w
    n0, n1 = len(piles[0]), len(piles[1])
    win = -1 if n0 == n1 else (0 if n0 > n1 else 1)
    return win == holder0, win == -1, rounds, triggers

random.seed(1)
G = 5000
for n, maxr, label in [(24, 0, '24 cards, to the last card'), (16, 0, '16 cards, to the last card'), (24, 15, '24 cards, 15 rounds'), (40, 0, 'whole deck, to the last card')]:
    print('Player dealt the Legendary wins (fair = 50%):', label)
    for rule in ['current', 'switchrand', 'switchnt']:
        w = g = r = t = ties = 0
        for deck in D:
            for _ in range(G // len(D)):
                a, tie, rr, tt = game(deck, rule, n=n, maxr=maxr); w += a; g += 1; r += rr; t += tt; ties += tie
        print(f"  {rule:10s} {100 * w / g:5.1f}%   draws {100 * ties / g:4.1f}%   avg rounds {r / g:4.0f}   auto-wins/game {t / g:4.1f}")
