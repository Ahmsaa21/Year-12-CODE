totalcost = 0
shopping_list = []
listlength = int(input('how many items are there in the list')) 
for i in range(listlength):
    item = input('Enter your items')
    shopping_list.append(item)
for y in range (listlength):
    pricequestion = int(input(f'Enter price of item {y+1}'))
    print(f'item{y+1} - {pricequestion}')
    totalcost += pricequestion
print(shopping_list)
print(f'£{totalcost}')