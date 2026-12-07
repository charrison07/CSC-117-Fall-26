import random


#Listed here is the score variable, setting the score to 0 at the start of the program
#Also listed is the failed variable, used to determine if the user fails the test



score = 0
failed = []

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
        pass
    elif menu == "2":
        # Exit the program
        print("Thanks for playing!")
        break
    else:
        print("Invalid selection. Please try again.")


