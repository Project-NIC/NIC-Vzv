"""VZV: a match of Ketchup House on paper. How many cans can be brought home in 3 minutes.

Own coordinates: home is column 0 (A), the start is (0, 3), the opponent starts at (6, 3).
The robot's place is the middle of its front axle. Lengths in metres, times in seconds.
Not modelled: the robots blocking each other, errors of sight and of driving.
"""
import argparse, heapq, math, random, statistics
from multiprocessing import Pool

N, CELL = 7, 0.20
V, ACC = 0.44, 1.96            # top speed (130 rpm, 65 mm wheels), 0.2 g
HALF_TRACK = 0.088             # half the distance of the front wheels
SERVO = 0.30                   # rear wheel to 90 degrees, with a reserve
SETTLE = 0.20                  # finding the line after a turn
SLOW = 0.40                    # careful last centimetres to a can or to the home line
LIFT_SPEED = 0.020              # 2 mm a turn at 600 rpm
FIRST, SECOND = 0.0755, 0.1305 # the cans in the fork, ahead of the axle
DIRS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def drive(d):
    """Time of a straight drive from standstill to standstill."""
    d = abs(d)
    if d < V * V / ACC:
        return 2 * math.sqrt(d / ACC)
    return d / V + V / ACC


def turn(quarters):
    if quarters == 0:
        return 0.0
    return 2 * SERVO + SETTLE + drive(quarters * math.pi / 2 * HALF_TRACK)


def reach(start, blocked, no_turn):
    """Shortest times from a state (x, y, dir) to all states."""
    best = {start: 0.0}
    heap = [(0.0, start)]
    while heap:
        t, s = heapq.heappop(heap)
        if t > best[s]:
            continue
        x, y, d = s
        todo = []
        if (x, y) not in no_turn:
            for q in (1, 2, 3):
                todo.append((t + turn(min(q, 4 - q)), (x, y, (d + q) % 4)))
        for sign in (1, -1):
            dx, dy = DIRS[d]
            for k in range(1, N):
                nx, ny = x + sign * dx * k, y + sign * dy * k
                if not (0 <= nx < N and 0 <= ny < N) or (nx, ny) in blocked:
                    break
                todo.append((t + drive(k * CELL), (nx, ny, d)))
        for nt, ns in todo:
            if nt < best.get(ns, 1e9) - 1e-9:
                best[ns] = nt
                heapq.heappush(heap, (nt, ns))
    return best


class Robot:
    def __init__(self, lift, slower=1.0):
        self.lift, self.slower = lift / LIFT_SPEED, slower
        self.state, self.free_at = (0, 3, 0), 0.0
        self.home = {}                      # lane -> cans put there

    def no_turn(self):
        return {(1, y) for y, n in self.home.items() if n == 2}

    def picks(self, state, cans, home_blocked, second):
        """All cans that can be taken from a state: (time, can, state after)."""
        r = reach(state, cans | home_blocked, self.no_turn())
        lifts = self.lift * (2 if second else 1)
        for (cx, cy) in cans:
            found = None
            for d, (dx, dy) in enumerate(DIRS):
                p = (cx - dx, cy - dy, d)
                if p in r:
                    t = r[p] + drive(CELL - FIRST) + SLOW + lifts + drive(FIRST)
                    if found is None or t < found[0]:
                        found = (t, (cx, cy), (cx, cy, d))
            if found:
                yield found

    def to_home(self, state, cans, home_blocked, load):
        r = reach(state, cans | home_blocked, self.no_turn())
        ahead = (FIRST + SECOND) / 2 if load == 2 else FIRST
        back = 1 if load == 1 else 2        # two cans need more room to get free
        found = None
        for y in range(N):
            if self.home.get(y) or (1, y, 2) not in r or (back, y) in cans:
                continue
            t = r[(1, y, 2)] + drive(CELL - ahead) + SLOW + self.lift + drive(back * CELL - ahead)
            if found is None or t < found[0]:
                found = (t, y, (back, y, 2))
        return found

    def plan(self, cans, left):
        """The trip with the most cans a second that still ends in time."""
        hb = {(0, y) for y, n in self.home.items() if n}
        best = None
        for t1, c1, s1 in self.picks(self.state, cans, hb, False):
            rest = cans - {c1}
            h = self.to_home(s1, rest, hb, 1)
            if h and (t1 + h[0]) * self.slower <= left:
                rate = 1 / (t1 + h[0])
                if best is None or rate > best[0]:
                    best = (rate, t1 + h[0], [c1], h)
            for t2, c2, s2 in self.picks(s1, rest, hb, True):
                if best and 2 / (t1 + t2) <= best[0]:
                    continue
                h = self.to_home(s2, rest - {c2}, hb, 2)
                if h and (t1 + t2 + h[0]) * self.slower <= left:
                    rate = 2 / (t1 + t2 + h[0])
                    if best is None or rate > best[0]:
                        best = (rate, t1 + t2 + h[0], [c1, c2], h)
        return best


def match(args):
    seed, lift, slower, opponent = args    # the opponent: how much slower than ours, 0 = none
    rng = random.Random(seed)
    spots = [(x, y) for x in (2, 3, 4) for y in range(N) if (x, y) not in ((3, 2), (3, 4))]
    cans = {(3, 2), (3, 4)} | set(rng.sample(spots, 5))
    fixed, total, new = {(3, 2), (3, 4)}, 7, []
    robots = [Robot(lift, slower)] + ([Robot(0.065, opponent)] if opponent else [])
    done_at = 0.0
    while True:
        i = min(range(len(robots)), key=lambda k: robots[k].free_at)
        bot = robots[i]
        now = bot.free_at
        if now >= 180:
            break
        for item in [n for n in new if n[0] <= now]:
            new.remove(item)
            cans.add(item[1])
        see = {(6 - x, 6 - y) for x, y in cans} if i else set(cans)
        trip = bot.plan(see, 180 - now)
        if trip is None:
            later = [n[0] for n in new if n[0] > now]
            bot.free_at = min(later) if later else 180.0
            continue
        _, t, took, (_, lane, state) = trip
        for c in took:
            c = (6 - c[0], 6 - c[1]) if i else c
            cans.discard(c)
            if c not in fixed and total < 12:
                total += 1
                new.append((now + t * bot.slower / 2, c))
        bot.home[lane] = len(took)
        bot.state, bot.free_at = state, now + t * bot.slower
        if i == 0:
            done_at = bot.free_at
    mine = sum(robots[0].home.values())
    return mine, sum(robots[1].home.values()) if opponent else 0, done_at


def table(rows, n):
    """rows: (words for the first columns, lift, our times, opponent)."""
    with Pool() as pool:
        for words, lift, slow, opp in rows:
            ours, theirs, last = zip(*pool.map(match, [(s, lift, slow, opp) for s in range(n)]))
            print(f"| {words} | {statistics.mean(ours):.1f} | {min(ours)} |"
                  f" {statistics.mean(theirs):.1f} | {statistics.mean(last):.0f} |", flush=True)


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("-n", type=int, default=100)
    a.add_argument("--cheap", type=float, metavar="SPEED",
                   help="the cheap version: cans pushed, no servo, top speed in m/s")
    a = a.parse_args()
    n = a.n
    if a.cheap:
        V, SERVO = a.cheap, 0.0
        print("| speed, m/s | our times | our cans, mean | fewest | theirs, mean | our last, s |")
        print("|---|---|---|---|---|---|")
        table([(f"{V} | x {slow}", 0.0, slow, 0) for slow in (1.0, 1.5, 2.0)], n)
    else:
        print(f"a turn by 90 degrees {turn(1):.1f} s, two squares {drive(.4):.1f} s,"
              f" {n} matches each")
        print()
        print("| lift, mm | our times | opponent | our cans, mean | fewest | theirs, mean |"
              " our last, s |")
        print("|---|---|---|---|---|---|---|")
        names = {0: "none", 1: "as quick as ours at best", 2: "half as quick"}
        table([(f"{lift * 1000:.0f} | x {slow} | {names[opp]}", lift, slow, opp)
               for opp in (0, 1, 2) for lift in (0.065, 0.010) for slow in (1.0, 1.5)], n)
