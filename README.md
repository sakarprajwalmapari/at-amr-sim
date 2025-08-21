# Weather Simulation System for Isaac Sim

A comprehensive weather simulation system for Isaac Sim that provides realistic weather effects, smooth transitions, and easy-to-use weather cycles.

## 🌦️ Features

- **12+ Weather Types**: Clear, cloudy, rain, snow, fog, storms, thunderstorms, and more
- **Smooth Transitions**: Gradual weather changes with customizable duration
- **Weather Cycles**: Automated weather patterns (daily, seasonal, storm sequences)
- **Particle Effects**: Realistic rain, snow, hail, and dust storm particles
- **Advanced Lighting**: Dynamic sky and lighting adjustments for each weather type
- **Easy Integration**: Simple API for controlling weather in your simulations
- **Custom Weather**: Create your own weather configurations
- **Presets**: Save and load weather configurations

## 📁 File Structure

```
weather_simulations/
├── weather_manager.py      # Core weather management system
├── weather_controller.py   # Easy-to-use weather control interface
├── particle_effects.py    # Advanced particle systems for weather effects
├── weather_demo.py        # Comprehensive demonstration system
├── usage_examples.py      # Usage guide and examples
├── README.md              # This file
└── presets/               # Saved weather presets (created when used)
```

## 🚀 Quick Start

### Basic Weather Control

```python
from weather_controller import WeatherController

# Create weather controller
controller = WeatherController()

# Set specific weather
controller.set_specific_weather('rain')
controller.set_specific_weather('snow')
controller.set_specific_weather('storm')

# Check current weather
controller.get_weather_status()

# Start automatic weather cycle
controller.start_realistic_cycle()

# Stop all weather effects
controller.stop_all_cycles()
```

### Running Demonstrations

```python
import asyncio
from weather_demo import launch_weather_demo

# Run complete weather showcase
asyncio.run(launch_weather_demo('full'))

# Run seasonal patterns demo
asyncio.run(launch_weather_demo('seasonal'))

# Run extreme weather demo
asyncio.run(launch_weather_demo('extreme'))
```

## 🌈 Available Weather Types

| Weather Type | Description | Effects |
|-------------|-------------|---------|
| `clear` | Sunny, clear skies | Bright lighting, minimal fog |
| `partly_cloudy` | Some clouds | Moderate lighting, light clouds |
| `cloudy` | Overcast conditions | Reduced lighting, heavy clouds |
| `drizzle` | Light precipitation | Fine particle effects, mist |
| `light_rain` | Steady light rain | Rain particles, reduced visibility |
| `heavy_rain` | Intense rainfall | Dense rain particles, poor visibility |
| `storm` | Severe weather | Heavy rain, strong winds, dark skies |
| `thunderstorm` | Extreme conditions | Lightning effects, torrential rain |
| `fog` | Dense fog | Very low visibility, atmospheric effects |
| `mist` | Light fog | Moderate visibility reduction |
| `light_snow` | Gentle snowfall | Snow particles, winter atmosphere |
| `heavy_snow` | Blizzard conditions | Dense snow, very low visibility |

## 🔄 Weather Cycles

### Realistic Daily Cycle
Simulates a realistic 24-hour weather progression:
- Morning: Clear
- Late Morning: Partly Cloudy
- Afternoon: Cloudy
- Late Afternoon: Light Rain
- Evening: Heavy Rain
- Night: Storm
- Late Night: Fog
- Early Morning: Mist

### Seasonal Cycles
- **Spring**: Mild weather with occasional rain
- **Summer**: Clear days with afternoon thunderstorms
- **Autumn**: Increasing clouds and rain
- **Winter**: Snow and cold conditions

### Storm Sequences
Realistic storm approach and departure patterns.

## 🎮 Advanced Usage

### Custom Weather Creation

```python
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
```

### Manual Particle Effects

```python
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
```

### Custom Weather Cycles

```python
from weather_manager import WeatherType

# Define custom sequence
custom_sequence = [
    WeatherType.CLEAR,
    WeatherType.CLOUDY,
    WeatherType.LIGHT_RAIN,
    WeatherType.HEAVY_RAIN,
    WeatherType.CLEAR
]

# Start cycle with 30-second intervals
weather_manager.start_weather_cycle(custom_sequence, cycle_duration=30.0)
```

## 🔧 Integration Examples

### Robot Behavior Adaptation

```python
def adapt_robot_to_weather():
    weather_info = controller.get_weather_status()
    
    if weather_info['visibility'] < 0.5:
        robot.set_max_speed(0.5)  # Slow down in low visibility
    
    if weather_info['precipitation']:
        robot.find_shelter()  # Seek shelter in rain/snow
    
    if weather_info['wind_strength'] > 10:
        robot.adjust_for_wind(weather_info['wind_strength'])
```

### Sensor Simulation

```python
def adjust_sensors_for_weather():
    weather_info = controller.get_weather_status()
    
    # Reduce camera range in fog
    if weather_info['visibility'] < 0.7:
        camera.set_max_range(weather_info['visibility'] * 100)
    
    # Add noise to sensors in precipitation
    if weather_info['precipitation']:
        lidar.add_precipitation_noise(0.1)
        camera.add_weather_effects()
```

## 💾 Saving and Loading Presets

```python
# Save current weather configuration
controller.save_current_weather('my_storm_preset')

# Load saved configuration
controller.load_weather_preset('my_storm_preset')
```

## 🎬 Demo System

The weather system includes a comprehensive demo system:

### Available Demos

1. **Full Showcase** (`'full'`): Complete demonstration of all weather types
2. **Seasonal Patterns** (`'seasonal'`): Four-season weather cycles
3. **Extreme Weather** (`'extreme'`): Severe weather conditions
4. **Transition Effects** (`'transitions'`): Smooth weather transitions
5. **Interactive Control** (`'interactive'`): Interactive weather control

### Running Demos

```python
import asyncio
from weather_demo import launch_weather_demo

# Run any demo
asyncio.run(launch_weather_demo('full'))
```

## 🛠️ Configuration

### Weather Parameters

Each weather type is defined by:
- `sky_intensity`: Lighting brightness (0-100000)
- `sky_color`: RGB color values (0.0-1.0)
- `fog_density`: Fog thickness (0.0-1.0)
- `fog_color`: Fog color RGB
- `wind_strength`: Wind force (0.0-20.0)
- `visibility`: Visibility range (0.0-1.0)
- `precipitation`: Rain/snow configuration
- `cloud_coverage`: Cloud density (0.0-1.0)

### Transition Settings

- `transition_duration`: Time for smooth weather changes
- `cycle_duration`: Time each weather type lasts in cycles

## 🔍 Monitoring and Debugging

### Weather Status Information

```python
# Get detailed weather information
weather_info = controller.get_weather_status()

print(f"Current Weather: {weather_info['type']}")
print(f"Visibility: {weather_info['visibility']*100:.0f}%")
print(f"Wind Strength: {weather_info['wind_strength']:.1f}")
print(f"Cloud Coverage: {weather_info['cloud_coverage']*100:.0f}%")
print(f"Precipitation: {'Yes' if weather_info['precipitation'] else 'No'}")
```

## 🎯 Best Practices

1. **Start Simple**: Begin with basic weather types before using advanced features
2. **Use Transitions**: Always use transition times for realistic weather changes
3. **Monitor Performance**: Particle effects can impact performance - adjust intensity as needed
4. **Save Presets**: Save weather configurations you like for reuse
5. **Test Integration**: Test how weather affects your robots/sensors
6. **Use Cycles**: Automated cycles provide dynamic, realistic environments

## 🐛 Troubleshooting

### Common Issues

1. **Weather not changing**: Check if Isaac Sim is running and stage is accessible
2. **Poor performance**: Reduce particle intensity or area size
3. **No effects visible**: Ensure camera is positioned to see weather effects
4. **Transitions not smooth**: Increase transition duration

### Debug Information

```python
# Check active particle systems
from particle_effects import get_particle_effects
effects = get_particle_effects()
print("Active systems:", effects.get_active_systems())

# Check current weather
current = controller.weather_manager.get_current_weather()
print("Current weather:", current.value)
```

## 📈 Performance Optimization

- Adjust particle intensity based on scene requirements
- Use smaller area sizes for localized effects
- Reduce transition frequency for better performance
- Clear unused particle systems regularly

## 🤝 Contributing

Feel free to extend the weather system with:
- New weather types
- Additional particle effects
- Custom transition patterns
- Integration examples

## 📄 License

This weather simulation system is designed for use with Isaac Sim and follows the same licensing terms.

---

**Happy Weather Simulation! 🌦️**

For questions or issues, check the usage examples or refer to the demo system for working examples.
