# -*- coding: utf-8 -*-
"""
Graphify Minimal Prototype (Lab Verifier)

Pure standard library, deterministic. Reproduces the mechanism logic described in
docs/research/knowledge-graph/070-graphify.md section 5; it does not reproduce any
number measured by the upstream project.

1. Entity & relation storage with EXTRACTED / INFERRED / AMBIGUOUS confidence
2. Graph assembly & arc preservation
3. God-node detection & degree damping
4. Shortest path traversal with weakest-link confidence
5. Connected-component clustering (a stand-in for Leiden, NOT modularity-driven)

Run: python3 docs/research/knowledge-graph/assets/graphify_lab.py
"""

import collections
import json
import math

class GraphifyPrototype:
    def __init__(self):
        self.nodes = {}  # id -> {label, file_type, source_file}
        self.edges = collections.defaultdict(dict)  # u -> {v: {relation, confidence, confidence_score}}
        self.in_edges = collections.defaultdict(dict)
        self.god_nodes_threshold = 4

    def add_node(self, node_id, label, file_type='code', source_file=''):
        self.nodes[node_id] = {
            'id': node_id,
            'label': label,
            'file_type': file_type,
            'source_file': source_file
        }

    def add_edge(self, source, target, relation, confidence='EXTRACTED', confidence_score=1.0):
        if source not in self.nodes or target not in self.nodes:
            raise ValueError(f'Nodes {source} or {target} not found')
        edge_data = {
            'relation': relation,
            'confidence': confidence,
            'confidence_score': confidence_score
        }
        self.edges[source][target] = edge_data
        self.in_edges[target][source] = edge_data

    def detect_god_nodes(self):
        """God nodes: nodes whose degree exceeds the threshold"""
        degrees = {}
        for n in self.nodes:
            out_deg = len(self.edges.get(n, {}))
            in_deg = len(self.in_edges.get(n, {}))
            degrees[n] = out_deg + in_deg
        gods = {n: deg for n, deg in degrees.items() if deg >= self.god_nodes_threshold}
        return dict(sorted(gods.items(), key=lambda x: x[1], reverse=True))

    def find_path(self, start, target, suppress_gods=False):
        """BFS shortest path with weakest-link confidence aggregation"""
        if start not in self.nodes or target not in self.nodes:
            return None
        if start == target:
            return {'path': [start], 'hops': 0, 'confidence': 1.0, 'weakest_hop': None}

        gods = set(self.detect_god_nodes().keys()) if suppress_gods else set()

        queue = collections.deque([(start, [start], 1.0, None)])
        visited = {start}

        while queue:
            curr, path, min_conf, weakest_edge = queue.popleft()
            for nxt, edata in self.edges.get(curr, {}).items():
                if suppress_gods and nxt in gods and nxt != target and nxt != start:
                    continue
                score = edata['confidence_score']
                new_min = min(min_conf, score)
                new_weakest = edata if (weakest_edge is None or score < weakest_edge['confidence_score']) else weakest_edge
                if nxt == target:
                    return {
                        'path': path + [nxt],
                        'hops': len(path),
                        'confidence': new_min,
                        'weakest_hop': new_weakest
                    }
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append((nxt, path + [nxt], new_min, new_weakest))
        return None

    def cluster_communities(self):
        """Connected components over the undirected edge set (stand-in for Leiden; no modularity optimisation)"""
        communities = {}
        visited = set()
        cid = 0
        for n in self.nodes:
            if n not in visited:
                comp = []
                q = [n]
                visited.add(n)
                while q:
                    cur = q.pop()
                    comp.append(cur)
                    nbrs = set(self.edges.get(cur, {}).keys()) | set(self.in_edges.get(cur, {}).keys())
                    for nbr in sorted(nbrs):
                        if nbr not in visited:
                            visited.add(nbr)
                            q.append(nbr)
                communities[cid] = comp
                cid += 1
        return communities

def run_selftest():
    print('=== RUNNING SELFTEST ===')
    g = GraphifyPrototype()
    g.add_node('FastAPI', 'FastAPI', 'code', 'main.py')
    g.add_node('DefaultPlaceholder', 'DefaultPlaceholder', 'code', 'params.py')
    g.add_node('get_request_handler', 'get_request_handler()', 'code', 'utils.py')
    g.add_node('ModelField', 'ModelField', 'code', 'fields.py')
    g.add_node('Config', 'Config', 'code', 'config.py')
    g.add_node('APIRouter', 'APIRouter', 'code', 'routing.py')

    g.add_edge('FastAPI', 'DefaultPlaceholder', 'uses', 'INFERRED', 0.85)
    g.add_edge('DefaultPlaceholder', 'get_request_handler', 'references', 'EXTRACTED', 1.0)
    g.add_edge('get_request_handler', 'ModelField', 'references', 'EXTRACTED', 1.0)
    g.add_edge('FastAPI', 'Config', 'reads', 'EXTRACTED', 1.0)
    g.add_edge('APIRouter', 'Config', 'reads', 'EXTRACTED', 1.0)
    g.add_edge('DefaultPlaceholder', 'Config', 'reads', 'EXTRACTED', 1.0)
    g.add_edge('ModelField', 'Config', 'reads', 'EXTRACTED', 1.0)

    gods = g.detect_god_nodes()
    assert 'Config' in gods, f'Expected Config in god nodes, got {gods}'
    print('[PASS] God node detected:', gods)

    res = g.find_path('FastAPI', 'ModelField')
    assert res is not None
    assert res['path'] == ['FastAPI', 'DefaultPlaceholder', 'get_request_handler', 'ModelField']
    assert res['hops'] == 3
    assert res['confidence'] == 0.85
    assert res['weakest_hop']['relation'] == 'uses'
    print('[PASS] Path resolution verified:', res['path'], 'Weakest hop confidence:', res['confidence'])

    comms = g.cluster_communities()
    assert len(comms) >= 1
    print('[PASS] Community clustering verified:', comms)
    print('=== SELFTEST COMPLETED SUCCESSFULLY ===')

def run_destructive_experiments():
    print('\n=== RUNNING DESTRUCTIVE EXPERIMENTS ===')
    g = GraphifyPrototype()
    g.add_node('A', 'ClientModule', 'code', 'a.py')
    g.add_node('B', 'MiddleService', 'code', 'b.py')
    g.add_node('C', 'DatabaseRepo', 'code', 'c.py')
    g.add_node('GlobalHub', 'GlobalHub', 'code', 'hub.py')
    g.add_node('D', 'AnalyticsModule', 'code', 'd.py')

    g.add_edge('A', 'B', 'calls', 'EXTRACTED', 1.0)
    g.add_edge('B', 'C', 'calls', 'INFERRED', 0.75)
    g.add_edge('A', 'GlobalHub', 'uses', 'EXTRACTED', 1.0)
    g.add_edge('B', 'GlobalHub', 'uses', 'EXTRACTED', 1.0)
    g.add_edge('C', 'GlobalHub', 'uses', 'EXTRACTED', 1.0)
    g.add_edge('GlobalHub', 'D', 'notifies', 'EXTRACTED', 1.0)

    # Exp 1: Weakest-link confidence degradation
    p1 = g.find_path('A', 'C')
    print('[Exp 1 - Weakest-Link Provenance]: Path A->B->C confidence =', p1['confidence'], 'Weakest link relation =', p1['weakest_hop']['relation'])

    # Exp 2: God Node Short-Circuiting (Hub Damping ablation)
    p_with_hub = g.find_path('A', 'D', suppress_gods=False)
    p_suppressed = g.find_path('A', 'D', suppress_gods=True)
    print('[Exp 2 - God Node Damping]: Unsuppressed Path =', p_with_hub['path'], '| Suppressed Path =', p_suppressed)

    # Exp 3: Noise Injection (Ambiguous resolution drop)
    g.add_edge('A', 'C', 'speculative_call', 'AMBIGUOUS', 0.55)
    p_noisy = g.find_path('A', 'C')
    print('[Exp 3 - Speculative Shortcut]: Direct Path =', p_noisy['path'], 'Confidence =', p_noisy['confidence'])

if __name__ == '__main__':
    run_selftest()
    run_destructive_experiments()
