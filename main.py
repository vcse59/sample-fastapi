from fastapi import FastAPI, HTTPException, Header, Depends
from auth import create_token, verify_token

app = FastAPI()

# -------------------------
# LOGIN (mock OAuth)
# -------------------------
@app.post("/login")
def login(user: dict):
    if user["username"] == "admin" and user["password"] == "admin":
        token = create_token({"user": "admin"})
        return {"access_token": token}

    raise HTTPException(status_code=401, detail="Invalid credentials")


# -------------------------
# AUTH CHECK
# -------------------------
def auth_required(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing token")

    token = authorization.replace("Bearer ", "")
    payload = verify_token(token)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")

    return payload


# -------------------------
# MCP TOOL ENDPOINT
# -------------------------
@app.post("/tool")
def tool(payload: dict, user=Depends(auth_required)):
    return {
        "user": user["user"],
        "tool": payload.get("tool"),
        "result": f"Executed {payload.get('tool')}"
    }