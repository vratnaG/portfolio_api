from bson.objectid import ObjectId
import motor.motor_asyncio

MONGO_DETAILS = "mongodb://localhost:27017/"

client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_DETAILS)

database = client.portfolio

portfolios_collection = database.get_collection("portfolios_collection")

# Retrieve all portfolio present in the database


def portfolio_helper(portfolio) -> dict:
    return {
        "id": str(portfolio["_id"]),
        "fullname": portfolio["fullname"],
        "current_status": portfolio["current_status"],
        "email": portfolio["email"],
        "phone": portfolio["phone"],
        "location": portfolio["location"],
        "social_link": portfolio["social_link"],
        "objective": portfolio["objective"],
        "education": portfolio["education"],
        "techincal_skill": portfolio["techincal_skill"],
        "certification": portfolio["certification"],
        "internship": portfolio["internship"],
        "projects": portfolio["projects"],
        "publications": portfolio["publications"]
    }


async def retrieve_portfolios():
    portfolios = []
    async for portfolio in portfolios_collection.find():
        portfolios.append(portfolio_helper(portfolio))
    return portfolios


# Add a new student into to the database
async def add_portfolio(portfolio_data: dict) -> dict:
    portfolio = await portfolios_collection.insert_one(portfolio_data)
    new_portfolio = await portfolios_collection.find_one({"_id": portfolio.inserted_id})
    return portfolio_helper(new_portfolio)


# Retrieve a student with a matching ID
async def retrieve_portfolio(id: str) -> dict:
    portfolio = await portfolios_collection.find_one({"_id": ObjectId(id)})
    if portfolio:
        return portfolio_helper(portfolio)


# Update a student with a matching ID
async def update_portfolio(id: str, data: dict):
    # Return false if an empty request body is sent.
    if len(data) < 1:
        return False
    portfolio = await portfolios_collection.find_one({"_id": ObjectId(id)})
    if portfolio:
        updated_portfolio = await portfolios_collection.update_one(
            {"_id": ObjectId(id)}, {"$set": data}
        )
        if updated_portfolio:
            portfolio = await portfolios_collection.find_one({"_id": ObjectId(id)})
            return portfolio_helper(portfolio)
        return False

        # Delete a student from the database


async def delete_portfolio(id: str):
    portfolio = await portfolios_collection.find_one({"_id": ObjectId(id)})
    if portfolio:
        await portfolios_collection.delete_one({"_id": ObjectId(id)})
        return True
