print("Hi im The HOST FAYSCIL")
Name = input("whats your name? ")

print("Okay got it so you are",Name)

while True:

    age = int(input("i need your age to know if you are eligible for this quiz "))

    if age >= 18:
        print("Dont lie")
    else:
        print("Sorry but thanks for being honest :)")
        exit()

    rusure = input("are you sure? ").lower()


    if rusure == "yes":
        print("Okay lets start it now")
        break
    elif rusure == "no":
        print("waw you liar")
        exit()
    else:
        print("dont try to be cheeky just yes or no now try again haha")

score = 0

question1 = input("is python a programimming language ").lower()

if question1 == "yes":
     print("Good at least you know this")
     score += 1
elif question1 == "no":
     print("wow ur dumb  moving on to the next question")
else:
     print("only yes/no no point for you on this one")

question2 = input("is HTML count as a programming language? ").lower()

if question2 == "yes":
   print("wrong!")
elif question2 == "no":
   print("correct!")
   score += 1
else:
   print("last warning only yes/no")

question3 = input("Can a Variable store Data? ").lower()

if question3 == "yes":
   print("Correct!")
   score += 1
elif question3 == "no":
   print("wrong!")
else:
  print("disqualified")
  exit()


question4 = input("can loops repeat code multiple times? ").lower()

if question4 == "yes":
   print("Correct!")
   score += 1
elif question4 == "no":
   print("wrong!")
else:
   print("disqualified")
   exit()

question5 = input("Can a function return value? ").lower()

if question5 == "yes":
   print("correct!")
   score += 1
elif question5 == "no":
   print("wrong")
else:
   print("disqualified")
   exit()

print("The quiz is over ")
print("Here are your results")
print(,score"points")
