def workshop_menu():
    option = 67
    while option != 6:
        try:
            option = int(input("What would you like to do? \n add present requests[1] \n view present requests[2] \n search present requests[3] \n update present status[4] \n generate statistics [5] \n exit [6] \n"))
        except:
            print("Dont do answers that are not numbers")
            option = int(input("What would you like to do? \n add present requests[1] \n view present requests[2] \n search present requests[3] \n update present status[4] \n generate statistics [5] \n exit [6] \n"))
        if option == 2:
            show_all_presents()
        if option == 1:
            add_requests()
        if option == 3:
            asdasd, sadasda = find_child() # those variables are only needed for syntax

def show_all_presents():
    counter = 0
    try:
        with open("presents.txt", "r") as file:
            print('=============================== \n      CHRISTMAS PRESENTS \n=============================== ')
            for line in file:          
                line = line.strip('\n')
                line = line.split(',')
                print(f"Child: {line[0]} \n Age: {line[1]} \n Present: {line[2]} \n Country: {line[3]} \n Status: {line[4]}")
                print('\n ------------------------------ \n')
    except:          
        print("The file is empty")
    pass

def add_requests():
    childname = input('what is child name ')
    childage = int(input('how old is child '))
    request_present = input('what does the child want')
    country = input('where is the child from')
    status = 'Requested'
    with open("presents.txt", "a") as f:
        f.write(f"\n{childname},{childage},{request_present},{country},{status}")
        print('present status Requested confirmed')
    pass

def find_child():
    name = input("What is the Child name you are looking for:")
    with open('presents.txt', 'r') as f:
        present_list = []
        request_list = []
        for line in f:
            child_record = line.strip('\n').split(',')
            if child_record[0].lower() == name.lower():
                present_list.append(child_record[2])
                request_list.append(child_record[4])
               
        if present_list:
            print("Presents found")
            for i in range(0, len(present_list)):
                print(f"{i+1}. {present_list[i]} - {request_list[i]}")
        else:
            print("There is no Child with that name in the list")
    return present_list, request_list
               
def present_status_updater():
    presentlist, requestlist, = find_child()
    answer = int(input("Which present would you like to choose\n"))
    print(f"Current status: {requestlist[answer-1]}")
    print(f"1. Requested \n2. Manufactured \n3. Ready for delivery")
    option = int(input("Select the new status"))
   
    #use method tell, seek - go to cursor position
   
    print("Status successfully updated")
               
present_status_updater()