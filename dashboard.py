def get_user_dashboard(user_name):
    """
    Generate dashboard information for a user.
    """
    dashboard = {
        "user": user_name,
        "application": "DevOps Core Tooling",
        "status": "Running"
    }
    return dashboard


if __name__ == "__main__":
    print(get_user_dashboard("Developer"))
