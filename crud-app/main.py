from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from routes.user import user_route
from routes.task import task_route

app = FastAPI(debug=True)

# Costume error handling
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = exc.errors()
    return JSONResponse(
        status_code=422,
        content={
            "message": "Failed Request",
            "field": f"{errors[0]['loc'][1]}",
            "description": f"{errors[0]['msg']}"
        }
    )

app.include_router(router=user_route)
app.include_router(router=task_route)