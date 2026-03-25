# q4_trivia.py

print("=============================")
print("GAMBIAN TRIVIA QUIZ")
print("=============================")

score = 0

q1 =input("Question 1: What is the Capital of the Gambia?")
if q1.lower() == "Banjul":
    print("correct!")
    score += 1
else:
    print("wrong! The answer is: Banjul")

    # Question 2
    q2 = input("Question 2: What river runs through The Gambia?")
    if q2.lower() == "Gambia" or q2.lower() == "Gambia River":
        print("correct!")
        score += 1
    else:
        print("Wrong! The answer is: Gambia")

        # Question 3
        q3 = input("Question 3: What currency does The Gambia use?")
        if q3.lower() == "dalasi":
            print("correct")
            score += 1
        else:
            print("Wrong! The answer is: Dalasi")

            # Results
            print("==============================")
            print("YOUR RESULTS")
            print("==============================")

            percentage = (score / 3) * 100
            print(f"Score: {score} / 3 ({percentage: 1f} %)")


