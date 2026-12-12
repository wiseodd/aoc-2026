import functools
import heapq
import re
from collections import defaultdict

DIRS = [(0, -1), (0, 1), (-1, 0), (1, 0)]
recs, graphs = {}, {}

for block in open("../../data/day12.txt").read().strip().split("\n\n\n"):
    name, rec, mun = block.split("\n\n")
    name = re.match(r'Room "(.)":', name.strip())[1]
    recs[name] = rec.splitlines()
    graphs[name] = {
        (x, y)
        for x, r in enumerate(mun.splitlines())
        for y, c in enumerate(r)
        if c != "#"
    }


def dijkstra(graph_fn, start):
    pq = []
    heapq.heappush(pq, (0, start))
    dists = {}

    while pq:
        dist, curr = heapq.heappop(pq)

        if curr not in dists:
            dists[curr] = dist

            for next, cost in graph_fn(curr):
                heapq.heappush(pq, (dist + cost, next))

    return dists


def allpair_dists(graph, doors):
    res = {}

    for start in doors:
        dists = dijkstra(graph, start)
        res[start] = [
            (end, dists[end]) for end in dists if end in doors and end != start
        ]

    return res


@functools.cache
def create_room(name, depth):
    rec_size = len(recs[name])

    if depth == 0:
        doors = {
            p
            for p in graphs[name]
            if p[0] == 0 or p[0] == rec_size - 1 or p[1] == 0 or p[1] == rec_size - 1
        }

        def graph_fn(p):
            ret = []

            for drow, dcol in DIRS:
                next_p = (p[0] + drow, p[1] + dcol)
                if next_p in graphs[name]:
                    ret.append((next_p, 1))

            return ret

        return allpair_dists(graph_fn, doors)

    room_size = rec_size**depth
    graph = defaultdict(list)

    for row in range(rec_size):
        for col in range(rec_size):
            offset = (row * room_size, col * room_size)
            subgraph = create_room(recs[name][row][col], depth - 1)

            for start in subgraph:
                for end, dist in subgraph[start]:
                    shifted_start = (start[0] + offset[0], start[1] + offset[1])
                    shifted_end = (end[0] + offset[0], end[1] + offset[1])
                    graph[shifted_start].append((shifted_end, dist))

    for p in graph:
        graph[p] += [
            ((p[0] + drow, p[1] + dcol), 1)
            for drow, dcol in DIRS
            if (p[0] + drow, p[1] + dcol) in graph
        ]

    edge = rec_size * room_size - 1
    doors = {p for p in graph if p[0] == 0 or p[0] == edge or p[1] == 0 or p[1] == edge}

    return allpair_dists(lambda p: graph[p], doors)


room = create_room("T", 9)
shortest = min(
    [
        dist
        for p in room
        for q, dist in room[p]
        if p[1] == 0 and q[1] == len(recs["T"]) ** 10 - 1
    ]
)
print(shortest)
