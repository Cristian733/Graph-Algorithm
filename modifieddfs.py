"""
This algorithm implements a modified Depth-First Search (DFS) that computes
the reachability cardinality from a source vertex (index 0) in a graph $G$ represented as an adjacency list.
The procedure is designed to verify if a directed graph is Strongly Connected. By executing the DFS on both
the original graph and its transpose ($G^T$), the algorithm confirms strong connectivity if, and only if, 
the number of visited vertices in both passes equals the total number of vertices
"""
def dfsvisita(g):
    u = 0
    pilha = [u]
    visitados = {u}
    while pilha != []:
        v=pilha.pop()
        try:
            for i in g[v]:
                if i not in visitados:
                    pilha.append(i)
                    visitados.add(i)
        except:
            continue
    nvisitados = len(visitados)
    return(nvisitados)