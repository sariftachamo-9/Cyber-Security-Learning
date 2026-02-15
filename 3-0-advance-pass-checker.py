#what is needed for advance PassWD checker
#1.strength check and calulation 2.Rule base checker(rate based on number of characters) 3. taking space as password too  4.feedback system  5. repeatation check
#(((((OPtional))))6.random guesses/pattern information  7.entrophy(randomness for repeatation)(optional)
import re
password = input("Enter the Strong Password:")
strength =0
feedback=[]
total_strength = 7
x = len(password)

#its for the length check
if x < 8:
    print("->Weak but you can make stronger:")
elif x >= 8 and x < 12:
    print("->Good but preety mild password:")
    strength+=1
    print("Strength=",strength)
elif x >= 12 and x < 16:
    print("->Good Enough for strong:")
    strength+=1
    print("Strength=",strength)
#if x>16:
elif x >= 16:
    print("->Congrulation, Your password is more secure:")  
    strength+=1  
    print("Strength=",strength)




#if you conside space as the password
if "" in password:
    strength+=1
    print("Strength=>",strength)
else:
    feedback.append("Use at least one space too:")




#basic passwd strength checker
if re.search("[A-Z]",password):
    strength+=1
    print("Strength=>",strength)
else:
    feedback.append("Use at least one Upper character:")

if re.search("[a-z]",password):
    strength+=1
    print("Strength=>",strength)
else:
    feedback.append("Use at least one lower character:")

if re.search("\\d",password):
    strength+=1
    print("Strength=>",strength)
else:
    feedback.append("Use at least one numericals:")

if re.search("[!@#$%^&*()_+-=]",password):
    strength+=1
    print("Strength=>",strength)
else:
    feedback.append("Use at least one special character:")





#patttern recognization/repitation?-.eg aaa111,aaaaa,1212,2222,3333333333333,
#flag is raised to check the repeatation
# pattern_flag = False #indicates no any repetation right now

#what if there is a repeatation?
# if re.search("(.)\\1{2,}",password):
#     #(.)->any single char and \1{2,}->auta vanda badi xa ki check garxa
#     feedback.append("You have repeatation of data like 'aaa' and '111':\n Please do correct")
#     pattern_flag =True
# else:
#     strength+=1
   

  #(.)->any single char and \1{2,}->auta vanda badi xa ki check garxa

if not re.search("(.)\\1{2,}", password):
    strength += 1  # stronger if no repetition found
    print("strength",strength)
else:
    feedback.append("->Aviod Repeatation like 'aaa' or '111'")

if feedback:
    print("\n*****Weak Password*****\n ==>Sugestions")
    for f in feedback:
        print("=>",f)
else:
    print("Congrulation, You made your password preety strong,huh")





print("Strength=",strength)
#strength calculation
# print("\nNote:\nif your strength data is less than 0.5, your password is in danger:")
strength_score =float(strength/ total_strength)
if strength_score <0.4:
    print("Weak PW Bro:",strength_score)
elif strength_score < 0.7:
    print("Preety Impressive PW Bro:",strength_score)
else:
    print("Yuhuuuu, Gottie:",strength_score)


