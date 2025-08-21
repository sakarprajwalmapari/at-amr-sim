"""
Clear Weather Script - Simple clear weather setup for Isaac Sim
This script has been superseded by the comprehensive weather system.
Use the main weather system for better functionality.
"""

import omni.usd
import omni.kit

def set_clear_weather():
    """Set clear weather using basic approach"""
    # Set sky to clear
    stage = omni.usd.get_context().get_stage()
    sky_prim = stage.DefinePrim("/World/Sky", "DomeLight")
    sky_prim.CreateAttribute("inputs:intensity", 50000)
    sky_prim.CreateAttribute("inputs:color", (1.0, 1.0, 1.0))
    
    # Remove fog and precipitation if present
    for prim_path in ["/World/Fog", "/World/Rain", "/World/Snow"]:
        if stage.GetPrimAtPath(prim_path).IsValid():
            stage.RemovePrim(prim_path)
    
    print("Clear weather set using basic method.")
    print("For advanced weather features, use the main weather system:")
    print("from main import weather")
    print("weather.set_weather('clear')")

if __name__ == "__main__":
    print("⚠️  This is a legacy weather script.")
    print("For the complete weather system, use: python main.py")
    print("Or import: from main import weather")
    print()
    set_clear_weather()
