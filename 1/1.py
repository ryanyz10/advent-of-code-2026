import heapq

def run(most=True):
    input = open('input.txt', 'r')
    id_map = {}
    for line in input:
      id = line.strip()
      count = id_map.get(id, 0)
      id_map[id] = count + 1

    heap = []
    for id, count in id_map.items():
      heapq.heappush(heap, ((-1 if most else 1) * count, id))

    print(int(heapq.heappop(heap)[1]) * int(heapq.heappop(heap)[1]) * int(heapq.heappop(heap)[1]))

if __name__ == '__main__':
    run(most=False)
