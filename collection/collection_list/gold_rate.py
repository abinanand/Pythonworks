gold_rates_1gm_22k = [11185, 11185, 11185, 11235, 11135, 11225, 11290]

max_rate = max(gold_rates_1gm_22k)
min_rate = min(gold_rates_1gm_22k)
sum_of_gold = sum(gold_rates_1gm_22k)
length = len(gold_rates_1gm_22k)
avg_rate = sum_of_gold/length

print(max_rate)
print(min_rate)
print(round(avg_rate,2))
print(sum_of_gold)
print(length)

heighest_diff = abs(gold_rates_1gm_22k[0]-gold_rates_1gm_22k[1])

for i in range (0,len(gold_rates_1gm_22k)-1):

    j = i+1

    curr_diff = gold_rates_1gm_22k[i] - gold_rates_1gm_22k[j]

    if curr_diff>heighest_diff:

        heighest_diff=curr_diff

print(heighest_diff)

