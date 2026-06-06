import numpy as np
from svgpathtools import svg2paths
import matplotlib.pyplot as plt

def get_coordinates(filename):
    paths, attributes = svg2paths(filename)

    complex_coordinates = []
    samples_per_segment = 20

    for path in paths:
        for segment in path:
            for t in np.linspace(0, 1, samples_per_segment, endpoint=False):
                point = segment.point(t)
                c_num = complex(round(point.real, 2), round(point.imag, 2))
                complex_coordinates.append(c_num)

        # include final endpoint
        end_point = path[-1].end
        complex_coordinates.append(complex(round(end_point.real, 2), round(end_point.imag, 2)))

    # 1. FIXED TYPO HERE (dtype instead of dtypte)
    cords = np.array(complex_coordinates, dtype=complex)
    
    # 2. CENTER AND SCALE THE DATA TO FIT YOUR (-2, 2) PLOT
    if len(cords) > 0:
        # Move the center of the image to (0,0)
        center = np.mean(cords)
        cords = cords - center
        
        # Scale everything so it fits neatly inside the 2.0 limit
        max_val = np.max(np.abs(cords))
        if max_val > 0:
            cords = cords * (1.8 / max_val)  # Scales it down to fit nicely within 2.0 boundaries
            
    return cords

# --- Plotting Code ---
# Also boosted visibility slightly to ensure it shows up clearly on the black background
cords = get_coordinates("music3.svg") # Replace with your filename variable

fig, axis = plt.subplots(figsize=(8,8))
axis.set_aspect("equal")
axis.axis("off") 
axis.set_facecolor("black")
fig.patch.set_facecolor("black")

lim = 2.0
axis.set_xlim(-lim, lim)
axis.set_ylim(-lim, lim) 

# Boosted color to white and alpha to 0.7 so it's impossible to miss
axis.plot(cords.real, cords.imag, color="white", lw=1, alpha=0.7)
plt.show()
