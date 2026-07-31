from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.sales import router as sales_router

app = FastAPI(
    title="DecisionIQ API",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "https://decision-iq-chi.vercel.app",
        " https://decision-gvy2srebk-niyatiseth2303-7634s-projects.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(sales_router)

@app.get("/")
def home():
    return {
        "message": "DecisionIQ API Running 🚀"
    }