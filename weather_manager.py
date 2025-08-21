"""
Weather Manager for Isaac Sim
Provides comprehensive weather simulation with realistic effects and smooth transitions
"""

import omni.usd
import omni.kit
import carb
import asyncio
import time
import random
from typing import Dict, List, Tuple, Optional
from enum import Enum

class WeatherType(Enum):
    CLEAR = "clear"
    PARTLY_CLOUDY = "partly_cloudy"
    CLOUDY = "cloudy"
    LIGHT_RAIN = "light_rain"
    HEAVY_RAIN = "heavy_rain"
    DRIZZLE = "drizzle"
    LIGHT_SNOW = "light_snow"
    HEAVY_SNOW = "heavy_snow"
    FOG = "fog"
    STORM = "storm"
    THUNDERSTORM = "thunderstorm"
    MIST = "mist"

class WeatherManager:
    def __init__(self):
        self.stage = omni.usd.get_context().get_stage()
        self.current_weather = WeatherType.CLEAR
        self.weather_cycle_active = False
        self.transition_duration = 5.0  # seconds
        self.cycle_duration = 60.0  # seconds per weather type
        self.weather_effects = {}
        self.wind_system = None
        self.particle_systems = {}
        self.lighting_system = None
        
        # Weather parameters
        self.weather_configs = {
            WeatherType.CLEAR: {
                "sky_intensity": 50000,
                "sky_color": (1.0, 1.0, 1.0),
                "fog_density": 0.0,
                "fog_color": (0.9, 0.9, 0.9),
                "wind_strength": 2.0,
                "visibility": 1.0,
                "precipitation": None,
                "cloud_coverage": 0.1
            },
            WeatherType.PARTLY_CLOUDY: {
                "sky_intensity": 40000,
                "sky_color": (0.9, 0.9, 0.95),
                "fog_density": 0.05,
                "fog_color": (0.85, 0.85, 0.9),
                "wind_strength": 3.0,
                "visibility": 0.9,
                "precipitation": None,
                "cloud_coverage": 0.4
            },
            WeatherType.CLOUDY: {
                "sky_intensity": 25000,
                "sky_color": (0.7, 0.7, 0.8),
                "fog_density": 0.1,
                "fog_color": (0.8, 0.8, 0.85),
                "wind_strength": 4.0,
                "visibility": 0.8,
                "precipitation": None,
                "cloud_coverage": 0.8
            },
            WeatherType.DRIZZLE: {
                "sky_intensity": 20000,
                "sky_color": (0.6, 0.6, 0.7),
                "fog_density": 0.2,
                "fog_color": (0.7, 0.7, 0.75),
                "wind_strength": 3.0,
                "visibility": 0.7,
                "precipitation": {"type": "rain", "intensity": 2000, "size": 0.01, "speed": -3},
                "cloud_coverage": 0.9
            },
            WeatherType.LIGHT_RAIN: {
                "sky_intensity": 18000,
                "sky_color": (0.55, 0.55, 0.65),
                "fog_density": 0.25,
                "fog_color": (0.65, 0.65, 0.7),
                "wind_strength": 5.0,
                "visibility": 0.6,
                "precipitation": {"type": "rain", "intensity": 5000, "size": 0.02, "speed": -8},
                "cloud_coverage": 0.95
            },
            WeatherType.HEAVY_RAIN: {
                "sky_intensity": 12000,
                "sky_color": (0.4, 0.4, 0.5),
                "fog_density": 0.4,
                "fog_color": (0.5, 0.5, 0.55),
                "wind_strength": 8.0,
                "visibility": 0.4,
                "precipitation": {"type": "rain", "intensity": 15000, "size": 0.03, "speed": -15},
                "cloud_coverage": 1.0
            },
            WeatherType.LIGHT_SNOW: {
                "sky_intensity": 15000,
                "sky_color": (0.8, 0.8, 0.9),
                "fog_density": 0.15,
                "fog_color": (0.9, 0.9, 0.95),
                "wind_strength": 2.0,
                "visibility": 0.7,
                "precipitation": {"type": "snow", "intensity": 3000, "size": 0.05, "speed": -2},
                "cloud_coverage": 0.8
            },
            WeatherType.HEAVY_SNOW: {
                "sky_intensity": 8000,
                "sky_color": (0.7, 0.7, 0.8),
                "fog_density": 0.3,
                "fog_color": (0.8, 0.8, 0.85),
                "wind_strength": 6.0,
                "visibility": 0.3,
                "precipitation": {"type": "snow", "intensity": 8000, "size": 0.08, "speed": -4},
                "cloud_coverage": 1.0
            },
            WeatherType.FOG: {
                "sky_intensity": 10000,
                "sky_color": (0.6, 0.6, 0.7),
                "fog_density": 0.8,
                "fog_color": (0.7, 0.7, 0.75),
                "wind_strength": 1.0,
                "visibility": 0.2,
                "precipitation": None,
                "cloud_coverage": 0.9
            },
            WeatherType.STORM: {
                "sky_intensity": 5000,
                "sky_color": (0.3, 0.3, 0.4),
                "fog_density": 0.6,
                "fog_color": (0.4, 0.4, 0.45),
                "wind_strength": 12.0,
                "visibility": 0.2,
                "precipitation": {"type": "rain", "intensity": 25000, "size": 0.04, "speed": -25},
                "cloud_coverage": 1.0
            },
            WeatherType.THUNDERSTORM: {
                "sky_intensity": 3000,
                "sky_color": (0.2, 0.2, 0.3),
                "fog_density": 0.7,
                "fog_color": (0.3, 0.3, 0.35),
                "wind_strength": 15.0,
                "visibility": 0.15,
                "precipitation": {"type": "rain", "intensity": 30000, "size": 0.05, "speed": -30},
                "cloud_coverage": 1.0,
                "lightning": True
            },
            WeatherType.MIST: {
                "sky_intensity": 25000,
                "sky_color": (0.8, 0.8, 0.85),
                "fog_density": 0.4,
                "fog_color": (0.8, 0.8, 0.85),
                "wind_strength": 1.5,
                "visibility": 0.5,
                "precipitation": None,
                "cloud_coverage": 0.6
            }
        }
        
        self._setup_weather_systems()
    
    def _setup_weather_systems(self):
        """Initialize weather systems"""
        try:
            # Create weather root prim
            weather_root = self.stage.DefinePrim("/World/Weather", "Xform")
            
            # Setup sky/lighting system
            self._setup_lighting_system()
            
            # Setup fog system
            self._setup_fog_system()
            
            # Setup wind system
            self._setup_wind_system()
            
            print("Weather systems initialized successfully")
        except Exception as e:
            print(f"Error setting up weather systems: {e}")
    
    def _setup_lighting_system(self):
        """Setup lighting and sky system"""
        # Create dome light for sky
        sky_prim = self.stage.DefinePrim("/World/Weather/Sky", "DomeLight")
        sky_prim.CreateAttribute("inputs:intensity", 50000)
        sky_prim.CreateAttribute("inputs:color", (1.0, 1.0, 1.0))
        sky_prim.CreateAttribute("inputs:texture:file", "")
        self.lighting_system = sky_prim
    
    def _setup_fog_system(self):
        """Setup fog/atmosphere system"""
        # Create volume for fog
        fog_prim = self.stage.DefinePrim("/World/Weather/Fog", "Volume")
        fog_prim.CreateAttribute("density", 0.0)
        fog_prim.CreateAttribute("albedo", (0.9, 0.9, 0.9))
        self.weather_effects["fog"] = fog_prim
    
    def _setup_wind_system(self):
        """Setup wind force system"""
        wind_prim = self.stage.DefinePrim("/World/Weather/Wind", "PhysicsScene")
        wind_prim.CreateAttribute("physics:gravityDirection", (0.0, -1.0, 0.0))
        wind_prim.CreateAttribute("physics:gravityMagnitude", 981.0)
        self.wind_system = wind_prim
    
    def _create_particle_system(self, weather_type: str, config: dict):
        """Create particle system for precipitation"""
        if not config:
            return None
            
        particle_path = f"/World/Weather/Particles_{weather_type}"
        
        # Remove existing particle system
        if self.stage.GetPrimAtPath(particle_path):
            self.stage.RemovePrim(particle_path)
        
        # Create new particle system
        particle_prim = self.stage.DefinePrim(particle_path, "Points")
        
        # Set particle properties
        particle_prim.CreateAttribute("points", [])
        particle_prim.CreateAttribute("velocities", [])
        particle_prim.CreateAttribute("widths", [config["size"]] * config["intensity"])
        
        return particle_prim
    
    def set_weather(self, weather_type: WeatherType, transition_time: float = 0.0):
        """Set weather to specific type with optional transition"""
        if weather_type not in self.weather_configs:
            print(f"Unknown weather type: {weather_type}")
            return
        
        config = self.weather_configs[weather_type]
        
        if transition_time > 0:
            asyncio.create_task(self._smooth_transition(weather_type, transition_time))
        else:
            self._apply_weather_immediately(weather_type, config)
        
        self.current_weather = weather_type
        print(f"Weather set to: {weather_type.value}")
    
    def _apply_weather_immediately(self, weather_type: WeatherType, config: dict):
        """Apply weather settings immediately"""
        try:
            # Update sky/lighting
            if self.lighting_system:
                self.lighting_system.GetAttribute("inputs:intensity").Set(config["sky_intensity"])
                self.lighting_system.GetAttribute("inputs:color").Set(config["sky_color"])
            
            # Update fog
            if "fog" in self.weather_effects:
                fog_prim = self.weather_effects["fog"]
                fog_prim.GetAttribute("density").Set(config["fog_density"])
                fog_prim.GetAttribute("albedo").Set(config["fog_color"])
            
            # Handle precipitation
            self._clear_precipitation()
            if config["precipitation"]:
                self._create_particle_system(weather_type.value, config["precipitation"])
            
            # Special effects for thunderstorm
            if weather_type == WeatherType.THUNDERSTORM and config.get("lightning"):
                self._create_lightning_effects()
            
        except Exception as e:
            print(f"Error applying weather: {e}")
    
    async def _smooth_transition(self, target_weather: WeatherType, duration: float):
        """Smoothly transition between weather types"""
        start_config = self.weather_configs[self.current_weather]
        target_config = self.weather_configs[target_weather]
        
        steps = int(duration * 30)  # 30 FPS
        step_duration = duration / steps
        
        for step in range(steps + 1):
            t = step / steps  # Interpolation factor (0 to 1)
            
            # Interpolate sky intensity
            sky_intensity = self._lerp(start_config["sky_intensity"], 
                                     target_config["sky_intensity"], t)
            
            # Interpolate sky color
            sky_color = tuple(self._lerp(start_config["sky_color"][i], 
                                       target_config["sky_color"][i], t) 
                            for i in range(3))
            
            # Interpolate fog density
            fog_density = self._lerp(start_config["fog_density"], 
                                   target_config["fog_density"], t)
            
            # Apply interpolated values
            if self.lighting_system:
                self.lighting_system.GetAttribute("inputs:intensity").Set(sky_intensity)
                self.lighting_system.GetAttribute("inputs:color").Set(sky_color)
            
            if "fog" in self.weather_effects:
                self.weather_effects["fog"].GetAttribute("density").Set(fog_density)
            
            await asyncio.sleep(step_duration)
        
        # Apply final precipitation effects
        self._clear_precipitation()
        if target_config["precipitation"]:
            self._create_particle_system(target_weather.value, target_config["precipitation"])
    
    def _lerp(self, start: float, end: float, t: float) -> float:
        """Linear interpolation"""
        return start + (end - start) * t
    
    def _clear_precipitation(self):
        """Clear all precipitation effects"""
        precipitation_paths = [
            "/World/Weather/Particles_rain",
            "/World/Weather/Particles_snow",
            "/World/Weather/Particles_drizzle"
        ]
        
        for path in precipitation_paths:
            if self.stage.GetPrimAtPath(path):
                self.stage.RemovePrim(path)
    
    def _create_lightning_effects(self):
        """Create lightning effects for thunderstorms"""
        # Create lightning flash light
        lightning_prim = self.stage.DefinePrim("/World/Weather/Lightning", "SphereLight")
        lightning_prim.CreateAttribute("inputs:intensity", 100000)
        lightning_prim.CreateAttribute("inputs:color", (0.9, 0.9, 1.0))
        lightning_prim.CreateAttribute("inputs:radius", 10000)
        
        # Schedule lightning flashes
        asyncio.create_task(self._lightning_animation())
    
    async def _lightning_animation(self):
        """Animate lightning flashes"""
        lightning_prim = self.stage.GetPrimAtPath("/World/Weather/Lightning")
        if not lightning_prim:
            return
        
        while self.current_weather == WeatherType.THUNDERSTORM:
            # Random delay between flashes
            await asyncio.sleep(random.uniform(2, 8))
            
            # Flash on
            lightning_prim.GetAttribute("inputs:intensity").Set(100000)
            await asyncio.sleep(0.1)
            
            # Flash off
            lightning_prim.GetAttribute("inputs:intensity").Set(0)
            await asyncio.sleep(0.05)
            
            # Secondary flash
            lightning_prim.GetAttribute("inputs:intensity").Set(80000)
            await asyncio.sleep(0.05)
            
            # Off
            lightning_prim.GetAttribute("inputs:intensity").Set(0)
    
    def start_weather_cycle(self, weather_sequence: Optional[List[WeatherType]] = None,
                          cycle_duration: float = 60.0):
        """Start automatic weather cycling"""
        if weather_sequence is None:
            weather_sequence = [
                WeatherType.CLEAR,
                WeatherType.PARTLY_CLOUDY,
                WeatherType.CLOUDY,
                WeatherType.LIGHT_RAIN,
                WeatherType.HEAVY_RAIN,
                WeatherType.STORM,
                WeatherType.FOG,
                WeatherType.CLEAR
            ]
        
        self.weather_cycle_active = True
        self.cycle_duration = cycle_duration
        asyncio.create_task(self._weather_cycle_loop(weather_sequence))
    
    async def _weather_cycle_loop(self, weather_sequence: List[WeatherType]):
        """Run the weather cycle loop"""
        cycle_index = 0
        
        while self.weather_cycle_active:
            current_weather = weather_sequence[cycle_index]
            next_weather = weather_sequence[(cycle_index + 1) % len(weather_sequence)]
            
            print(f"Cycling to weather: {current_weather.value}")
            self.set_weather(current_weather, self.transition_duration)
            
            # Wait for cycle duration minus transition time
            await asyncio.sleep(self.cycle_duration - self.transition_duration)
            
            cycle_index = (cycle_index + 1) % len(weather_sequence)
    
    def stop_weather_cycle(self):
        """Stop the weather cycle"""
        self.weather_cycle_active = False
        print("Weather cycle stopped")
    
    def get_current_weather(self) -> WeatherType:
        """Get current weather type"""
        return self.current_weather
    
    def get_weather_info(self) -> dict:
        """Get detailed information about current weather"""
        config = self.weather_configs[self.current_weather]
        return {
            "type": self.current_weather.value,
            "visibility": config["visibility"],
            "wind_strength": config["wind_strength"],
            "cloud_coverage": config["cloud_coverage"],
            "precipitation": config["precipitation"] is not None
        }
    
    def randomize_weather(self):
        """Set random weather"""
        weather_types = list(WeatherType)
        random_weather = random.choice(weather_types)
        self.set_weather(random_weather, self.transition_duration)
    
    def create_custom_weather(self, name: str, config: dict):
        """Create custom weather configuration"""
        # Validate config
        required_keys = ["sky_intensity", "sky_color", "fog_density", "fog_color", 
                        "wind_strength", "visibility", "cloud_coverage"]
        
        for key in required_keys:
            if key not in config:
                raise ValueError(f"Missing required config key: {key}")
        
        # Add to weather configs (as string since we can't add to enum)
        self.weather_configs[name] = config
        print(f"Custom weather '{name}' created")
    
    def save_weather_preset(self, filename: str):
        """Save current weather configuration to file"""
        import json
        config = {
            "current_weather": self.current_weather.value,
            "weather_configs": {k.value if hasattr(k, 'value') else k: v 
                              for k, v in self.weather_configs.items()}
        }
        
        with open(f"/home/sakarws03/isaacsim/weather_simulations/{filename}.json", "w") as f:
            json.dump(config, f, indent=2)
        
        print(f"Weather preset saved to {filename}.json")
    
    def load_weather_preset(self, filename: str):
        """Load weather configuration from file"""
        import json
        
        try:
            with open(f"/home/sakarws03/isaacsim/weather_simulations/{filename}.json", "r") as f:
                config = json.load(f)
            
            # Load current weather
            weather_name = config["current_weather"]
            weather_type = WeatherType(weather_name)
            self.set_weather(weather_type)
            
            print(f"Weather preset loaded from {filename}.json")
        except Exception as e:
            print(f"Error loading weather preset: {e}")

# Global weather manager instance
_weather_manager = None

def get_weather_manager() -> WeatherManager:
    """Get global weather manager instance"""
    global _weather_manager
    if _weather_manager is None:
        _weather_manager = WeatherManager()
    return _weather_manager
