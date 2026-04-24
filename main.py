import random
from colorama import Fore,init

init()

def greet():
    greett=["Hello, Good Morning","Hi, Do you need a movie to watch"]
    return random.choice(greett)
def movies(genre):
    moevies={

"action":["Mad Max","John Wick","Avengers"],

"comedy":["Superbad","The Mask","Hangover"],

"romance":["La La Land","Notebook"],

"horror":["Conjuring","Insidious","IT"]

}
    if genre in moevies:
        return f"You should watch: {random.choice(moevies[genre])}"
    else:
        return "I don't have movie recommdation right now"
    
def chatbot_response(user_input):
    user_input=user_input.lower()
    if "hi" in user_input or "hello" in user_input:
        return greet()
    elif "action" in user_input:
        return movies("action")
    elif "comedy" in user_input:
        return movies("comedy")
    elif "romance" in user_input:
        return movies("romance")
    elif "horror" in user_input:
        return movies("horror")
    elif "bye" in user_input:
        return "Goodbye. Enjoy!"
    else:
        return "I didn't understand"
    
def run_chat():

    print(Fore.CYAN+"Movie Chat bot (type 'bye' to exit)\n")

    while True:
        user_input=input(Fore.YELLOW+"You: ")
        response=chatbot_response(user_input)
        print(Fore.GREEN+"Bot: ",response)
        if "bye" in user_input.lower():

            break

run_chat()

    
