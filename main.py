import socket



def start_my_server():
    try:

#start
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.bind(('127.0.0.1',1488))
        #server = socket.create_server(('127.0.0.1',1500))
        server.listen(5)
        while True:
            print("Working...")

#waiting
            client, address = server.accept()

#request processing
            data = client.recv(1024).decode('utf-8')
            content = load_page_from_get_request(data)

#answer
            client.send(content)

#leave
            client.shutdown(socket.SHUT_WR)

#close server
    except KeyboardInterrupt:
        server.close()
        print("Shutdown this sh*t...")



def load_page_from_get_request(request_data):

#all_pages
    HDRS = "HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=uft-8\r\n\r\n"
    HDRS_404 = "HTTP/1.1 404 OK\r\nContent-Type: text/html; charset=uft-8\r\n\r\n"
    path = request_data.split(" ")[1]
    try:

#pages
        with open("views"+path, 'rb') as file:
            response = file.read()
        return HDRS.encode('utf-8') + response
    
#404 error
    except FileNotFoundError:
        return (HDRS_404 + "Sorry, buddy! No page...").encode('utf-8')

#server start
if __name__ == "__main__":
    start_my_server()