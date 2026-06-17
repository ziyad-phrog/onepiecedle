from data import load_characters
import random

arcorder=["Romance Dawn", "Orange Town", "Syrup Village", "Baratie", "Loguetown", "Drum Island", "Alabasta", "Jaya", "Long Ring Long Land", "Water 7", "Thriller Bark", "Sabaody Archipelago", "Amazon Lily", "Impel Down", "Marineford", "Dressrosa", "Zou", "Whole Cake Island", "Wano"]

chars=load_characters("chars.json")
correct_char=random.choice(chars)
print("Guess randomly first")

while True:
    
    won=False
    guess=input()
    guess=guess.lower()
    for char in chars:

        if guess==char["name"].lower():

            if guess==correct_char["name"].lower():
                print("congrats u won")
                won=True
                break

            if char["crew"]==correct_char["crew"]:
                print("1.Crew=Correct")
            else:
                print("1.Crew=False")

            if char["devil_fruit"]==correct_char["devil_fruit"]:
                print("2.devil_fruit=Correct")
            else:
                print("2.devil_fruit=Wrong")

            
            if char["bounty"]==correct_char["bounty"]:
                print("3.bounty=Correct")
            else:
                if char["bounty"] < correct_char["bounty"]:
                    print("3.bounty=Go Higher")
                else:
                    print("3.bounty=Go Lower")
            
            matching_haki=[]
            if "armament" in char["haki"] and "armament" in correct_char["haki"]:
                matching_haki.append("armament")
            if "observation" in char["haki"] and "observation" in correct_char["haki"]:
                matching_haki.append("observation")
            if "conquerors" in char["haki"] and "conquerors" in correct_char["haki"]:
                matching_haki.append("conquerors")

            if len(matching_haki)==len(correct_char["haki"]) and len(char["haki"])==len(correct_char["haki"]):
                print("4.Haki=Correct")
            elif len(matching_haki) > 0:
                print("4.Haki= Partially Correct")
            else:
                print("4.Haki= False")
        

            if char["gender"]==correct_char["gender"]:
                print("5.Gender=Correct")
            else:
                print("5.Gender=Wrong")


            if char["height"]==correct_char["height"]:
                print("6.height=Correct")
            else:
                if char["height"] < correct_char["height"]:
                    print("6.Height= Go higher")
                else:
                    print("6.Height= Go lower ")

            if char["first_arc"]==correct_char["first_arc"]:
                print("7.First arc=Correct")
            else:
                if arcorder.index(char["first_arc"]) < arcorder.index(correct_char["first_arc"]):
                    print("7.First arc=Too Soon")
                else:
                    if arcorder.index(char["first_arc"]) > arcorder.index(correct_char["first_arc"]):
                        print("7.First arc=Too Late")

    if won:
        break






