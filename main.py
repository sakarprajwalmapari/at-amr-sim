#!/usr/bin/env python3
"""
Isaac Sim Weather System - Main Entry Point
Complete weather simulation system with all features integrated

Run this script in Isaac Sim to start using the weather system.
"""

import sys
import os

weather_path = os.path.join(os.path.dirname(__file__))
if weather_path not in sys.path:
    sys.path.append(weather_path)

try:
    from weather_controller import WeatherController
    from weather_manager import WeatherType, get_weather_manager
    from particle_effects import get_particle_effects
    from weather_demo import launch_weather_demo
    import asyncio
    
    print("✅ Weather system modules loaded successfully!")
    
except ImportError as e:
    print(f"❌ Error importing weather modules: {e}")
    print("Make sure you're running this in Isaac Sim with all required dependencies.")
    sys.exit(1)

class WeatherSimulationSystem:
    """Main weather simulation system interface"""
    
    def __init__(self):
        """Initialize the complete weather system"""
        print("🌦️ Initializing Weather Simulation System...")
        
        try:
            self.controller = WeatherController()
            self.weather_manager = get_weather_manager()
            self.particle_effects = get_particle_effects()
            
            print("✅ Weather system ready!")
            self.print_quick_start_guide()
            
        except Exception as e:
            print(f"❌ Error initializing weather system: {e}")
            raise
    
    def print_quick_start_guide(self):
        """Print quick start guide"""
        print("\n" + "="*60)
        print("🚀 ISAAC SIM WEATHER SIMULATION SYSTEM")
        print("="*60)
        
        print("\n📋 QUICK START COMMANDS:")
        print("  weather.set_weather('rain')           # Set rain weather")
        print("  weather.set_weather('snow')           # Set snow weather")
        print("  weather.set_weather('storm')          # Set storm weather")
        print("  weather.set_weather('clear')          # Set clear weather")
        
        print("\n🔄 WEATHER CYCLES:")
        print("  weather.start_realistic_cycle()       # Start 24-hour cycle")
        print("  weather.start_winter_cycle()          # Start winter cycle")
        print("  weather.start_storm_sequence()        # Storm approach/departure")
        print("  weather.stop_cycles()                 # Stop all cycles")
        
        print("\n📊 INFORMATION:")
        print("  weather.status()                      # Check weather status")
        print("  weather.list_weather_types()          # List all weather types")
        
        print("\n🎬 DEMONSTRATIONS:")
        print("  weather.demo()                        # Quick weather demo")
        print("  weather.full_demo()                   # Complete showcase")
        print("  weather.seasonal_demo()               # Seasonal patterns")
        
        print("\n💾 PRESETS:")
        print("  weather.save_preset('name')           # Save current weather")
        print("  weather.load_preset('name')           # Load saved weather")
        
        print("\n🎮 Try: weather.demo() to see all weather types!")
        print("="*60)
    
    def set_weather(self, weather_type: str):
        """Set specific weather type"""
        self.controller.set_specific_weather(weather_type)
    
    def start_realistic_cycle(self):
        """Start realistic 24-hour weather cycle"""
        self.controller.start_realistic_cycle()
        print("🔄 Started realistic weather cycle")
    
    def start_winter_cycle(self):
        """Start winter weather cycle"""
        self.controller.start_seasonal_winter_cycle()
        print("❄️ Started winter weather cycle")
    
    def start_storm_sequence(self):
        """Start storm approach sequence"""
        self.controller.start_storm_sequence()
        print("⛈️ Started storm sequence")
    
    def stop_cycles(self):
        """Stop all weather cycles"""
        self.controller.stop_all_cycles()
        print("⏹️ All weather cycles stopped")
    
    def status(self):
        """Get weather status information"""
        return self.controller.get_weather_status()
    
    def random(self):
        """Set random weather"""
        self.controller.random_weather()
    
    def list_weather_types(self):
        """List all available weather types"""
        weather_types = [
            "clear", "partly_cloudy", "cloudy", "drizzle",
            "light_rain", "heavy_rain", "storm", "thunderstorm",
            "fog", "mist", "light_snow", "heavy_snow"
        ]
        
        print("\n🌤️ Available Weather Types:")
        for i, weather in enumerate(weather_types, 1):
            print(f"  {i:2d}. {weather}")
        
        return weather_types
    
    def demo(self):
        """Quick weather demonstration"""
        print("🎬 Starting quick weather demonstration...")
        self.controller.quick_weather_demo()
    
    def full_demo(self):
        """Full weather showcase"""
        print("🎬 Starting full weather showcase...")
        print("Run: asyncio.run(launch_weather_demo('full'))")
        return launch_weather_demo('full')
    
    def seasonal_demo(self):
        """Seasonal weather demo"""
        print("🍂 Starting seasonal weather demo...")
        print("Run: asyncio.run(launch_weather_demo('seasonal'))")
        return launch_weather_demo('seasonal')
    
    def extreme_demo(self):
        """Extreme weather demo"""
        print("⚠️ Starting extreme weather demo...")
        print("Run: asyncio.run(launch_weather_demo('extreme'))")
        return launch_weather_demo('extreme')
    
    def save_preset(self, name: str):
        """Save current weather as preset"""
        self.controller.save_current_weather(name)
        print(f"💾 Weather preset '{name}' saved")
    
    def load_preset(self, name: str):
        """Load weather preset"""
        self.controller.load_weather_preset(name)
        print(f"📁 Weather preset '{name}' loaded")
    
    def clear_effects(self):
        """Clear all weather effects"""
        self.particle_effects.clear_all_particles()
        self.controller.set_specific_weather('clear')
        print("🧹 All weather effects cleared")
    
    def create_custom(self, name: str, config: dict):
        """Create custom weather configuration"""
        self.weather_manager.create_custom_weather(name, config)
        print(f"⚙️ Custom weather '{name}' created")
    
    def help(self):
        """Show help information"""
        self.print_quick_start_guide()
        
        print("\n📚 DETAILED EXAMPLES:")
        print("\n1. Basic weather control:")
        print("   weather.set_weather('rain')          # Immediate rain")
        print("   weather.set_weather('snow')          # Immediate snow")
        
        print("\n2. Weather cycles:")
        print("   weather.start_realistic_cycle()      # Automatic daily cycle")
        print("   weather.start_winter_cycle()         # Winter weather patterns")
        
        print("\n3. Demonstrations:")
        print("   weather.demo()                       # Quick demo")
        print("   asyncio.run(weather.full_demo())     # Full showcase")
        
        print("\n4. Custom weather:")
        print("   config = {")
        print("       'sky_intensity': 30000,")
        print("       'sky_color': (1.0, 0.7, 0.4),")
        print("       'fog_density': 0.1,")
        print("       'wind_strength': 3.0,")
        print("       'visibility': 0.8,")
        print("       'precipitation': None,")
        print("       'cloud_coverage': 0.3")
        print("   }")
        print("   weather.create_custom('sunset', config)")
        
        print("\n5. Integration example:")
        print("   # Check weather and adapt robot behavior")
        print("   status = weather.status()")
        print("   if status['visibility'] < 0.5:")
        print("       robot.slow_down()")
        print("   if status['precipitation']:")
        print("       robot.find_shelter()")

def initialize_weather_system():
    """Initialize and return weather system"""
    try:
        return WeatherSimulationSystem()
    except Exception as e:
        print(f"❌ Failed to initialize weather system: {e}")
        print("\nTroubleshooting tips:")
        print("1. Make sure Isaac Sim is running")
        print("2. Check that all weather files are in the correct directory")
        print("3. Verify Isaac Sim Python environment is properly set up")
        return None

if __name__ == "__main__":
    print("🌦️ Isaac Sim Weather Simulation System")
    print("=" * 45)
    
    # Initialize weather system
    weather = initialize_weather_system()
    
    if weather:
        print("\n✅ Weather system initialized successfully!")
        print("Variable 'weather' is now available for use.")
        print("\nTry: weather.demo() to see a quick demonstration!")
        
        # Optionally start a demo
        choice = input("\nStart quick weather demo? (y/n): ").lower().strip()
        if choice in ['y', 'yes']:
            weather.demo()
    else:
        print("❌ Weather system initialization failed.")

try:
    weather = initialize_weather_system()
    if weather:
        print("🌦️ Weather system available as 'weather' variable")
        print("Try: weather.help() for complete usage guide")
except:
    pass