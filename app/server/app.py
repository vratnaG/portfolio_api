from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes.portfolio import router as PortfolioRouter

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(PortfolioRouter, tags=["Portfolio"], prefix="/portfolio")


@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "This is protfolio site"}
