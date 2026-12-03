# This code was largely based on the example found on
# https://canvas.oregonstate.edu/courses/2061221/files/119919807?verifier=vjTCpERH2OSOBbwnKxV5zmPCTElCsbTPxbkhRVSN&wrap=1
# by Luis Flores for CS 361
# (c) 2024 Luis Flores

import zmq 
import random

# movie quote gen function here
def generate_event(start_gold, start_health, inventory):
    events = [{"script":"Oh no! You got overwhelmed and barely escaped. No loot gained.","effects":{"gold": 0, "health":-20, "item": None}},
              {"script":"Great! The zombies were no match for you and dropped some loot.","effects":{"gold": 50, "health":0, "item":"Food"}},
              {"script":"You got roughed up a bit but earned some loot.","effects":{"gold": 10, "health":-10, "item":"battery"}}]
    chosen_event = random.choice(events)

    new_gold = start_gold + chosen_event["effects"]["gold"]
    new_health = start_health + chosen_event["effects"]["health"]

    new_item = chosen_event["effects"]["item"]
    if new_item is not None:
        inventory.append(new_item)
    return {
        "script": chosen_event["script"],
        "gold": new_gold,
        "health": new_health,
        "inventory": inventory
    }

 # set up sockets and return report to client
def run_server():
    context = zmq.Context()
    socket = context.socket(zmq.REP)
# socket 5555 for user and 5559 for client/server for eventRandomizer
    socket.bind("tcp://*:5559")
    print("server listening on 5559")
    try:
        while True:
            client_data = socket.recv_json()
            print(f"Received data from the client")
            gold = client_data.get("gold",0)
            health = client_data.get("health",100)
            inventory = client_data.get("inventory",[])

            event = generate_event(gold, health, inventory)
    # Send string reply back to client program 
            socket.send_json(event)
    except KeyboardInterrupt:
        print("Server interrupted, shutting down")
    finally:
#close the program 
        socket.close()
        context.term()
if __name__ == "__main__":
    run_server()