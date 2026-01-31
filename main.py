from fastapi import FastAPI, Response
import math

app = FastAPI()

def is_natural(n: str) -> bool:
    return n.isdigit() and int(n) > 0

@app.get("/{email_path}")
def lcm_endpoint(email_path: str, x: str = "", y: str = ""):
    if not is_natural(x) or not is_natural(y):
        return Response(content="NaN", media_type="text/plain")

    x, y = int(x), int(y)
    lcm = abs(x * y) // math.gcd(x, y)

    return Response(content=str(lcm), media_type="text/plain")