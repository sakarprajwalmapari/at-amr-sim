import omni.usd
import omni.kit

def set_fog_weather():
    stage = omni.usd.get_context().get_stage()
    # Add fog
    fog_prim = stage.DefinePrim("/World/Fog", "Fog")
    fog_prim.GetAttribute("density").Set(0.5)
    fog_prim.GetAttribute("color").Set((0.7, 0.7, 0.8))
    # Set sky to gray
    sky_prim = stage.DefinePrim("/World/Sky", "DomeLight")
    sky_prim.GetAttribute("intensity").Set(10000)
    sky_prim.GetAttribute("color").Set((0.7, 0.7, 0.8))
    # Remove rain and snow if present
    for prim_path in ["/World/Rain", "/World/Snow"]:
        if stage.GetPrimAtPath(prim_path).IsValid():
            stage.RemovePrim(prim_path)
    print("Fog weather set.")

if __name__ == "__main__":
    set_fog_weather()
