import xmlrpc.client

print("Requesting remote method...")

server = xmlrpc.client.ServerProxy("http://localhost:8000/")

response = server.greet("Ali")

print("Response from Server:", response)
