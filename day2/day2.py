
lines = []
with open('day2_input.txt','r') as part1:
    lines = [line.rstrip() for line in part1]

print(lines)

tokens = {
    "ro":1, "ry":2, "rg":3, "rb":4, "rv":5, "rr":6,
    "oy":1, "og":2, "ob":3, "ov":4, "or":5, "oo":6,
    "yg":1, "yb":2, "yv":3, "yr":4, "yo":5, "yy":6,
    "gb":1, "gv":2, "gr":3, "go":4, "gy":5, "gg":6,
    "bv":1, "br":2, "bo":3, "by":4, "bg":5, "bb":6,
    "vr":1, "vo":2, "vy":3, "vg":4, "vb":5, "vv":6,
}

def part1():
    distance = 0
    start = 'r'
    for line in lines:
        distance = 0
        distance += tokens['r'+line[0]]
        print("%s = %d"%(('r'+line[0]), (tokens['r'+line[0]])))
        for i in range(len(line)-1):
            two_letters = line[i:i+2]
            distance += tokens[two_letters]
            print("%s = %d"%(two_letters, tokens[two_letters]))

def part2(line):
    distance = 0
    start = 'r'
    distance = 0
    distance += tokens['r'+line[0]]
    print("%s = %d"%(('r'+line[0]), (tokens['r'+line[0]])))
    for i in range(len(line)-1):
        two_letters = line[i:i+2]
        distance += tokens[two_letters]
        #print("%s = %d"%(two_letters, tokens[two_letters]))
    return distance


def part2_1():
    data = {}
    for line in lines:        
        data['r'] = line.count('r')
        data['o'] = line.count('o')
        data['y'] = line.count('y')
        data['g'] = line.count('g')
        data['b'] = line.count('b')
        data['v'] = line.count('v')
    
    new_line = ""
    waypoints = ["r", "v", "b", "g", "y", "o"]
    for key in waypoints:
        new_line += str(key)*data[key]
    print("%s = %d"%(new_line, part2(new_line))) 
    
#part1()
#part2()
part2_1()

