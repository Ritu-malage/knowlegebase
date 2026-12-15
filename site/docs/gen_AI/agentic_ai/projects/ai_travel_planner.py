from agents import Agent, Runner, function_tool, set_tracing_disabled, OpenAIChatCompletionsModel
from openai import AsyncOpenAI
import asyncio
from fastmcp import FastMCP

"""
travel_agent.py
│
├── Custom Tool
│   ├── calculate_budget()
│   └── estimate_travel_time()
│
├── Custom MCP Server
│   └── Travel Preferences
│
├── Agent
│   └── Travel Planning Agent
│
└── 3rd-party MCP connection
    └── Weather MCP
"""


# If tracing is not disabled then it will throw OPENAI_API_KEY error, as for tracing Open AI key is required
set_tracing_disabled(True)

# CUSTOM TOOL CREATION

# Tool1 : Calculate the Trip cost
@function_tool
def calculate_trip_cost(
    days: int,
    hotel_cost_per_day: float,
    food_cost_per_day: float,
    transportation_cost_per_day: float,
    activities_cost_per_day: float
) -> float:
    """
    Calculates the total cost of the trip

    Args:
        days: The no of days the trip will span
        hotel_cost_per_day: The cost of the hotel per day
        food_cost_per_day: The total cost of food
        transportation_cost_per_day: The total cost for transportation
        activities_cost_per_day: The total cost for activities

    Returns:
        Estimated total cost of the trip
    """
    total_cost = (days * hotel_cost_per_day) + (days * food_cost_per_day) + transportation_cost_per_day + activities_cost_per_day

    return total_cost


# Custom Tool2: Estimate the Travel Time
@function_tool
def estimate_travel_time(
        distance_km: float,
    average_speed_kmph: float,
) -> float:
    """
    Estimate travel time based on distance and average speed.

    Args:
        distance_km: Distance to travel in kilometers.
        average_speed_kmph: Average travel speed in kilometers per hour.

    Returns:
        Estimated travel time in hours.
    """
    return distance_km / average_speed_kmph



# CUSTOM MCP SERVER
travel_preferences_mcp = FastMCP(name = "Travel Preferences")

# ATTACHING TOOLS TO THE MCP SERVER
@travel_preferences_mcp.tool
def get_preferences() -> dict:
    """
    Get the user's travel preferences.
    """

    return {
        "food": "vegetarian",
        "activities": ["historical places", "nature"],
        "budget": "moderate",
        "preferred_transport": "public transport"
    }


@travel_preferences_mcp.tool
def save_preference(key: str, value: str) -> str:
    """
    Save a travel preference.
    """

    # For now, we'll just return a confirmation.
    # We'll add actual persistence later.
    return f"Saved preference: {key} = {value}"



# CONNECT TO QWEN LLM
# To talk to non OpenAI model providers we use AsyncOpenAI
# This ensures all the requests are sent to local Ollama server instead of OpenAI cloud
qwen_client = AsyncOpenAI(
    base_url="http://localhost:11434/v1", # Directs requests to local server running on port 11434 which is Ollamas
    api_key="ollama", # Ollama does not require any API key, but the client needs one, thus a placeholder string is created
)

qwen_model = OpenAIChatCompletionsModel(
    model = "qwen2.5:7b-instruct",
    openai_client = qwen_client
)


agent = Agent(
    name = "Travel",
    instructions = """You are a helpful travel planning agent""",
    tools = [calculate_trip_cost, estimate_travel_time],
    model = qwen_model
)

async def main():
    result = await Runner.run(agent, """I am planning a 3-day trip.

            Hotel costs 2000 rupees per day.
            Food costs 800 rupees per day.
            Transportation will cost 1500 rupees.
            Activities will cost 1000 rupees.

            What will my estimated trip cost be?""")
    print(result)

if __name__ == "__main__":
    # Run the MCP server 
    travel_preferences_mcp.run()

    asyncio.run(main())