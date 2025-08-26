import socket
import time

tab_string = "\t"
newline_string = "\n"

#get the current time

current_time = time.strftime("%H:%M:%S\t")
with open("log.txt", "a") as file:
        file.write("==================\n")
        file.write(current_time)

#Check if server is running.
def is_server_running(host="196.220.133.40", port=80):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(3)  # timeout in seconds

    try:
        s.connect((host, port))
        s.close()
        return True
    except (socket.timeout, ConnectionRefusedError, OSError):
        return False

#Send message to log file
if is_server_running("196.220.133.40", 80):
    with open("log.txt", "a") as file:
        file.write("Apache is running!\n")
else:
    with open("log.txt", "a") as file:
        file.write("Apache server is not running!\n")
