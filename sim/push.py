"""NIC-VZV, the cheapest version: a match of a robot that only pushes and looks for nothing.

It drives a fixed list of loops: out along one row, back along another, home. What stands there
ends in its pocket. The field, the cans and the opponent are those of sim.py. A turn is counted as
if it stopped and turned on the spot; around the inner wheel it goes on driving and is quicker.
Not modelled: the robots blocking each other, a can that falls over or stays on a step.
"""
import argparse
import math
import statistics
from multiprocessing import Pool

import sim

V = 0.40                       # m/s, held by the program; what the motors give is in calc/push.py
REACH = 0.0775                 # the middle of a can at the rod, ahead of the axle
IN_TURN, STRAIGHT = 3, 5       # cans the pocket keeps in a turn and on a straight way
LOOPS = ((3, 4), (1, 2), (5, 6), (0, 1), (2, 3), (4, 5), (1, 0))   # out, back; each home row once


def drive(d):
    return 2 * math.sqrt(d / sim.ACC) if d < V * V / sim.ACC else d / V + V / sim.ACC


TURN = sim.SETTLE + drive(math.pi / 2 * sim.HALF_TRACK)


class Pusher:
    def __init__(self, slower=1.0, looks=False):
        self.slower, self.looks = slower, looks    # looks: it would know which rows are empty
        self.state, self.free_at, self.home, self.todo = (0, 3, 0), 0.0, {}, list(LOOPS)

    def plan(self, cans, left):
        """The next loop: (0, its time, the cans it brings, (0, home row, state after))."""
        while self.todo:
            out, back = self.todo[0]
            took = [c for c in cans if c[1] == out] + [c for c in cans if c == (4, back)]
            took = took[:IN_TURN] + [c for c in cans if c[1] == back and c[0] < 4]
            if not took and self.looks:
                self.todo.pop(0)
                continue
            x, y, heading = self.state
            t = drive((4 - x) * sim.CELL)                               # out along the row
            if heading:                                                 # from home: to that row
                t += 2 * TURN + (drive(abs(out - y) * sim.CELL) if out != y else 0)
            t += TURN + drive(abs(back - out) * sim.CELL) + TURN        # over to the way back
            t += drive(4 * sim.CELL - REACH) + sim.SLOW                 # home
            t += drive(sim.CELL - REACH)                                # back, away from the cans
            if t * self.slower > left:
                return None
            self.todo.pop(0)
            return 0, t, took[:STRAIGHT], (0, back, (1, back, 2))
        return None


def match(args):
    seed, slower, looks, opponent = args
    other = [sim.Robot(0.010, opponent)] if opponent else []      # VZV, its lift 10 mm high
    return sim.play(seed, [Pusher(slower, looks)] + other)


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("-n", type=int, default=100)
    n = a.parse_args().n
    bot, total = Pusher(), 0.0
    for _ in LOOPS:
        _, t, _, (_, _, bot.state) = bot.plan((), 999)
        total += t
    print(f"a turn by 90 degrees {TURN:.1f} s, four squares {drive(.8):.1f} s,"
          f" all seven loops {total:.0f} s; {n} matches each")
    print()
    print("| knows the empty rows | our times | opponent | our cans, mean | fewest | theirs, mean |"
          " our last, s |")
    print("|---|---|---|---|---|---|---|")
    with Pool() as pool:
        for looks in (False, True):
            for opponent in (0, 1, 2):
                for slower in (1.0, 1.5):
                    rows = [(s, slower, looks, opponent) for s in range(n)]
                    ours, theirs, last = zip(*pool.map(match, rows))
                    print(f"| {'yes' if looks else 'no'} | x {slower} |"
                          f" {('none', 'VZV', 'VZV, half as quick')[opponent]} |"
                          f" {statistics.mean(ours):.1f} | {min(ours)} |"
                          f" {statistics.mean(theirs):.1f} | {statistics.mean(last):.0f} |")
