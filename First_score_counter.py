def comparator(a,b,c="Ethan",d="Nate"):  # Random names in c and d for simple reminders on how assigned value sin defined functions work, don't really mean anything
    '''Function that returns the character/player with the highest score'''
    if a > b and a > b and a > d:
        return print(f"{Names["w"]} got {a} points") 
    elif b > a and b > c and b > d:
        return print(f"{Names["x"]} got {b} points")
    elif c > a and c > b and c > d:
        return print(f"{Names["y"]} got {c} points") 
    else:
        return print(f"{Names["z"]} got {d} points") 

Names = {"w":"", "x":"", "y":"", "z":""}

for key in Names:     # establishes names
    Names[key] = input("Please Enter your name: ")

Scores = {}

for i in range(4):    # establishes scores
    Scores[i] = float(input("Please enter your score: "))

Func_call = {}   # what gets actually inputed to the previously defined function

i=0     # for tracing the Scores dictionary
for key in Names:     # establishes names with their respective score
    Func_call[Names[key]] = Scores[i]
    i += 1

r = Func_call[Names["w"]],Func_call[Names["x"]], Func_call[Names["y"]], Func_call[Names["z"]]     # used for testing the tuple, can omit

comparator(Func_call[Names["w"]],Func_call[Names["x"]], Func_call[Names["y"]], Func_call[Names["z"]])      # Final call
