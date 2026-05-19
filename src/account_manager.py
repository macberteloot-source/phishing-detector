import os

TOKEN_DIR = "tokens"


def list_accounts():
    if not os.path.exists(TOKEN_DIR):
        return []

    files = [f.replace(".pickle", "") for f in os.listdir(TOKEN_DIR) if f.endswith(".pickle")]
    return files


def add_account(name, get_service_func):
    # déclenche login Gmail pour créer token
    get_service_func(name)
    print(f"[OK] Account '{name}' added successfully")


def delete_account(name):
    path = os.path.join(TOKEN_DIR, f"{name}.pickle")
    if os.path.exists(path):
        os.remove(path)
        print(f"[OK] Account '{name}' deleted")