"""Çevrimdışı Bilgisayar Ağları deneyleri (Python 3.10+)."""
from __future__ import annotations

import argparse
import ipaddress
import math
from heapq import heappop, heappush

DEFAULT_ROUTES = ("10.0.0.0/8=A", "10.1.0.0/16=B", "10.1.2.0/24=C", "0.0.0.0/0=dış")
DEFAULT_EDGES = (("A", "B", 2), ("A", "C", 5), ("B", "C", 1), ("B", "D", 7), ("C", "D", 2))


def delay_ms(packet_bytes, mbps, propagation_ms):
    """Return transmission, propagation, total (ms), and bottleneck (Mb/s)."""
    if packet_bytes <= 0 or not mbps or len(mbps) != len(propagation_ms):
        raise ValueError("Paket pozitif olmalı; her hat için hız ve yayılma gecikmesi girin.")
    if any(not math.isfinite(v) or v <= 0 for v in mbps):
        raise ValueError("Hat hızları pozitif ve sonlu olmalı.")
    if any(not math.isfinite(v) or v < 0 for v in propagation_ms):
        raise ValueError("Yayılma gecikmeleri negatif olmayan sonlu sayılar olmalı.")
    transmission = sum(packet_bytes * 8 / (rate * 1000) for rate in mbps)
    propagation = sum(propagation_ms)
    return transmission, propagation, transmission + propagation, min(mbps)


def longest_prefix(destination, entries):
    """Return (canonical IPv4 prefix, next hop), or None when unmatched."""
    address = ipaddress.IPv4Address(destination)
    parsed = {}
    for entry in entries:
        prefix, sep, hop = entry.partition("=")
        if not sep or not hop.strip():
            raise ValueError("Girdi biçimi: 10.1.0.0/16=B")
        net = ipaddress.IPv4Network(prefix)
        if net in parsed:
            raise ValueError(f"Aynı önek iki kez verildi: {net}")
        parsed[net] = hop.strip()
    hits = [net for net in parsed if address in net]
    if not hits:
        return None
    matched = max(hits, key=lambda net: net.prefixlen)
    return str(matched), parsed[matched]


def shortest_path(start, goal, edges, nodes=("A", "B", "C", "D")):
    """Undirected Dijkstra; return (cost, path) or None for an unreachable goal."""
    graph = {node: [] for node in nodes}
    if start not in graph or goal not in graph:
        raise ValueError("Başlangıç ve hedef topolojide bulunmalı.")
    for left, right, cost in edges:
        if left not in graph or right not in graph or not math.isfinite(cost) or cost < 0:
            raise ValueError("Geçersiz kenar veya maliyet.")
        graph[left].append((right, cost))
        graph[right].append((left, cost))
    best, parent, queue = {start: 0}, {}, [(0, start)]
    while queue:
        distance, node = heappop(queue)
        if distance != best[node]:
            continue
        if node == goal:
            path = [node]
            while path[-1] != start:
                path.append(parent[path[-1]])
            return distance, list(reversed(path))
        for neighbor, weight in sorted(graph[node]):
            candidate = distance + weight
            if candidate < best.get(neighbor, math.inf):
                best[neighbor], parent[neighbor] = candidate, node
                heappush(queue, (candidate, neighbor))
    return None


def cli():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="lab", required=True)
    delay = subs.add_parser("gecikme", help="Tek paketin store-and-forward gecikmesi")
    delay.add_argument("--bayt", type=int, default=1500)
    delay.add_argument("--mbps", nargs="+", type=float, default=[10, 2])
    delay.add_argument("--yayilma-ms", nargs="+", type=float, default=[1, 4])
    forwarding = subs.add_parser("iletim", help="En uzun IPv4 önek eşleşmesi")
    forwarding.add_argument("hedef")
    forwarding.add_argument("--girdi", action="append", metavar="ÖNEK=ÇIKIŞ")
    routing = subs.add_parser("rota", help="Örnek graf üzerinde Dijkstra")
    routing.add_argument("--baslangic", choices="ABCD", default="A")
    routing.add_argument("--hedef", choices="ABCD", default="D")
    routing.add_argument("--bc", type=int, default=1, help="B–C bağlantı maliyeti")
    routing.add_argument("--kes", action="append", choices=["AB", "AC", "BC", "BD", "CD"], default=[])
    args = parser.parse_args()
    try:
        if args.lab == "gecikme":
            tx, prop, total, rate = delay_ms(args.bayt, args.mbps, args.yayilma_ms)
            print(f"İletim: {tx:.3f} ms | Yayılma: {prop:.3f} ms | Toplam: {total:.3f} ms | Darboğaz: {rate:g} Mb/s")
        elif args.lab == "iletim":
            result = longest_prefix(args.hedef, args.girdi or DEFAULT_ROUTES)
            print(f"{args.hedef}: {result[0]} -> {result[1]}" if result else f"{args.hedef}: eşleşen rota yok")
        else:
            if args.bc < 0:
                raise ValueError("Kenar maliyeti negatif olamaz.")
            edges = [(a, b, args.bc if a + b == "BC" else cost)
                     for a, b, cost in DEFAULT_EDGES if a + b not in args.kes]
            result = shortest_path(args.baslangic, args.hedef, edges)
            print(f"{' -> '.join(result[1])} | Maliyet: {result[0]}" if result else "Hedefe yol yok.")
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    cli()
