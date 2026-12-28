import plotly.express as px
from die import Die

die_1  = Die()
die_2 = Die()

results = []
for roll_num in range(1000):
    result = die_1.roll() + die_2.roll()
    results.append(result)

frequencies = []
max_num = die_1.num_sides + die_2.num_sides
poss_num = range(2, max_num+1)
for value in poss_num:
    frequency = results.count(value)
    frequencies.append(frequency)


title = "Rolling of two D6 die for 1,000 times."
labels = {'x':'Result', 'y':'Frequency of result'}
fig = px.bar(x=poss_num, y=frequencies, title=title, labels=labels) 
fig.update_layout(xaxis_dtick = 1) 
# fig.show()  

# fig.show(renderer="browser")
fig.write_html("roll_dice.html")
# print(frequencies)    