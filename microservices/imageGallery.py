# This code was largely based on the example found on
# https://canvas.oregonstate.edu/courses/2061221/files/119919807?verifier=vjTCpERH2OSOBbwnKxV5zmPCTElCsbTPxbkhRVSN&wrap=1
# by Luis Flores for CS 361
# (c) 2024 Luis Flores
# all images by tanrica, sourced from pixabay with free use license
# https://pixabay.com/vectors/company-friends-a-meeting-turn-8830411/
import zmq 

# movie quote gen function here
def generate_image(gender):
    chosen_gender = str(gender).lower()
    gender_range= [{"gender":"male", "path":"/images/man.png"}, 
                   {"gender":"female","path":"/images/woman.png"}, 
                   {"gender":"nonbinary","path":"/images/nonbinary.png"}]
    for image in gender_range:
        if chosen_gender == image["gender"]:
            return image["path"]
    return "/images/man.png"
 # set up sockets and return report to client
def run_server():
    context = zmq.Context()
    socket = context.socket(zmq.REP)
# socket 5555 for user and 5558 for client/server for image gallery
    socket.bind("tcp://*:5558")
    while True:
        data = socket.recv_json()
        gender = data.get("gender")
        print(f"Received data from the client")
        image_path = generate_image(gender)
# Send string reply back to client program 
        socket.send_string(image_path)
#close the program 
    context.destroy()
if __name__ == "__main__":
    run_server()