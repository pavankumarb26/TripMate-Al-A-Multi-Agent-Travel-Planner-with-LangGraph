from tools.tavily_tool import tavily_search

from tools.flight_tool import search_flights 

from backend import run_travel_agent


user_input = input("Enter travel request: ")

response = run_travel_agent(
    user_input=user_input,
    thread_id="test_user"
)

print("\nFINAL RESPONSE:\n")
print(response["answer"])

# from tools.tavily_tool import tavily_search

# query = (
#     "Best hotels for plan a complete 7 days India trip "
#     "to Bangladesh including flights, hotels under 2 lakhs"
# )

# print(tavily_search(query))