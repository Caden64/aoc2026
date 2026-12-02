file = open('input.txt','r')
program = list(file.read().strip())
roygbv = ["r", "o", "y", "g", "b", "v"]
roygbv_idx = 0
steps = 0
remaining = list(program)

while remaining:
    best_color = ""
    best_dist = -1
    for color in set(remaining):
        target = roygbv.index(color)
        dist = (target - roygbv_idx) % 6
        if dist == 0:
            dist = 6
        if dist > best_dist:
            best_dist = dist
            best_color = color
    remaining.remove(best_color)
    steps += best_dist
    roygbv_idx += best_dist

print(steps)