# Role-based permission map aligned with Admin table roles
ROLE_PERMISSIONS = {
    "SuperAdmin": ["ALL"],
    "Operations Admin": ["bookings", "providers", "services"],
    "Support Admin": ["users", "feedback"]
}

def check_permission(admin, action):
    """
    Check if an admin has permission to perform an action.
    
    Args:
        admin (dict): Admin record with at least 'role' key
        action (str): Action to check e.g. 'bookings', 'users', 'feedback'
    
    Returns:
        bool: True if permitted, False otherwise
    """
    role = admin.get("role", "")
    permissions = ROLE_PERMISSIONS.get(role, [])

    if "ALL" in permissions:
        return True

    return action in permissions


def get_admin_permissions(admin):
    """Returns list of allowed actions for an admin role."""
    role = admin.get("role", "")
    perms = ROLE_PERMISSIONS.get(role, [])
    if "ALL" in perms:
        return list(set(p for perms in ROLE_PERMISSIONS.values() for p in perms if p != "ALL"))
    return perms


# --- Example usage ---
if __name__ == "__main__":
    super_admin   = {"name": "Admin One",  "role": "SuperAdmin"}
    ops_admin     = {"name": "Admin Two",  "role": "Operations Admin"}
    support_admin = {"name": "Admin Three","role": "Support Admin"}

    print(check_permission(super_admin,   "users"))     # True
    print(check_permission(ops_admin,     "bookings"))  # True
    print(check_permission(ops_admin,     "users"))     # False
    print(check_permission(support_admin, "feedback"))  # True
    print(check_permission(support_admin, "providers")) # False