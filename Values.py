import math
import random

angle_deg = float(input("Enter angle in degrees: "))

angle_rad = math.radians(angle_deg)

sin_val = math.sin(angle_rad)
cos_val = math.cos(angle_rad)

print(f"sin({angle_deg}°) = {sin_val:.4f}")
print(f"cos({angle_deg}°) = {cos_val:.4f}")

if abs(cos_val) < 1e-9:
    print(f"tan({angle_deg}°) = undefined")
else:
    tan_val = math.tan(angle_rad)
    print(f"tan({angle_deg}°) = {tan_val:.4f}")