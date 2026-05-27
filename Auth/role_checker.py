from fastapi import HTTPException

def has_permission(user_role: str, required_roles: list[str]):
    if user_role not in required_roles:
        raise HTTPException(status_code=403, detail="Permission denied")
    return True
