def display_menu():

    print('The vending machine ')
    print('[1A] , [Fanta] , [£2.45]')
    print('[1B] , [Coke]  , [£2.00]')
    print('[1C] , [bebsi] , [£2.67]' )
display_menu()

def get_drink_choice():
    choice = input('what drink do u want')
    if choice == '1A': 
        print('Selection made Fanta') 
        return 'Fanta'
    elif choice == '1B': 
        print('Selection made Coke') 
        return 'Coke'
    elif choice == '1C': 
        print('Selection made Pepsi')
def get_drink_price(choice):
    cost = 0
    if choice == '1A' :
        cost += 2.45 
    elif choice == '1B':
        cost += 2.00        
    elif choice == '1C':
        cost += 2.67
    return print('your total cost =',cost)

print(get_drink_price(get_drink_choice()))