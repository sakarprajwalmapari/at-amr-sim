"""
Weather Simulation Demo - Complete weather system demonstration for Isaac Sim
This script provides a comprehensive demonstration of all weather capabilities
"""

import asyncio
from weather_controller import WeatherController
from weather_manager import WeatherType, get_weather_manager
from particle_effects import get_particle_effects

class WeatherDemo:
    def __init__(self):
        self.controller = WeatherController()
        self.weather_manager = get_weather_manager()
        self.particle_effects = get_particle_effects()
        self.demo_running = False
        
    async def full_weather_showcase(self):
        """Complete weather showcase with detailed descriptions"""
        print("🌤️  Starting Complete Weather Showcase")
        print("=" * 50)
        
        weather_demos = [
            {
                "weather": WeatherType.CLEAR,
                "title": "☀️ Clear Sunny Day",
                "description": "Perfect visibility, bright sunshine, light winds",
                "duration": 10
            },
            {
                "weather": WeatherType.PARTLY_CLOUDY,
                "title": "⛅ Partly Cloudy",
                "description": "Some clouds building, good visibility",
                "duration": 8
            },
            {
                "weather": WeatherType.CLOUDY,
                "title": "☁️ Overcast",
                "description": "Heavy cloud cover, reduced lighting",
                "duration": 8
            },
            {
                "weather": WeatherType.DRIZZLE,
                "title": "🌦️ Light Drizzle",
                "description": "Light precipitation, misty conditions",
                "duration": 10
            },
            {
                "weather": WeatherType.LIGHT_RAIN,
                "title": "🌧️ Light Rain",
                "description": "Steady light rainfall, reduced visibility",
                "duration": 10
            },
            {
                "weather": WeatherType.HEAVY_RAIN,
                "title": "🌧️ Heavy Rain",
                "description": "Intense rainfall, poor visibility",
                "duration": 12
            },
            {
                "weather": WeatherType.STORM,
                "title": "⛈️ Storm",
                "description": "Strong winds, heavy rain, dangerous conditions",
                "duration": 15
            },
            {
                "weather": WeatherType.THUNDERSTORM,
                "title": "⚡ Thunderstorm",
                "description": "Lightning, thunder, extreme conditions",
                "duration": 15
            },
            {
                "weather": WeatherType.FOG,
                "title": "🌫️ Dense Fog",
                "description": "Very poor visibility, calm conditions",
                "duration": 12
            },
            {
                "weather": WeatherType.LIGHT_SNOW,
                "title": "❄️ Light Snow",
                "description": "Gentle snowfall, winter conditions",
                "duration": 12
            },
            {
                "weather": WeatherType.HEAVY_SNOW,
                "title": "🌨️ Heavy Snow",
                "description": "Intense snowfall, blizzard-like conditions",
                "duration": 15
            },
            {
                "weather": WeatherType.MIST,
                "title": "🌫️ Misty Morning",
                "description": "Light mist, ethereal atmosphere",
                "duration": 10
            }
        ]
        
        self.demo_running = True
        
        for demo in weather_demos:
            if not self.demo_running:
                break
                
            print(f"\n{demo['title']}")
            print(f"Description: {demo['description']}")
            print(f"Duration: {demo['duration']} seconds")
            print("-" * 30)
            
            # Set weather with transition
            self.weather_manager.set_weather(demo["weather"], transition_time=3.0)
            
            # Wait and show status updates
            for i in range(demo["duration"]):
                if i % 3 == 0:  # Update every 3 seconds
                    weather_info = self.weather_manager.get_weather_info()
                    print(f"Status: Visibility {weather_info['visibility']*100:.0f}%, "
                          f"Wind {weather_info['wind_strength']:.1f}, "
                          f"Clouds {weather_info['cloud_coverage']*100:.0f}%")
                
                await asyncio.sleep(1)
        
        print("\n🎉 Weather showcase complete!")
        self.demo_running = False
    
    async def seasonal_cycles_demo(self):
        """Demonstrate seasonal weather patterns"""
        print("🍂 Starting Seasonal Cycles Demo")
        print("=" * 40)
        
        seasons = [
            {
                "name": "🌸 Spring",
                "sequence": [WeatherType.MIST, WeatherType.PARTLY_CLOUDY, 
                           WeatherType.DRIZZLE, WeatherType.CLEAR],
                "duration": 20
            },
            {
                "name": "☀️ Summer",
                "sequence": [WeatherType.CLEAR, WeatherType.PARTLY_CLOUDY,
                           WeatherType.THUNDERSTORM, WeatherType.CLEAR],
                "duration": 25
            },
            {
                "name": "🍁 Autumn",
                "sequence": [WeatherType.CLOUDY, WeatherType.LIGHT_RAIN,
                           WeatherType.FOG, WeatherType.STORM],
                "duration": 30
            },
            {
                "name": "❄️ Winter",
                "sequence": [WeatherType.CLOUDY, WeatherType.LIGHT_SNOW,
                           WeatherType.HEAVY_SNOW, WeatherType.FOG],
                "duration": 35
            }
        ]
        
        for season in seasons:
            print(f"\n{season['name']} Weather Pattern")
            print(f"Duration: {season['duration']} seconds per weather type")
            
            self.weather_manager.start_weather_cycle(
                season["sequence"], 
                cycle_duration=season["duration"]
            )
            
            # Let season run for full cycle
            total_duration = season["duration"] * len(season["sequence"])
            await asyncio.sleep(total_duration)
            
            self.weather_manager.stop_weather_cycle()
            await asyncio.sleep(2)  # Brief pause between seasons
    
    async def extreme_weather_demo(self):
        """Demonstrate extreme weather conditions"""
        print("⚠️ Starting Extreme Weather Demo")
        print("=" * 35)
        
        extreme_conditions = [
            {
                "weather": WeatherType.THUNDERSTORM,
                "title": "⚡ Severe Thunderstorm",
                "description": "Lightning strikes, torrential rain, hurricane-force winds",
                "duration": 20
            },
            {
                "weather": WeatherType.HEAVY_SNOW,
                "title": "🌨️ Blizzard Conditions",
                "description": "Zero visibility, heavy snowfall, extreme cold",
                "duration": 20
            },
            {
                "weather": WeatherType.STORM,
                "title": "🌪️ Severe Storm",
                "description": "Destructive winds, flooding rain, dangerous conditions",
                "duration": 20
            }
        ]
        
        for condition in extreme_conditions:
            print(f"\n{condition['title']}")
            print(f"⚠️ WARNING: {condition['description']}")
            print(f"Duration: {condition['duration']} seconds")
            
            self.weather_manager.set_weather(condition["weather"], transition_time=5.0)
            
            # Monitor extreme conditions
            for i in range(condition["duration"]):
                if i % 5 == 0:
                    weather_info = self.weather_manager.get_weather_info()
                    danger_level = "EXTREME" if weather_info['visibility'] < 0.3 else "HIGH"
                    print(f"⚠️ Danger Level: {danger_level} - "
                          f"Visibility: {weather_info['visibility']*100:.0f}%")
                
                await asyncio.sleep(1)
    
    async def transition_effects_demo(self):
        """Demonstrate smooth weather transitions"""
        print("🔄 Starting Transition Effects Demo")
        print("=" * 38)
        
        transitions = [
            (WeatherType.CLEAR, WeatherType.STORM, "Clear to Storm", 15),
            (WeatherType.STORM, WeatherType.FOG, "Storm to Fog", 12),
            (WeatherType.FOG, WeatherType.LIGHT_SNOW, "Fog to Snow", 10),
            (WeatherType.LIGHT_SNOW, WeatherType.CLEAR, "Snow to Clear", 10)
        ]
        
        for start, end, description, duration in transitions:
            print(f"\n🔄 Transition: {description}")
            print(f"Duration: {duration} seconds")
            
            # Set start weather
            self.weather_manager.set_weather(start, transition_time=0)
            await asyncio.sleep(3)
            
            # Begin transition
            print("Starting smooth transition...")
            self.weather_manager.set_weather(end, transition_time=duration)
            
            # Monitor transition
            for i in range(duration + 3):
                if i % 3 == 0:
                    print(f"Transition progress: {(i/duration)*100:.0f}%")
                await asyncio.sleep(1)
    
    def stop_demo(self):
        """Stop the current demo"""
        self.demo_running = False
        self.weather_manager.stop_weather_cycle()
        print("Demo stopped by user")
    
    async def interactive_demo(self):
        """Interactive weather control demo"""
        print("🎮 Interactive Weather Control Demo")
        print("=" * 40)
        print("This demo shows how to control weather interactively")
        print("Available commands during demo:")
        print("- Set specific weather types")
        print("- Start/stop cycles")
        print("- Check weather status")
        
        # Demonstrate various control methods
        commands = [
            ("Setting clear weather", lambda: self.controller.set_specific_weather("clear")),
            ("Starting realistic cycle", lambda: self.controller.start_realistic_cycle()),
            ("Checking weather status", lambda: self.controller.get_weather_status()),
            ("Setting storm weather", lambda: self.controller.set_specific_weather("storm")),
            ("Randomizing weather", lambda: self.controller.random_weather()),
            ("Stopping all cycles", lambda: self.controller.stop_all_cycles())
        ]
        
        for description, command in commands:
            print(f"\n▶️ {description}")
            command()
            await asyncio.sleep(5)  # Show each command for 5 seconds

# Convenience functions for easy demo access
async def run_full_showcase():
    """Run the complete weather showcase"""
    demo = WeatherDemo()
    await demo.full_weather_showcase()

async def run_seasonal_demo():
    """Run seasonal cycles demonstration"""
    demo = WeatherDemo()
    await demo.seasonal_cycles_demo()

async def run_extreme_weather():
    """Run extreme weather demonstration"""
    demo = WeatherDemo()
    await demo.extreme_weather_demo()

async def run_transition_demo():
    """Run transition effects demonstration"""
    demo = WeatherDemo()
    await demo.transition_effects_demo()

async def run_interactive_demo():
    """Run interactive control demonstration"""
    demo = WeatherDemo()
    await demo.interactive_demo()

# Main demo launcher
async def launch_weather_demo(demo_type: str = "full"):
    """Launch specific weather demo"""
    demo_map = {
        "full": run_full_showcase,
        "seasonal": run_seasonal_demo,
        "extreme": run_extreme_weather,
        "transitions": run_transition_demo,
        "interactive": run_interactive_demo
    }
    
    if demo_type in demo_map:
        print(f"🚀 Launching {demo_type} weather demo...")
        await demo_map[demo_type]()
    else:
        print(f"Unknown demo type: {demo_type}")
        print(f"Available demos: {list(demo_map.keys())}")

if __name__ == "__main__":
    print("🌦️ Weather Simulation Demo System")
    print("=" * 40)
    print("Available demos:")
    print("- launch_weather_demo('full') - Complete showcase")
    print("- launch_weather_demo('seasonal') - Seasonal patterns")
    print("- launch_weather_demo('extreme') - Extreme conditions")
    print("- launch_weather_demo('transitions') - Smooth transitions")
    print("- launch_weather_demo('interactive') - Interactive control")
    print("\nTo start: asyncio.run(launch_weather_demo('full'))")
    
    # Uncomment to auto-start demo
    # asyncio.run(launch_weather_demo("full"))
