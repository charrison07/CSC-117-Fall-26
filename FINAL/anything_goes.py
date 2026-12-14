# FILE NAME - anything_goes.py
# Remember to cite any sources you used to help you complete this project!

# NAME: CJ Harrison
# DATE: 12/14/26
# BRIEF DESCRIPTION: Using a list of scenarios/questions, the user will answer each question and test their security awareness, and are graded out of 5 points.
 
#imports random
import random



#The scenarios list is used to store the questions, answers, and correct answer for the user to answer. 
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
    #a list that is appended during tests taken to keep track of score and results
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
    #The while loop here is used to keep the menu open until the user selects 2 to exit the program
    while True:
        menu = input("Please select an option:\n1. Take the test\n2. Exit\n")
        #This if statement is used to start the test if 1 is selected
        if menu == "1":
            # Start the test
            #Listed here is the score variable, setting the score to 0 at the start of the program
            #Also listed is the failed variable, used to determine if the user fails the test
            score = 0
            failed = []
            #Used ChatGPT for random.shuffle, did not know how to shuffle the questions, so i asked and used the provided answer
            #Random.shuffle is used to shuffle the questions in the scenarios list, so they are not in the same order each time the test is taken
            random.shuffle(Scenarios)
            for Scenario in Scenarios:
                print()
                print(Scenario[0])
                print("A.", Scenario[1])
                print("B.", Scenario[2])
                print("C.", Scenario[3])
                #Input to enter answer
                answer = input("Enter your answer (A, B, or C): ").upper()
                #While loop used to check if the answer is valid or invalid
                while answer not in ["A", "B", "C"]:
                    print("Invalid answer. Please try again.")
                    answer = input("Enter your answer (A, B, or C): ").upper()
                     
                     
                #Used ChatGPT to help clean this up, but used knowledge and
                #former assignments to append the list and score
                #conditional statements used to check if the answer entered is correct or incorrect, and then appends the list based on the answer
                if answer == Scenario[4]:
                    print("Correct!")
                    score += 1
                else:
                    print("Incorrect!")
                    print("The correct answer was:", Scenario[4])
                    failed.append(Scenario[0])

                print(Scenario[5])
                print(f"Current score: {score}/{len(Scenarios)}")



               # Calculates the total questions and percentage
            questions = len(Scenarios)
            percentage = (score / questions) * 100

            # Displays the final test results
            print("\n===== FINAL TEST RESULTS =====")
            print(f"Final score: {score}/{questions}")
            print(f"Percentage: {percentage}%")

            # Displays feedback based on the user's percentage
            if percentage == 100:
                print("Excellent security awareness")
            elif percentage == 80:
                print("Good security awareness")
            elif percentage == 60:
                print("Average security awareness")
            else:
                print("Poor security awareness. Please review the failed scenarios:")

            #Stores the test results in the session results list
            session_results.append([score, questions, percentage])

        #For the menu, I used the code me and brendan used in the NFL Trivia AI project, 
        #so most of that code was written using ChatGPT. I pulled the end block of code used to compile the 
        #sessions total results for the user, which we used ChatGPT in that project to write.
        #Listed here is the link to that assignment, where alot of this final took inspiration from, but this is the only part directly copied
        #https://github.com/charrison07/project/blob/main/program.py
        #Exit the program
        #This elif opens the results menu if 2 is selected
        elif menu == "2":
            print()
            print("====================================")
            print("       TOTAL SESSION RESULTS")
            print("====================================")
            #these variables set the total correct and total questions to 0, so they can be used to calculate the totals
            total_correct = 0
            total_questions = 0

            #the for loop here is used to bring together the session results, and total the score, questions, and percentage to = the result
            for number, result in enumerate(session_results, start=1):
                score, questions, percentage = result
            #prints out the results
                print("Test", number, ":", score, "out of", questions,
                        "(" + str(round(percentage, 1)) + "%)")

                total_correct += score
                total_questions += questions
            #prints the totals in the respective categories
            print()
            print("Total Tests Played:", len(session_results))
            print("Total Correct Answers:", total_correct)
            print("Total Questions Answered:", total_questions)
            #prints and calculates the overall perecentage between all tests and questions taken
            if total_questions > 0:
                overall_percentage = (total_correct / total_questions) * 100
                print("Overall Percentage:",
                    round(overall_percentage, 1), "%")
            else:
                print("Overall Percentage: N/A")
            #Prints a thank you message to the user for taking the test
            print()
            print("Thanks for taking the security competency test!")
            break


        else:
            print("Invalid selection. Please try again.")
#Calls the main function to start the program
main()












########################################
#          REFLECTION QUESTIONS
########################################

'''
Remember to cite any sources you used to help you complete this project.
You can do that here in this section or cite as comments throughout your code.

1. How did you choose the goal of your program?
I chose the goal because of my interest and want to move into a career of cybersecurity.
I thought it would be fun to make a program testing security awareness, especially because I have
been dealing with alot of security "illiterate" people while working at apple (And yes, it is very VERY frustrating).
Using knowledge from previous assignments and some AI use in the past as well, I was able to create the program
that i had a vision for

2. What part of this project challenged you the most? How did you work through that challenge?
I think the toughest part for me was figuring out how to re-implement test results by appending the lists,
as lists and functions have always been the most confusing for me. 
Blending code I made from past assignments and projects, along with some AI help (While still understanding what im doing)
I was able to push through that challenge.

3. If you had 10 more hours to improve or expand your program, what would you change? Why?
I probably would add some more questions, randomize them more, add some varitations and difficulty.
Another thing I wanted to implement but wouldve taken too much effort was adding in a timer to the test,
and also adding branching sub scenarios depending on answers people gave to give a mkore robust security
test to really get the full scope of the users security awareness. 
Maybe in the future i can recreate or add those features to the program.

Sources:
https://chatgpt.com/
Previous python projects (Lists, Functions, Conditionals, AI Project, etc.)
'''

