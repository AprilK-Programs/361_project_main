# This code was largely based on the example found on
# https://canvas.oregonstate.edu/courses/2061221/files/119919807?verifier=vjTCpERH2OSOBbwnKxV5zmPCTElCsbTPxbkhRVSN&wrap=1
# by Luis Flores for CS 361
# (c) 2024 Luis Flores

import zmq 
import random

# quote source: https://tropedia.fandom.com/wiki/Zombie_Apocalypse/Quotes 
def generate_quote():
    quote_list = ['"When there\'s no more room in Hell, the dead will walk the earth."-Dawn of the Dead',
             '"You have nothing to lose except your brains" -Karl Marx',
             '"Dead people walking around in unhygenic" -Reaper Man',
             '"Out there! They\'re coming back to life! They\'re everywhere"-Zombie']
    chosen_quote = random.choice(quote_list)
    return chosen_quote

 # set up sockets and return report to client
def run_server():
    context = zmq.Context()
    socket = context.socket(zmq.REP)
# socket 5555 for user and 5557 for client/server for movie quote
    socket.bind("tcp://*:5557")
    while True:
        client_data = socket.recv_json()
        print(f"Received data from the client")
        if len(client_data) > 0:
            if client_data == 'Q':
                break
            quote = generate_quote()
# Send string reply back to client program 
            socket.send_string(quote)
#close the program 
    socket.close()
    context.destroy()
if __name__ == "__main__":
    run_server()