import socket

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
if is_server_running("196.220.133.40", 80):
    print("✅ Apache is running")
else:
    print("❌ Apache is NOT running")
