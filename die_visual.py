import plotly.express as px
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


title = "Rolling of D6 die for 1,000 times."
labels = {'x':'Result', 'y':'Frequency of result'}
fig = px.bar(x=poss_num, y=frequencies, title=title, labels=labels)  
# fig.show()  

fig.show(renderer="browser")
# print(frequencies)    