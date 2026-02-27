import time
from app.loggers import file_log
from fastapi import Request

loggers = file_log()

async def api_time_middleware(request: Request, call_next):
    start_time = time.time()
    print("Middleware called")
    response = await call_next(request)
    
    end_time = time.time()
    process_time = end_time - start_time
    
    loggers.info(
        f"{request.method} {request.url.path} "
        f"completed_in={process_time:.3f}s "
        f"status_code={response.status_code}"
    )
    
    return response