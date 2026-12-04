import zmq

context = zmq.Context()
socket = context.socket(zmq.REQ)

socket.connect("tcp://127.0.0.1:5555")

# REMOVE THE QUOTES BOTH BEFORE AND AFTER A SINGLE REQUEST TO TEST IT,
# REPLACE THE QUOTES AFTERWARDS

# ADD TICKET TEST
"""
request = {
        "action": "add",
        "item_id": "ticket_5",
        "keywords": ["printer", "nonfunctional"]
}
"""

# SEARCH KEYWORD TEST
"""
request = {
        "action": "search",        
        "keyword": "printer"
}
"""

# EDIT KEYWORD "add_keyword" TEST
"""
request = {
        "action": "edit",
        "operation": "add_keyword",
        "item_id": "ticket_5",
        "keywords": "jam"
}
"""

# EDIT KEYWORD "remove_keyword" TEST
"""
request = {
        "action": "edit",
        "operation": "remove_keyword",
        "item_id": "ticket_5",
        "keywords": "nonfunctional"
}
"""

# DELETE TICKET TEST
"""
request = {
        "action": "delete",
        "item_id": "ticket_5"
}
"""

# GET KEYWORDS TEST
"""
request = {
        "action": "get",
        "item_id": ticket_id
}
"""

socket.send_json(request)

response = socket.recv_json()

print(response)

socket.close()
context.term()
