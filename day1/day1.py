
from queue import PriorityQueue

lines = []
with open('day1_input.txt','r') as part1:
    lines = [line.rstrip() for line in part1]

print(lines)
ids = {}
for number in lines:
    
    if number not in ids.keys():
        ids[number] = 1
    else:
        ids[number] = ids[number] + 1
print(ids)

q = PriorityQueue()
q1 = PriorityQueue()
for key, value in ids.items():
    q.put((-1 * value, key))
    q1.put((value, key ))

count = 0
result = 1
while q:     
    result *= int(q.get()[1])
    count+=1
    if (count > 2):
        break

count = 0
result1 = 1
while q1:     
    result1 *= int(q1.get()[1])
    count+=1
    if (count > 2):
        break

print(result)
print(result1)