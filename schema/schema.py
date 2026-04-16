def todos_helper(todo):
    return{
        "id" : str(todo["_id"]),
        "name" : todo["name"],
        "description" : todo["description"],
        "Complete_status" : todo["completing_status"]
    }

def todos_serial_helper(todos):
    return [todos_helper(todo) for todo in todos]