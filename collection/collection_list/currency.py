usd_inr_rates = [88.79,88.77,88.63,88.63,88.41,88.23,88.23]


total = sum(usd_inr_rates)
length = len(usd_inr_rates)
avg = total/len(usd_inr_rates)
max = max(usd_inr_rates)
min = min(usd_inr_rates)


print(max)
print(min)
print(round(avg,2))
print(length)

heighest_diff = abs(usd_inr_rates[0]-usd_inr_rates[1])

for i in range (0,len(usd_inr_rates)-1):

    j = i+1

    curr_diff = usd_inr_rates[i] - usd_inr_rates[j]

    if curr_diff>heighest_diff:

        heighest_diff=curr_diff

print(heighest_diff)







