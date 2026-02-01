# Mischwasserberechnung

print("Diese Formel berechnet Mischwassertemperaturen.")
print("Zum Berechnen geben Sie bitte nur Zahlen ein!")
print()
vol_cold_water = input("Kaltwassermenge in l? ")
temp_cold_water = input("Kaltwassertemperatur in °C? ")

vol_warm_water = input("Warmwassermenge in l? ")
temp_warm_water = input("Warmwassertemperatur in °C? ")

# Formel1: Vol_Mischwasser * Temp_Mischwasser = Vol_kalt * Temp_kalt + Vol_warm * Temp_warm

mixed_water = float(vol_cold_water) * float(temp_cold_water) + float(vol_warm_water) * float(temp_warm_water)

vol_mixed_water = float(vol_cold_water) + float(vol_warm_water)
temp_mixed_water = float(mixed_water) / float(vol_mixed_water)

print(f"Die Wassertemperatur der Mischung beträgt {temp_mixed_water:.2f} °C")
print()
input("Zum Schließen Enter drücken")
