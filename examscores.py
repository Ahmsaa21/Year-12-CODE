scores = [72,85,91,67,85,78,91,54,88,72,95,67,91,73,88,60,85]

current_highest = 0
for i in range (len(scores)):
    if current_highest - scores[i] < 0:
     current_highest = scores[i]
print(current_highest)
current_lowest = 100 
for i in range (len(scores)):
    if current_lowest - scores[i] > 0:
     current_lowest = scores[i]
print(current_lowest)
total = sum(scores) 
avg = total / len(scores)
print (avg)
sixty_count = 0
for i in range (len(scores)):
   if scores [i] < 60:
      sixty_count += 1
print(sixty_count)
sixty_and_seventynine_count = 0
for i in range (len(scores)):
   if scores [i] >= 60 and scores[i] <= 79:
      sixty_and_seventynine_count += 1
print(sixty_and_seventynine_count)
eighty_count = 0
for i in range (len(scores)):
   if scores [i] >= 80:
      eighty_count += 1
print(eighty_count)
avg_list = []
for i in range (len(scores)):
   if scores [i] >= 78:
      avg_list.append(scores[i])
print(avg_list)
