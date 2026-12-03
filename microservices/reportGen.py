# This code was largely based on the example found on
# https://canvas.oregonstate.edu/courses/2061221/files/119919807?verifier=vjTCpERH2OSOBbwnKxV5zmPCTElCsbTPxbkhRVSN&wrap=1
# by Luis Flores for CS 361
# (c) 2024 Luis Flores
import datetime
import zmq 

# create a mock report from input data 
def report_microservice(data):
    report = [
        "Inventory Summary:",
        f"Report Date/Time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "Current Inventory:",
        f"{'Item':<30} {'Count':>10} {'Cost':>10}",
        ("-"*60)
    ]
    total_food = 0
    total_other = 0
    food_cost = 0
    other_cost = 0
    for i in data.get("inventory",[]):
        name = i.get("name", "None") if isinstance(i,dict) else str(i)
        if name == "Food":
            food_cost += 50
            total_food+=1
        elif name and name!= "None":
            other_cost += 10
            total_other+=1
# work around to get $ next to amount instead of off to side
    str_food_cost = f"${food_cost:.2f}"
    str_other_cost = f"${other_cost:.2f}"
    total_item = total_food+total_other
# name with left aligned test and padding, cost and count right aligned 
    report.append(f" {"Food":<30} {total_food:>10} {str_food_cost:>10}")
    report.append(f" {"Other":<30} {total_other:>10} {str_other_cost:>10}")
    report.append(f"Total Items:{total_item}")
    return "\n".join(report)

 # set up sockets and return report to client
def run_server():
    context = zmq.Context()
    socket = context.socket(zmq.REP)
# socket 5555 for user and 5556 for client/server
    socket.bind("tcp://*:5556")
    try:
        while True:
            client_data = socket.recv_json()
            print(f"Received data from the client")
            report = report_microservice(client_data)
    # Send string reply back to client program 
            socket.send_string(report)
    except KeyboardInterrupt:
        print("Service manually ended")
    finally:
#close the program 
        socket.close()
        context.term()
if __name__ == "__main__":
    run_server()