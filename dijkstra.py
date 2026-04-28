import heapq
def dijkstra(graph, start):
dist = {node: float(&#39;inf&#39;) for node in graph}
dist[start] = 0
pq = [(0, start)]
while pq:
current_dist, node = heapq.heappop(pq)
for neighbor, weight in graph[node]:
distance = current_dist + weight
if distance &lt; dist[neighbor]:
dist[neighbor] = distance
heapq.heappush(pq, (distance, neighbor))
return dist
graph = {
&#39;A&#39;: [(&#39;B&#39;, 2), (&#39;C&#39;, 1)],
&#39;B&#39;: [(&#39;A&#39;, 2), (&#39;D&#39;, 4), (&#39;E&#39;, 2)],
&#39;C&#39;: [(&#39;A&#39;, 1), (&#39;F&#39;, 2)],
&#39;D&#39;: [(&#39;B&#39;, 4)],
&#39;E&#39;: [(&#39;B&#39;, 2), (&#39;F&#39;, 3)],
&#39;F&#39;: [(&#39;C&#39;, 2), (&#39;E&#39;, 3)]
}
start = &#39;A&#39;
result = dijkstra(graph, start)
print(&quot;Shortest distances from&quot;, start)
for node in result:
print(node, &quot;:&quot;, result[node])