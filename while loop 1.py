#PART 1 : create todays list of chores
chores = ["Make your bed", "Feed the pet", "Take out the trash", "wash the dishes"]
#PART 2: store the original number of chores before starting
original_count = len(chores)
#PART 3: print hoe many chores are on the list today
print("you have", original_count, "chores to finish today!")
#PART 4 : Keep a counter for how many chores have been completed
completed_count = 0
#PART 5: repeat while there are still chores left on the list
while len(chores) > 0:
    #PART 6 : Show the next chore and ask if it has been completed 
    next_chore = chores[0]
    answer= input("have you finished :" "+ next_chore +" "? (yes/no) :")
    #PART 7: only remove the chore from the list once it is marked done
    if answer == "yes":
        chores.pop(0)
        completed_count = completed_count +1
        print("great job! chore completed.")
    else:
        print("okay, finish it and check again!")
    #PART 8: Print how many chores reman after each check
    print("chores remaining:", len (chores))
    print("")
#PART 9: This only prints once the list is completely empty
print("===== ALL CHORES COMPLETE! =====")
print("Great work finish your entire checklist today!")
#PART 10: A safe look at what an infinite loop would look like
print("")
print("now lets safelt peek at an infinite loop...")
test_value = 0
safety_counter = 0
while test_value <= 0:
    print("this condition never changes, so this ould run forever!")
    safety_counter += 1
    if safety_counter== 3:
        print("stopping here on purpose - a real infinte loop never stops on its own!")
        break
#PAT 11: print the finial chore checklist summary
print("")
print("===== CHORE CHECKLIST SUMMARY =====")
print("Chores assigned today:",  original_count)
print("chores completed:", completed_count)    
print("Chores remaining:", len (chores))
print("==========================================")