# python quiz game

questions=("How many elements are in the periodic table ?: ",
"Which animal lays the largest eggs ?: ",
"What is the most abundant gas in Earth's atmosphere ?: ",
"How many bones are in the human body ?: ",
"Which planet in the solar system is the hottest ?: ")

options=(("A. 116", "B. 117", "C. 118", "D. 119"),
("A. Whale", "B. Crocodile", "C. Elephant", "D. Ostrich"),
("A. Nitrogen", "B. Oxygen", "C. Carbon-Dioxide", "D. Hydrogen"),
("A. 206", "B. 207", "C. 208", "D. 209"),
("A. Mercury", "B. Venus", "C. Earth", "D. Mars"))

answer=("C","D","A","A","B")
gussses=[]
score=0
question_num=0

for question in questions:
    print("-------------------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess=input("enter (A,B,C,D): ").upper()
    gussses.append(guess)
    if guess==answer[question_num]:
        score+=1
        print("CORRECT!")
    else:
        print(f"{answer[question_num]} is correct anwer")
    question_num+=1 

print("-------------------------")
print("        RESULTS             ")
print("--------------------------")

print("answers: ",end="")
for answer in answer:
    print(answer,end=" ")
print()

print("gusess: ",end="")
for guess in gussses:
    print(guess,end=" ")
print()

score=int(score/len(questions)*100)
print(f"your score is: {score}%")

