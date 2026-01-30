s = input()
sorted_value = sorted(s)
non_zero_index = 0

for i in range(len(sorted_value)):
    if sorted_value[i] != '0':
        non_zero_index = i
        break

if non_zero_index != 0:
    sorted_value[0],sorted_value[non_zero_index] = sorted_value[non_zero_index], sorted_value[0]

print(''.join(sorted_value))