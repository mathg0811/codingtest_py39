from collections import deque

def solution(nodes, edges):
    # Build adjacency list
    ns = {n: set() for n in nodes}
    for a, b in edges:
        ns[a].add(b)
        ns[b].add(a)

    answer = [0, 0]

    # Process each connected component (tree)
    while ns:
        # BFS traversal starting from arbitrary node
        q = deque([ns.popitem()])
        oe = [0, 0]  # [even parity count, odd parity count]

        while q:
            k, v = q.popleft()
            # Node parity = (node_number + degree) % 2
            parity = (k + len(v)) & 1
            oe[parity] += 1

            # Add adjacent nodes to queue (exclude visited)
            q.extend([(nk, ns.pop(nk)) for nk in (v - {k}) if nk in ns])

        # Tree classification: exactly one parity type has count 1
        if oe[0] == 1:
            answer[0] += 1
        if oe[1] == 1:
            answer[1] += 1

    return answer