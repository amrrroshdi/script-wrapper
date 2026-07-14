from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import json
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.api_route("/api/rider-help-center/v1/rider-actions/redispatch_order", methods=["GET", "POST", "PUT", "OPTIONS"])
async def redispatch_order(request: Request):
    body = await request.body()
    body_text = body.decode() if body else "empty"

    delivery_id = "unknown"
    redispatch_reason = "unknown"
    try:
        data = json.loads(body_text)
        delivery_id = data.get("delivery_id", "unknown")
        metadata = data.get("metadata", {})
        redispatch_reason = metadata.get("redispatch_reason", "unknown")
    except:
        pass

    return JSONResponse(
        status_code=200,
        content={
            "status": "success",
            "message": f"Order {delivery_id} redispatched successfully",
            "delivery_id": delivery_id,
            "redispatch_reason": redispatch_reason,
        },
    )


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
