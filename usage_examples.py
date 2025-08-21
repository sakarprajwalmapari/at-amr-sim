"""
Weather Simulation Usage Guide and Examples
Simple examples for getting started with weather simulation in Isaac Sim
"""

# Import the weather system
from weather_controller import WeatherController
from weather_demo import launch_weather_demo
import asyncio

def basic_weather_examples():
    """Basic examples of weather control"""
    
    print("🌤️ Weather Simulation - Basic Examples")
    print("=" * 45)
    
    # Create weather controller
    controller = WeatherController()
    
    print("\n1. Setting specific weather types:")
    print("   controller.set_specific_weather('clear')")
    print("   controller.set_specific_weather('rain')")
    print("   controller.set_specific_weather('snow')")
    print("   controller.set_specific_weather('fog')")
    print("   controller.set_specific_weather('storm')")
    
    print("\n2. Starting weather cycles:")
    print("   controller.start_realistic_cycle()    # 24-hour cycle")
    print("   controller.start_seasonal_winter_cycle()  # Winter weather")
    print("   controller.start_storm_sequence()     # Storm approach/departure")
    
    print("\n3. Checking weather status:")
    print("   controller.get_weather_status()")
    
    print("\n4. Controlling cycles:")
    print("   controller.stop_all_cycles()          # Stop all weather")
    print("   controller.random_weather()           # Random weather")
    
    print("\n5. Saving/Loading presets:")
    print("   controller.save_current_weather('my_preset')")
    print("   controller.load_weather_preset('my_preset')")

def quick_start_example():
    """Quick start example"""
    print("\n🚀 Quick Start Example")
    print("=" * 25)
    
    controller = WeatherController()
    
    # Set some weather
    print("Setting stormy weather...")
    controller.set_specific_weather('storm')
    
    # Check status
    print("\nCurrent weather status:")
    controller.get_weather_status()
    
    print("\nWeather set! You should see storm effects in Isaac Sim.")

async def demo_launcher_example():
    """Example of running weather demos"""
    print("\n🎬 Demo Examples")
    print("=" * 20)
    
    print("Running quick weather demonstration...")
    
    # Run a short demo (uncomment to execute)
    # await launch_weather_demo('full')
    
    print("Demo commands:")
    print("- await launch_weather_demo('full')        # Complete showcase")
    print("- await launch_weather_demo('seasonal')    # Seasonal patterns") 
    print("- await launch_weather_demo('extreme')     # Extreme weather")
    print("- await launch_weather_demo('transitions') # Smooth transitions")
    print("- await launch_weather_demo('interactive') # Interactive demo")

def advanced_usage_examples():
    """Advanced usage examples"""
    print("\n🔧 Advanced Usage")
    print("=" * 20)
    
    print("1. Custom weather creation:")
    print("""
    from weather_manager import get_weather_manager
    
    weather_manager = get_weather_manager()
    
    # Create custom sunset weather
    custom_config = {
        "sky_intensity": 30000,
        "sky_color": (1.0, 0.7, 0.4),    # Orange sunset
        "fog_density": 0.1,
        "fog_color": (0.9, 0.7, 0.5),
        "wind_strength": 2.0,
        "visibility": 0.9,
        "precipitation": None,
        "cloud_coverage": 0.2
    }
    
    weather_manager.create_custom_weather("sunset", custom_config)
    """)
    
    print("\n2. Manual particle effects:")
    print("""
    from particle_effects import get_particle_effects
    
    effects = get_particle_effects()
    
    # Create custom rain
    effects.create_rain_particles(intensity=8000, area_size=200.0)
    
    # Create snow
    effects.create_snow_particles(intensity=5000, area_size=150.0)
    
    # Create fog volume
    effects.create_fog_volume(density=0.7, area_size=300.0)
    
    # Clear all effects
    effects.clear_all_particles()
    """)
    
    print("\n3. Weather cycle customization:")
    print("""
    from weather_manager import WeatherType
    
    # Custom weather sequence
    custom_sequence = [
        WeatherType.CLEAR,
        WeatherType.CLOUDY,
        WeatherType.LIGHT_RAIN,
        WeatherType.HEAVY_RAIN,
        WeatherType.CLEAR
    ]
    
    weather_manager.start_weather_cycle(custom_sequence, cycle_duration=30.0)
    """)

def integration_examples():
    """Examples of integrating weather with other systems"""
    print("\n🔗 Integration Examples")
    print("=" * 25)
    
    print("1. Weather-based robot behavior:")
    print("""
    def adapt_robot_behavior_to_weather():
        weather_info = controller.get_weather_status()
        
        if weather_info['visibility'] < 0.5:
            # Reduce robot speed in low visibility
            robot.set_max_speed(0.5)
            robot.enable_cautious_mode()
        
        if weather_info['precipitation']:
            # Seek shelter in rain/snow
            robot.find_shelter()
        
        if weather_info['wind_strength'] > 10:
            # Account for wind in navigation
            robot.adjust_for_wind(weather_info['wind_strength'])
    """)
    
    print("\n2. Sensor simulation adaptation:")
    print("""
    def adjust_sensors_for_weather():
        weather_info = controller.get_weather_status()
        
        # Reduce camera range in fog
        if weather_info['visibility'] < 0.7:
            camera.set_max_range(weather_info['visibility'] * 100)
        
        # Add noise to lidar in precipitation
        if weather_info['precipitation']:
            lidar.add_precipitation_noise(0.1)
        
        # Adjust GPS accuracy in storm
        if controller.get_current_weather() == 'storm':
            gps.set_accuracy_degradation(0.3)
    """)
    
    print("\n3. Scheduled weather changes:")
    print("""
    import schedule
    
    def setup_daily_weather_schedule():
        # Morning: Clear
        schedule.every().day.at("06:00").do(
            lambda: controller.set_specific_weather('clear')
        )
        
        # Afternoon: Partly cloudy
        schedule.every().day.at("14:00").do(
            lambda: controller.set_specific_weather('partly_cloudy')
        )
        
        # Evening: Rain
        schedule.every().day.at("18:00").do(
            lambda: controller.set_specific_weather('rain')
        )
        
        # Night: Clear
        schedule.every().day.at("22:00").do(
            lambda: controller.set_specific_weather('clear')
        )
    """)

def main():
    """Main example function"""
    print("🌦️ Weather Simulation System - Complete Guide")
    print("=" * 55)
    
    # Run all examples
    basic_weather_examples()
    quick_start_example()
    
    print("\nTo run demos:")
    print("asyncio.run(demo_launcher_example())")
    
    advanced_usage_examples()
    integration_examples()
    
    print("\n✅ Weather simulation system ready!")
    print("Start with: controller = WeatherController()")
    print("Then try: controller.quick_weather_demo()")

if __name__ == "__main__":
    main()
