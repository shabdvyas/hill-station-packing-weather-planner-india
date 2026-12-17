"""Hill station packing planner."""
def temp_at_altitude(base_temp,altitude_m):
    return base_temp-6.5*altitude_m/1000  # lapse rate
def packing(altitude_m,season):
    items=["Trekking shoes (broken in)","Reusable water bottle","Power bank","Sunscreen SPF 50"]
    if altitude_m>2000: items+=["Thermal inner set","Down/fleece jacket","Woollen cap + gloves"]
    elif altitude_m>1200: items+=["Light fleece","Full-sleeve layers"]
    if season=="monsoon": items+=["Rain jacket + backpack cover","Quick-dry clothes","Anti-leech socks"]
    if season=="winter": items+=["Extra socks x3","Lip balm + moisturiser","Hand warmers"]
    return items
def main():
    for place,alt,base in [("Manali",2050,32),("Darjeeling",2042,30),("Munnar",1600,33),("Leh",3500,30)]:
        print(f"{place:<12} {alt}m  plains {base}C -> hill approx {temp_at_altitude(base,alt):.0f}C")
    print("\nManali in winter packing:")
    for i in packing(2050,"winter"): print(" -",i)
    print("\nAbove 3000m: ascend slowly, hydrate, watch for altitude sickness.")
if __name__=="__main__": main()
