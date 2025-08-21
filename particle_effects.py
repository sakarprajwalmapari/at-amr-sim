"""
Advanced Particle Effects for Weather Simulation
Provides realistic particle systems for rain, snow, and other weather effects
"""

import omni.usd
import omni.kit
import random
import math
from typing import List, Tuple

class ParticleWeatherEffects:
    def __init__(self):
        self.stage = omni.usd.get_context().get_stage()
        self.active_systems = {}
        
    def create_rain_particles(self, intensity: int = 5000, area_size: float = 100.0):
        """Create realistic rain particle system"""
        particle_path = "/World/Weather/RainParticles"
        
        # Remove existing system
        if self.stage.GetPrimAtPath(particle_path):
            self.stage.RemovePrim(particle_path)
        
        # Create particle system
        particle_prim = self.stage.DefinePrim(particle_path, "Points")
        
        # Generate rain particle positions
        points = []
        velocities = []
        widths = []
        
        for _ in range(intensity):
            # Random position in area
            x = random.uniform(-area_size/2, area_size/2)
            y = random.uniform(50, 100)  # Height above ground
            z = random.uniform(-area_size/2, area_size/2)
            
            points.append((x, y, z))
            
            # Rain falls downward with slight wind variation
            vel_x = random.uniform(-1, 1)
            vel_y = random.uniform(-15, -8)  # Falling speed
            vel_z = random.uniform(-0.5, 0.5)
            
            velocities.append((vel_x, vel_y, vel_z))
            widths.append(random.uniform(0.01, 0.03))
        
        # Set attributes
        particle_prim.CreateAttribute("points", points)
        particle_prim.CreateAttribute("velocities", velocities)
        particle_prim.CreateAttribute("widths", widths)
        
        # Add material for rain
        material_path = "/World/Weather/RainMaterial"
        material_prim = self.stage.DefinePrim(material_path, "Material")
        
        self.active_systems["rain"] = particle_prim
        return particle_prim
    
    def create_snow_particles(self, intensity: int = 3000, area_size: float = 100.0):
        """Create realistic snow particle system"""
        particle_path = "/World/Weather/SnowParticles"
        
        # Remove existing system
        if self.stage.GetPrimAtPath(particle_path):
            self.stage.RemovePrim(particle_path)
        
        # Create particle system
        particle_prim = self.stage.DefinePrim(particle_path, "Points")
        
        # Generate snow particle positions
        points = []
        velocities = []
        widths = []
        
        for _ in range(intensity):
            # Random position in area
            x = random.uniform(-area_size/2, area_size/2)
            y = random.uniform(30, 80)  # Height above ground
            z = random.uniform(-area_size/2, area_size/2)
            
            points.append((x, y, z))
            
            # Snow falls slower with more drift
            vel_x = random.uniform(-2, 2)
            vel_y = random.uniform(-3, -1)  # Slower falling speed
            vel_z = random.uniform(-1, 1)
            
            velocities.append((vel_x, vel_y, vel_z))
            widths.append(random.uniform(0.05, 0.12))  # Larger flakes
        
        # Set attributes
        particle_prim.CreateAttribute("points", points)
        particle_prim.CreateAttribute("velocities", velocities)
        particle_prim.CreateAttribute("widths", widths)
        
        # Add material for snow
        material_path = "/World/Weather/SnowMaterial"
        material_prim = self.stage.DefinePrim(material_path, "Material")
        
        self.active_systems["snow"] = particle_prim
        return particle_prim
    
    def create_fog_volume(self, density: float = 0.5, area_size: float = 200.0):
        """Create volumetric fog effect"""
        fog_path = "/World/Weather/FogVolume"
        
        # Remove existing fog
        if self.stage.GetPrimAtPath(fog_path):
            self.stage.RemovePrim(fog_path)
        
        # Create fog volume
        fog_prim = self.stage.DefinePrim(fog_path, "Cube")
        
        # Set fog properties
        fog_prim.CreateAttribute("size", area_size)
        fog_prim.CreateAttribute("xformOp:translate", (0, 10, 0))  # Position above ground
        
        # Add volume material
        material_path = "/World/Weather/FogMaterial"
        material_prim = self.stage.DefinePrim(material_path, "Material")
        
        self.active_systems["fog"] = fog_prim
        return fog_prim
    
    def create_wind_effect(self, strength: float = 5.0):
        """Create wind effect on particles and objects"""
        wind_path = "/World/Weather/WindForce"
        
        # Create wind force field
        wind_prim = self.stage.DefinePrim(wind_path, "PhysicsScene")
        
        # Set wind properties
        wind_direction = (strength * 0.7, 0, strength * 0.3)  # Diagonal wind
        wind_prim.CreateAttribute("physics:windDirection", wind_direction)
        wind_prim.CreateAttribute("physics:windStrength", strength)
        
        self.active_systems["wind"] = wind_prim
        return wind_prim
    
    def create_lightning_system(self):
        """Create lightning effects for thunderstorms"""
        lightning_path = "/World/Weather/LightningSystem"
        
        # Create lightning light
        lightning_prim = self.stage.DefinePrim(lightning_path, "SphereLight")
        lightning_prim.CreateAttribute("inputs:intensity", 0)  # Start off
        lightning_prim.CreateAttribute("inputs:color", (0.9, 0.9, 1.0))
        lightning_prim.CreateAttribute("inputs:radius", 1000)
        lightning_prim.CreateAttribute("xformOp:translate", (0, 100, 0))
        
        self.active_systems["lightning"] = lightning_prim
        return lightning_prim
    
    def animate_lightning(self, duration: float = 0.2):
        """Animate lightning flash"""
        if "lightning" not in self.active_systems:
            self.create_lightning_system()
        
        lightning_prim = self.active_systems["lightning"]
        
        # Flash sequence
        flash_sequence = [
            (0.1, 100000),  # Main flash
            (0.05, 0),      # Off
            (0.03, 80000),  # Secondary flash
            (0.02, 0),      # Off
        ]
        
        # This would need to be implemented with proper animation framework
        # For now, just set intensity
        lightning_prim.GetAttribute("inputs:intensity").Set(100000)
    
    def create_hail_particles(self, intensity: int = 2000, area_size: float = 100.0):
        """Create hail particle system"""
        particle_path = "/World/Weather/HailParticles"
        
        # Remove existing system
        if self.stage.GetPrimAtPath(particle_path):
            self.stage.RemovePrim(particle_path)
        
        # Create particle system
        particle_prim = self.stage.DefinePrim(particle_path, "Points")
        
        # Generate hail particle positions
        points = []
        velocities = []
        widths = []
        
        for _ in range(intensity):
            # Random position in area
            x = random.uniform(-area_size/2, area_size/2)
            y = random.uniform(40, 90)  # Height above ground
            z = random.uniform(-area_size/2, area_size/2)
            
            points.append((x, y, z))
            
            # Hail falls fast and straight
            vel_x = random.uniform(-0.5, 0.5)
            vel_y = random.uniform(-25, -15)  # Fast falling speed
            vel_z = random.uniform(-0.5, 0.5)
            
            velocities.append((vel_x, vel_y, vel_z))
            widths.append(random.uniform(0.03, 0.08))  # Hail size
        
        # Set attributes
        particle_prim.CreateAttribute("points", points)
        particle_prim.CreateAttribute("velocities", velocities)
        particle_prim.CreateAttribute("widths", widths)
        
        self.active_systems["hail"] = particle_prim
        return particle_prim
    
    def create_dust_storm(self, intensity: int = 8000, area_size: float = 150.0):
        """Create dust storm particle system"""
        particle_path = "/World/Weather/DustParticles"
        
        # Remove existing system
        if self.stage.GetPrimAtPath(particle_path):
            self.stage.RemovePrim(particle_path)
        
        # Create particle system
        particle_prim = self.stage.DefinePrim(particle_path, "Points")
        
        # Generate dust particle positions
        points = []
        velocities = []
        widths = []
        
        for _ in range(intensity):
            # Random position in area
            x = random.uniform(-area_size/2, area_size/2)
            y = random.uniform(0, 30)  # Low to ground
            z = random.uniform(-area_size/2, area_size/2)
            
            points.append((x, y, z))
            
            # Dust moves horizontally with wind
            vel_x = random.uniform(5, 15)  # Strong horizontal movement
            vel_y = random.uniform(-1, 2)  # Slight vertical movement
            vel_z = random.uniform(-2, 2)
            
            velocities.append((vel_x, vel_y, vel_z))
            widths.append(random.uniform(0.02, 0.06))
        
        # Set attributes
        particle_prim.CreateAttribute("points", points)
        particle_prim.CreateAttribute("velocities", velocities)
        particle_prim.CreateAttribute("widths", widths)
        
        self.active_systems["dust"] = particle_prim
        return particle_prim
    
    def clear_all_particles(self):
        """Clear all active particle systems"""
        particle_paths = [
            "/World/Weather/RainParticles",
            "/World/Weather/SnowParticles",
            "/World/Weather/HailParticles",
            "/World/Weather/DustParticles",
            "/World/Weather/FogVolume",
            "/World/Weather/WindForce",
            "/World/Weather/LightningSystem"
        ]
        
        for path in particle_paths:
            if self.stage.GetPrimAtPath(path):
                self.stage.RemovePrim(path)
        
        self.active_systems.clear()
        print("All particle effects cleared")
    
    def get_active_systems(self) -> List[str]:
        """Get list of currently active particle systems"""
        return list(self.active_systems.keys())

# Global particle effects instance
_particle_effects = None

def get_particle_effects() -> ParticleWeatherEffects:
    """Get global particle effects instance"""
    global _particle_effects
    if _particle_effects is None:
        _particle_effects = ParticleWeatherEffects()
    return _particle_effects
