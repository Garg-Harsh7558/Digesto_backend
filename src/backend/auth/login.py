def login(cred):
  if not cred:
    return {"status":"401",
    "message":"credentials required"}
  if not (cred.get("email") or cred.get("username") or not cred.get("password")):
    return {"status":"401",
    "message":"credentials required"}
