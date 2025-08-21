import omni.usd
import omni.kit

def set_snow_weather():
    stage = omni.usd.get_context().get_stage()
    # Add snow particle system
    snow_prim = stage.DefinePrim("/World/Snow", "ParticleSystem")
    snow_prim.GetAttribute("emissionRate").Set(5000)
    snow_prim.GetAttribute("particleSize").Set(0.05)
    snow_prim.GetAttribute("velocity").Set((0, -2, 0))
    # Set sky to cloudy
    sky_prim = stage.DefinePrim("/World/Sky", "DomeLight")
    sky_prim.GetAttribute("intensity").Set(15000)
    sky_prim.GetAttribute("color").Set((0.8, 0.8, 0.9))
    # Remove fog and rain if present
    for prim_path in ["/World/Fog", "/World/Rain"]:
        if stage.GetPrimAtPath(prim_path).IsValid():
            stage.RemovePrim(prim_path)
    print("Snow weather set.")

if __name__ == "__main__":
    set_snow_weather()
