from fastapi import APIRouter, Body
from fastapi.encoders import jsonable_encoder

from ..database import (
    add_portfolio,
    delete_portfolio,
    retrieve_portfolio,
    retrieve_portfolios,
    update_portfolio,
)
from ..models.portfolio import (
    ErrorResponseModel,
    ResponseModel,
    ProtfolioSchema,
    UpdatePortfolioModel,
)

router = APIRouter()


@router.post("/", response_description="portfolio data added into the database")
async def add_portfolio_data(portfolio: ProtfolioSchema = Body(...)):
    portfolio = jsonable_encoder(portfolio)
    new_portfolio = await add_portfolio(portfolio)
    return ResponseModel(new_portfolio, "portfolio added successfully.")


@router.get("/", response_description="portfolios retrieved")
async def get_portfolios():
    portfolios = await retrieve_portfolios()
    if portfolios:
        return ResponseModel(portfolios, "portfolios data retrieved successfully")
    return ResponseModel(portfolios, "Empty list returned")


@router.get("/{id}", response_description="portfolio data retrieved")
async def get_portfolio_data(id):
    portfolio = await retrieve_portfolio(id)
    if portfolio:
        return ResponseModel(portfolio, "portfolio data retrieved successfully")
    return ErrorResponseModel("An error occurred.", 404, "portfolio doesn't exist.")


@router.put("/{id}")
async def update_portfolio_data(id: str, req: UpdatePortfolioModel = Body(...)):
    req = {k: v for k, v in req.dict().items() if v is not None}
    updated_portfolio = await update_portfolio(id, req)
    if updated_portfolio:
        return ResponseModel(
            updated_portfolio,
            "portfolio name updated successfully",
        )
    return ErrorResponseModel(
        "An error occurred",
        404,
        "There was an error updating the portfolio data.",
    )


@router.delete("/{id}", response_description="portfolio data deleted from the database")
async def delete_portfolio_data(id: str):
    deleted_portfolio = await delete_portfolio(id)
    if deleted_portfolio:
        return ResponseModel(
            "portfolios with ID: {} removed".format(
                id), "portfolios deleted successfully"
        )
    return ErrorResponseModel(
        "An error occurred", 404, "portfolios with id {0} doesn't exist".format(
            id)
    )
