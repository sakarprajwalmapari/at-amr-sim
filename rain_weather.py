import omni.usd
import omni.kit

def set_rain_weather():
    stage = omni.usd.get_context().get_stage()
    # Add rain particle system
    rain_prim = stage.DefinePrim("/World/Rain", "ParticleSystem")
    rain_prim.GetAttribute("emissionRate").Set(10000)
    rain_prim.GetAttribute("particleSize").Set(0.02)
    rain_prim.GetAttribute("velocity").Set((0, -10, 0))
    # Set sky to overcast
    sky_prim = stage.DefinePrim("/World/Sky", "DomeLight")
    sky_prim.GetAttribute("intensity").Set(20000)
    sky_prim.GetAttribute("color").Set((0.6, 0.6, 0.7))
    # Remove fog and snow if present
    for prim_path in ["/World/Fog", "/World/Snow"]:
        if stage.GetPrimAtPath(prim_path).IsValid():
            stage.RemovePrim(prim_path)
    print("Rain weather set.")

if __name__ == "__main__":
    set_rain_weather()
