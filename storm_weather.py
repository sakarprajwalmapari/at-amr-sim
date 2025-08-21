import omni.usd
import omni.kit

def set_storm_weather():
    stage = omni.usd.get_context().get_stage()
    # Add heavy rain particle system
    rain_prim = stage.DefinePrim("/World/Rain", "ParticleSystem")
    rain_prim.GetAttribute("emissionRate").Set(20000)
    rain_prim.GetAttribute("particleSize").Set(0.03)
    rain_prim.GetAttribute("velocity").Set((0, -20, 0))
    # Add fog
    fog_prim = stage.DefinePrim("/World/Fog", "Fog")
    fog_prim.GetAttribute("density").Set(1.0)
    fog_prim.GetAttribute("color").Set((0.5, 0.5, 0.6))
    # Set sky to dark gray
    sky_prim = stage.DefinePrim("/World/Sky", "DomeLight")
    sky_prim.GetAttribute("intensity").Set(5000)
    sky_prim.GetAttribute("color").Set((0.3, 0.3, 0.4))
    # Remove snow if present
    if stage.GetPrimAtPath("/World/Snow").IsValid():
        stage.RemovePrim("/World/Snow")
    print("Storm weather set.")

if __name__ == "__main__":
    set_storm_weather()
