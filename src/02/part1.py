file = open('input.txt','r')
input = list(file.read().strip())
roygbv = ["r", "o", "y", "g", "b", "v"]
input_idx = 0
roygbv_idx = 0
steps = 0

while input_idx < len(input):
    target = roygbv.index(input[input_idx])
    dist = (target - roygbv_idx) % 6
    if dist == 0:
        dist = 6
    steps += dist
    roygbv_idx += dist
    input_idx += 1

print(steps)