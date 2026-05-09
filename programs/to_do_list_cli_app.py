tasks = list();
last_action = 0;
instructions = """--------------------------
Instructions:
--------------------------
1.Create Task
2.View Tasks
3.Delete Task
4.Exit
""";

RED = "\033[91m"
YELLOW = "\033[93m"
LIGHT_BLUE = "\033[94m"
GREEN = "\033[92m"
RESET = "\033[0m"

print("TODO APP");

while True:
    if(last_action in [1,2,3,4]):
        userInput = str(last_action);
    else:
        print(instructions);
        userInput = input(f"{LIGHT_BLUE}Enter a Number (1-4) {RESET}")
    
    if userInput == "" or userInput.isdigit() == False:
        print(f"{RED}Error: Please Enter a Number {RESET}\n");
        continue;
        
    userInput = int(userInput);

    if userInput not in [1, 2, 3, 4]:
        print(f"{RED}Error: Please Enter a Number between 1 and 4 {RESET}\n");
        continue;

    if userInput == 1 or last_action == 1:
        print(f"\n{LIGHT_BLUE}For Creating Task: ")
        print("-------------------")
        userTask = input(f"Enter a Task | {RESET}");

        if userTask == "":
            last_action = 1;
            print(f"{RED}Error: Please Enter a value {RESET}\n");
            continue;
        
        print(f"\n{GREEN}-------------------\nTask Added\n-------------------{RESET}\n");
        tasks.append(userTask);
        last_action = 0;
        continue;

    elif userInput == 2 or last_action == 2:
        if tasks == []:
            print(f"{YELLOW}-------------------\n No Tasks Found \n-------------------{RESET}");
            continue;
        else:
            print(f"{YELLOW}\n-------------------\nAll Tasks \n-------------------");
            for index, value in enumerate(tasks):
                print("Index", index + 1, "Value", value);
            print(f"{RESET}");
    elif userInput == 3 or last_action == 3:
        if tasks == []:
            print(f"{YELLOW}-------------------\n No Tasks Found \n-------------------{RESET}");
            continue;
        else:
            print(f"{YELLOW}\n-------------------\nDelete Tasks \n-------------------");
            
            for index, value in enumerate(tasks):
                print("Index", index + 1, "Value", value);
            
            print(f"{RESET}")

            userDeleteIndex = input(f"{LIGHT_BLUE}\nEnter Task Index to Delete | {RESET}");
            if userDeleteIndex == "":
                last_action = 3;
                print(f"{RED}Error: Please Enter a value {RESET}\n");
                continue;

            taskLen = len(tasks);
            userDeleteIndex = int(userDeleteIndex) - 1 if userDeleteIndex != 0 else userDeleteIndex;

            if userDeleteIndex >= taskLen or userDeleteIndex < 0:
                last_action = 3;
                print(f"{RED}Error: Invalid Index of Task {RESET}\n");
                continue;
            
            deletedTask = tasks[userDeleteIndex];
            tasks.pop(userDeleteIndex);
            print(f"{GREEN}\n-------------------\nTask Deleted - ", deletedTask ,"\n-------------------{RESET}\n");
            last_action = 0;
            continue;


    elif userInput == 4 or last_action == 4:
        print("Exiting...")
        break;