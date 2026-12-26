from die import Die

die  = Die()

results = []
for roll_num in range(1000):
    result = die.roll()
    results.append(result)

frequencies = []
poss_num = range(1, die.num_sides+1)
for value in poss_num:
    frequency = results.count(value)
    frequencies.append(frequency)

print(frequencies)    