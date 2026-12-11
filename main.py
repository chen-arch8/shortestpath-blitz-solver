import os
from heapq import heappop, heappush


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = next(name for name in os.listdir(input_dir) if name.endswith('.in'))
    with open(os.path.join(input_dir, name), 'rb') as f:
        values = iter(map(int, f.read().split()))
        n, m, q = next(values), next(values), next(values)
        graph = [[] for _ in range(n)]
        for _ in range(m):
            u, v, w = next(values), next(values), next(values)
            graph[u].append((v, w))
        groups = {}
        answers = ['-1'] * q
        for i in range(q):
            s, t = next(values), next(values)
            if s == t:
                answers[i] = '0'
            else:
                groups.setdefault(s, {}).setdefault(t, []).append(i)

    # Stamps make each source reuse the same distance storage.
    distances = [0] * n
    stamps = [0] * n
    for stamp, (source, targets) in enumerate(groups.items(), 1):
        distances[source] = 0
        stamps[source] = stamp
        heap = [(0, source)]
        remaining = len(targets)
        while heap:
            distance, u = heappop(heap)
            if distance != distances[u]:
                continue
            indices = targets.get(u)
            if indices is not None:
                result = str(distance)
                for i in indices:
                    answers[i] = result
                remaining -= 1
                if not remaining:
                    break
            for v, weight in graph[u]:
                candidate = distance + weight
                if stamps[v] != stamp or candidate < distances[v]:
                    stamps[v] = stamp
                    distances[v] = candidate
                    heappush(heap, (candidate, v))

    with open(os.path.join(output_dir, name[:-3] + '.out'), 'w') as f:
        f.write('\n'.join(answers) + '\n')


if __name__ == '__main__':
    main()
