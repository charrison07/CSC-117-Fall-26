import random




Scenarios = [
    ["You have received an email from someone claiming that your bank account has been locked, what do you do?",
     "Click the link in the email to unlock your account immediately.",
     "Respond to the email with all of your bank info.",
     "Ignore the email and contact your bank directly using a verified phone number or website.",
     "C",
     "Always contact your bank directly to avoid phishing attacks."],
    ["You get a call from an unknown number calling about a prize you won, what do you do?",
     "Provide your personal information to claim the prize.",
     "Hang up and report the call to your local authorities.",
     "Hold a weirdly long conversation with the caller to talk about your day.",
     "B",
     "Always report suspicious calls to your local authorities."],
    ["You receive a friend request on social media from someone you don't know, what do you do?",
     "Accept the friend request to see who they are.",
     "Ignore the request and block the user.",
     "Send them a message asking for their personal information.",
     "B",
     "Always be cautious when accepting friend requests from unknown users."],
    ["You receive a message from a friend asking for your password to their social media account, what do you do?",
     "Share your password with your friend.",
     "Politely decline and explain that you cannot share your password.",
     "Give them your password but change it immediately after.",
     "B",
     "Never share your password with anyone, even if they are your friends."],
    ["You get a set of pop ups on your computer claiming that you have a virus, what do you do?",
     "Ignore the pop ups and run a trusted antivirus scan on your computer.",
     "Click on the pop ups to download the antivirus software .",
     "Restart your computer and hope the pop ups go away.",
     "A",
     "Always run a trusted antivirus scan to detect and remove malware."]


]






def main():
    session_results = []
    #Introduction Menu

    print()
    print ("===============================================================")
    print ("SECURITY COMPETENCY TEST")
    print ("===============================================================")
    #The name variable is used to store the users name to be used in a welcome message, and later parts of the program
    name = input("Enter your name: ")
    print(f"Welcome, {name}!")
    print("Ready to see if you're safe online? Let's get started!")
    #For the menu, I originally had a different line of code, but chatGPT helped simplify it with them following code
    #Here was the conversation
    #That's a good start! You're keeping it simple, which is exactly what we want. 
    #Using \n inside your input statement is perfectly fine instead of having multiple print() statements.
    #There are three things I'd add:
    #- A while True loop so the menu reappears after completing the test.
    #- A break statement to exit the loop when the user selects 2.
    #- An else statement to handle invalid selections.
    #You can keep almost all of your existing code:

    #Main menu
    while True:
        menu = input("Please select an option:\n1. Take the test\n2. Exit\n")

        if menu == "1":
            # Start the test
            #Listed here is the score variable, setting the score to 0 at the start of the program
            #Also listed is the failed variable, used to determine if the user fails the test
            score = 0
            failed = []
            #Used ChatGPT for random.shuffle, did not know how to shuffle the questions, so i asked and used the provided answer
            random.shuffle(Scenarios)
            for Scenario in Scenarios:
                print()
                print(Scenario[0])
                print("A.", Scenario[1])
                print("B.", Scenario[2])
                print("C.", Scenario[3])
                answer = input("Enter your answer (A, B, or C): ").upper()

                while answer not in ["A", "B", "C"]:
                    print("Invalid answer. Please try again.")
                    answer = input("Enter your answer (A, B, or C): ").upper()
                     
                     
                #Used ChatGPT to help clean this up, but used knowledge and
                #former assignments to append the list and score

                if answer == Scenario[4]:
                    print("Correct!")
                    score += 1
                else:
                    print("Incorrect!")
                    print("The correct answer was:", Scenario[4])
                    failed.append(Scenario[0])

                print(Scenario[5])
                print(f"Current score: {score}/{len(Scenarios)}")



            questions = len(Scenarios)
            percentage = (score / questions) * 100
            print("\n===== FINAL TEST RESULTS =====")
            print(f"Final score: {score}/{questions}")
            print(f"Percentage: {percentage}%")
            if percentage == 100:
                print("Excellent security awareness")
            elif percentage == 80:
                print("Good security awareness")
            elif percentage == 60:
                print("Average security awareness")
            else:
                print("Poor security awareness. Please review the failed scenarios:")
            session_results.append([score, questions, percentage])

        #For the menu, I used the code me and brendan used in the NFL Trivia AI project, 
        #so most of that code was written using ChatGPT. I pulled the end block of code used to compile the 
        #sessions total results for the user, which we used ChatGPT in that project to write.
        #Listed here is the link to that assignment, where alot of this final took inspiration from, but this is the only part directly copied
        #https://github.com/charrison07/project/blob/main/program.py
        # Exit the program
        elif menu == "2":
            print()
            print("====================================")
            print("       TOTAL SESSION RESULTS")
            print("====================================")

            total_correct = 0
            total_questions = 0

            for number, result in enumerate(session_results, start=1):
                score, questions, percentage = result

                print("Test", number, ":", score, "out of", questions,
                        "(" + str(round(percentage, 1)) + "%)")

                total_correct += score
                total_questions += questions

            print()
            print("Total Tests Played:", len(session_results))
            print("Total Correct Answers:", total_correct)
            print("Total Questions Answered:", total_questions)

            if total_questions > 0:
                overall_percentage = (total_correct / total_questions) * 100
                print("Overall Percentage:",
                    round(overall_percentage, 1), "%")
            else:
                print("Overall Percentage: N/A")

            print()
            print("Thanks for taking the security competency test!")
            break


        else:
            print("Invalid selection. Please try again.")
main()