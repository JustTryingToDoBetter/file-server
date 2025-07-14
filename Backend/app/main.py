## fastapi entry point

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.auth import auth_router
from app.files import file_router
from app.database import Base, engine
from app.folders import folder_router
from app.shares import share_router 
import time
from starlette.responses import Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Adjust this to your needs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

## Prometheus metrics setup
REQUEST_COUNT = Counter(
    'familycloud_requests_total',
    'Total number of requests',
    ['method', 'endpoint', 'http_status']
)
REQUEST_LATENCY = Histogram(
    'familycloud_request_latency_seconds',
    'Request latency in seconds',
    ['endpoint']
)

@app.middleware("http")
async def metrics_middleware(request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    # If the request is for metrics, return the metrics response
    REQUEST_LATENCY.labels(endpoint=request.url.path).observe(duration)

    # Record the request count and latency
    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=request.url.path,
        http_status=response.status_code
    ).inc()
    return response

# health check endpoint
@app.get("/health")
async def health():
    return {"status": "ok"}

#prometheus metrics endpoint
@app.get("/metrics")
async def metrics():
    data = generate_latest()
    return Response(content=data, media_type=CONTENT_TYPE_LATEST)
    

app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(file_router, prefix="/files", tags=["files"])
app.include_router(folder_router, prefix="/folders", tags=["folders"])
app.include_router(share_router, prefix="/shares", tags=["shares"])