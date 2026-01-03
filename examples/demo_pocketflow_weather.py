import os
import httpx
import asyncio
from typing import Dict, Any
from sagethinking.pocketflow import Node, Flow
from sagethinking.core.sage import Sage
from sagethinking.core.llm import LLM
from sagethinking.lore.base import Lore

# Load .env manually if needed
if os.path.exists(".env"):
    with open(".env") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                if key not in os.environ:
                    os.environ[key] = value

class WeatherNode(Node):
    """Fetches weather data from wttr.in"""
    def prep(self, shared):
        city = shared.get("city", "London") # Default to London
        return city

    def exec(self, city: str):
        print(f"\n[Weather] Fetching weather for: {city}...")
        try:
            # wttr.in returns JSON with format=j1
            url = f"https://wttr.in/{city}?format=j1"
            # Using synchronous request for simplicity in this demo, 
            # though httpx is async capable.
            with httpx.Client() as client:
                resp = client.get(url, timeout=10.0)
                resp.raise_for_status()
                data = resp.json()
                
                # Extract current condition
                current = data["current_condition"][0]
                weather_desc = current["weatherDesc"][0]["value"]
                temp_c = float(current["temp_C"])
                precip_mm = float(current["precipMM"])
                
                print(f"[Weather] {city}: {weather_desc}, {temp_c}°C, Precip: {precip_mm}mm")
                
                return {
                    "city": city,
                    "description": weather_desc,
                    "temp_c": temp_c,
                    "precip_mm": precip_mm,
                    "raw": current
                }
        except Exception as e:
            print(f"[Weather] Error: {e}")
            return {"error": str(e)}

    def post(self, shared, prep_res, exec_res):
        shared["weather"] = exec_res
        
        if "error" in exec_res:
            return "error"
            
        # Determine branch based on simple heuristics
        # Rain, Snow, or high precipitation
        desc_lower = exec_res["description"].lower()
        bad_weather_keywords = ["rain", "snow", "drizzle", "thunderstorm", "sleete"]
        
        is_bad_weather = any(keyword in desc_lower for keyword in bad_weather_keywords)
        if is_bad_weather or exec_res["precip_mm"] > 0.0:
            return "indoor"
        else:
            return "outdoor"

class AdvisorNode(Node):
    """Uses a Sage agent to give advice based on weather"""
    def __init__(self, sage: Sage, context_type: str):
        super().__init__()
        self.sage = sage
        self.context_type = context_type # "Indoor" or "Outdoor"

    def prep(self, shared):
        weather = shared.get("weather")
        return weather

    def exec(self, weather: Dict[str, Any]):
        city = weather["city"]
        desc = weather["description"]
        temp = weather["temp_c"]
        
        prompt = (
            f"The weather in {city} is currently {desc} with a temperature of {temp}°C. "
            f"You are an expert on {self.context_type} activities. "
            "Suggest 3 fun and specific things to do right now given these conditions. "
            "Keep it concise."
        )
        
        print(f"\n[{self.sage.name}] Thinking about {self.context_type} activities...")
        return self.sage.think(prompt)

    def post(self, shared, prep_res, exec_res):
        print(f"[{self.sage.name}] Advice:\n{exec_res}")
        shared["advice"] = exec_res
        return "success"

class ErrorNode(Node):
    def exec(self, _):
        print("\n[System] Failed to fetch weather data. Please check the city name or internet connection.")
        return "failed"

# --- Setup ---
llm = LLM(model="gpt-4o-mini") # Efficient model for demo
lore = Lore()

# Create two specialized agents (though we reuse the base Sage class)
indoor_sage = Sage(name="IndoorGuide", llm=llm, lore=lore)
outdoor_sage = Sage(name="OutdoorGuide", llm=llm, lore=lore)

# Create Nodes
weather_node = WeatherNode()
indoor_node = AdvisorNode(indoor_sage, "Indoor")
outdoor_node = AdvisorNode(outdoor_sage, "Outdoor")
error_node = ErrorNode()

# Build Flow
# Weather -> Indoor (if rain/snow)
# Weather -> Outdoor (if clear)
# Weather -> Error (if fail)

weather_node - "indoor" >> indoor_node
weather_node - "outdoor" >> outdoor_node
weather_node - "error" >> error_node

flow = Flow(start=weather_node)

if __name__ == "__main__":
    print("--- Weather Activity Advisor ---")
    
    # Test 1: London (often rainy, hopefully triggers indoor or we can force it conceptually)
    # Note: Real data means we can't guarantee branch without mocking, but it shows real logic.
    city = input("Enter a city name (default: Seattle): ") or "Seattle"
    
    flow.run({"city": city})
