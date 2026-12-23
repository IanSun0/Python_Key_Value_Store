def handle(store, command, args):
    if command == "PING":
        return "PONG"
    if command == "SET":
        if len(args) < 2:
            return "ERROR wrong number of arguments"
        store.set(args[0], args[1])
        return "OK"
    if command == "GET":
        return store.get(args[0])
    if command == "DELETE":
        return 1 if store.delete(args[0]) else 0
    if command == "EXPIRE":
        return 1 if store.expire(args[0], float(args[1])) else 0
    if command == "TTL":
        return store.ttl(args[0])
    return "ERROR unknown command"