# from tools.tavily_tool import tavily_search
# from tools.flight_tool import search_flights
from backend import run_travel_agent

# import os
# from dotenv import load_dotenv


# load_dotenv()

# GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# print(GROQ_API_KEY)
# res = tavily_search('Best hotel in India')
# print(res)

# res = search_flights('Plan a 7 days Nepal trip from Bangladesh')
# print(res)

res = run_travel_agent('Plan a 7 days Nepal trip from Bangladesh')
print(res)