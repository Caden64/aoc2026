input = open('input.txt', 'r')
input = input.readlines()
inputs = {}
for line in input:
    sorted_input = int(line.strip())
    if sorted_input not in inputs:
        inputs[sorted_input] = 0
    else:
        inputs[sorted_input] = inputs[sorted_input] + 1

print(inputs)
almost = dict(sorted(inputs.items(), key=lambda item: item[1], reverse=True))
print(almost)
things = list(almost.keys())[-3:]
print(things)
print(len(things))
print(things[0] * things[1] * things[2])

