def authenticate(username, password):
    if username == "admin" and password == "admin123":
        return "Authentication successful"

    return "Authentication failed"
