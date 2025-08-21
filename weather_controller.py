"""
Weather Controller - Easy interface for weather simulation in Isaac Sim
Usage examples and weather cycle control
"""

from weather_manager import WeatherManager, WeatherType, get_weather_manager
import asyncio

class WeatherController:
    def __init__(self):
        self.weather_manager = get_weather_manager()
        
    def quick_weather_demo(self):
        """Demonstrate different weather types quickly"""
        print("Starting weather demonstration...")
        
        weather_sequence = [
            (WeatherType.CLEAR, "Clear sunny day"),
            (WeatherType.PARTLY_CLOUDY, "Partly cloudy with some clouds"),
            (WeatherType.LIGHT_RAIN, "Light rain falling"),
            (WeatherType.HEAVY_RAIN, "Heavy rainfall"),
            (WeatherType.STORM, "Stormy weather with strong wind"),
            (WeatherType.FOG, "Foggy conditions"),
            (WeatherType.LIGHT_SNOW, "Light snowfall"),
            (WeatherType.THUNDERSTORM, "Thunderstorm with lightning")
        ]
        
        async def demo_loop():
            for weather_type, description in weather_sequence:
                print(f"Setting weather: {description}")
                self.weather_manager.set_weather(weather_type, transition_time=2.0)
                await asyncio.sleep(8.0)  # Display each weather for 8 seconds
            
            print("Weather demonstration complete!")
        
        asyncio.create_task(demo_loop())
    
    def start_realistic_cycle(self):
        """Start a realistic 24-hour weather cycle (compressed to 5 minutes)"""
        print("Starting realistic weather cycle...")
        
        # Realistic weather progression
        realistic_sequence = [
            WeatherType.CLEAR,          # Morning - clear
            WeatherType.PARTLY_CLOUDY,  # Late morning - clouds building
            WeatherType.CLOUDY,         # Afternoon - overcast
            WeatherType.LIGHT_RAIN,     # Late afternoon - rain starts
            WeatherType.HEAVY_RAIN,     # Evening - heavy rain
            WeatherType.STORM,          # Night - storm
            WeatherType.FOG,            # Late night - fog
            WeatherType.MIST,           # Early morning - mist
        ]
        
        self.weather_manager.start_weather_cycle(realistic_sequence, cycle_duration=40.0)
    
    def start_seasonal_winter_cycle(self):
        """Start winter weather cycle"""
        print("Starting winter weather cycle...")
        
        winter_sequence = [
            WeatherType.CLOUDY,
            WeatherType.LIGHT_SNOW,
            WeatherType.HEAVY_SNOW,
            WeatherType.FOG,
            WeatherType.CLEAR,  # Clear winter day
            WeatherType.MIST
        ]
        
        self.weather_manager.start_weather_cycle(winter_sequence, cycle_duration=45.0)
    
    def start_storm_sequence(self):
        """Simulate storm approaching and leaving"""
        print("Starting storm sequence...")
        
        storm_sequence = [
            WeatherType.CLEAR,
            WeatherType.PARTLY_CLOUDY,
            WeatherType.CLOUDY,
            WeatherType.DRIZZLE,
            WeatherType.LIGHT_RAIN,
            WeatherType.HEAVY_RAIN,
            WeatherType.STORM,
            WeatherType.THUNDERSTORM,
            WeatherType.HEAVY_RAIN,
            WeatherType.LIGHT_RAIN,
            WeatherType.CLOUDY,
            WeatherType.PARTLY_CLOUDY,
            WeatherType.CLEAR
        ]
        
        self.weather_manager.start_weather_cycle(storm_sequence, cycle_duration=25.0)
    
    def set_specific_weather(self, weather_name: str):
        """Set specific weather by name"""
        weather_map = {
            "clear": WeatherType.CLEAR,
            "cloudy": WeatherType.CLOUDY,
            "partly_cloudy": WeatherType.PARTLY_CLOUDY,
            "rain": WeatherType.LIGHT_RAIN,
            "heavy_rain": WeatherType.HEAVY_RAIN,
            "drizzle": WeatherType.DRIZZLE,
            "snow": WeatherType.LIGHT_SNOW,
            "heavy_snow": WeatherType.HEAVY_SNOW,
            "fog": WeatherType.FOG,
            "mist": WeatherType.MIST,
            "storm": WeatherType.STORM,
            "thunderstorm": WeatherType.THUNDERSTORM
        }
        
        if weather_name.lower() in weather_map:
            weather_type = weather_map[weather_name.lower()]
            self.weather_manager.set_weather(weather_type, transition_time=3.0)
            print(f"Weather set to: {weather_name}")
        else:
            print(f"Unknown weather type: {weather_name}")
            print(f"Available types: {list(weather_map.keys())}")
    
    def stop_all_cycles(self):
        """Stop all weather cycles"""
        self.weather_manager.stop_weather_cycle()
        print("All weather cycles stopped")
    
    def get_weather_status(self):
        """Get current weather information"""
        weather_info = self.weather_manager.get_weather_info()
        current_weather = self.weather_manager.get_current_weather()
        
        print(f"Current Weather: {current_weather.value}")
        print(f"Visibility: {weather_info['visibility']*100:.0f}%")
        print(f"Wind Strength: {weather_info['wind_strength']:.1f}")
        print(f"Cloud Coverage: {weather_info['cloud_coverage']*100:.0f}%")
        print(f"Precipitation: {'Yes' if weather_info['precipitation'] else 'No'}")
        
        return weather_info
    
    def create_custom_weather_scenario(self):
        """Create and demonstrate custom weather"""
        # Create custom weather configuration
        custom_config = {
            "sky_intensity": 30000,
            "sky_color": (0.9, 0.8, 0.6),  # Warm sunset colors
            "fog_density": 0.1,
            "fog_color": (0.9, 0.7, 0.5),
            "wind_strength": 3.0,
            "visibility": 0.8,
            "precipitation": None,
            "cloud_coverage": 0.3
        }
        
        self.weather_manager.create_custom_weather("sunset", custom_config)
        print("Custom 'sunset' weather created and applied")
    
    def random_weather(self):
        """Set random weather"""
        self.weather_manager.randomize_weather()
        print("Random weather applied")
    
    def save_current_weather(self, preset_name: str):
        """Save current weather as preset"""
        self.weather_manager.save_weather_preset(preset_name)
    
    def load_weather_preset(self, preset_name: str):
        """Load weather preset"""
        self.weather_manager.load_weather_preset(preset_name)

# Convenience functions for easy access
def start_weather_demo():
    """Quick function to start weather demonstration"""
    controller = WeatherController()
    controller.quick_weather_demo()

def start_realistic_weather():
    """Quick function to start realistic weather cycle"""
    controller = WeatherController()
    controller.start_realistic_cycle()

def set_weather(weather_name: str):
    """Quick function to set specific weather"""
    controller = WeatherController()
    controller.set_specific_weather(weather_name)

def stop_weather():
    """Quick function to stop all weather effects"""
    controller = WeatherController()
    controller.stop_all_cycles()

def weather_status():
    """Quick function to check weather status"""
    controller = WeatherController()
    return controller.get_weather_status()

# Example usage
if __name__ == "__main__":
    print("Weather Controller loaded successfully!")
    print("\nAvailable functions:")
    print("- start_weather_demo() - Quick demonstration of all weather types")
    print("- start_realistic_weather() - Start realistic weather cycle")
    print("- set_weather('weather_name') - Set specific weather")
    print("- stop_weather() - Stop all weather cycles")
    print("- weather_status() - Check current weather")
    print("\nWeather types: clear, cloudy, partly_cloudy, rain, heavy_rain,")
    print("               drizzle, snow, heavy_snow, fog, mist, storm, thunderstorm")
    
    # Uncomment to start demo automatically
    # start_weather_demo()
