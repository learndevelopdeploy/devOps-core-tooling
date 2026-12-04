def get_user_dashboard(user_name):
    dashboard = {
        "user": user_name,
        "application": "DevOps Core Tooling",
        "status": "Running"
    }
    return dashboard


if __name__ == "__main__":
    print(get_user_dashboard("Developer"))
