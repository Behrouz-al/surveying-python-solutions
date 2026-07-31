#This code is for the fourteenth question in the fourth chapter of DR.Mashhadi's book (4-14)
import numpy as np
# even though the Design matrix B is correct and has a rank of 4, it seems that I have made a mistake somewhere and can't find it because the vector of corrections is abnormally big.

B = np.array([
    [1,0,0,0,0,1,0,1],
    [-1,1,0,1,1,0,0,0],
    [0, 0, -1, 1, 0, 1, 1, 0]  ,
    [0,1,0,1,0,1,0,1]
])


l = np.array([
    22 + 1/60 + 42.51/3600,
    38 + 46/60 + 13.71/3600,
    57 + 8/60 + 57.1/3600,
    76 + 42/60 + 11.23/3600,
    86 + 33/60 + 13.45/3600,
    145 + 19/60 + 49.38/3600,
    15 + 6/60 + 52.28/3600,
    99 + 11/60 + 42.94/3600
])

c = np.array([180, 180, 180,360 ])
w= B@l -c
v_cap= -B.T @ np.linalg.inv(B@B.T) @ w
l_cap= l + v_cap



#  Conversion to DMS
def decimal_to_dms(decimal_deg):
    degrees = int(decimal_deg)
    remaining = (decimal_deg - degrees) * 60
    minutes = int(remaining)
    seconds = (remaining - minutes) * 60
    return f"{degrees}° {minutes}' {seconds:.2f}\""


print("Original angles (DMS):")
for i, angle in enumerate(l):
    print(f"l_{i}: {decimal_to_dms(angle)}")

print("\nAdjusted angles (DMS):")
for i, angle in enumerate(l_cap):
    print(f"l_{i}: {decimal_to_dms(angle)}")

print("\nCorrections (degrees):\n", v_cap)
























