# Share the created SVG files
import os

# Create output directory
os.makedirs("svg_examples", exist_ok=True)

# 1. Continuous Circle (best for epicycles)
circle_svg = '''<svg width="400" height="400" xmlns="http://www.w3.org/2000/svg">
  <circle cx="200" cy="200" r="100" fill="none" stroke="black" stroke-width="3"/>
</svg>'''

# 2. Heart Shape (continuous path, great for epicycles)
heart_svg = '''<svg width="400" height="400" xmlns="http://www.w3.org/2000/svg">
  <path d="M200 350 
           C100 250 50 200 50 150 
           C50 100 90 70 120 70 
           C150 70 170 90 200 120 
           C230 90 250 70 280 70 
           C310 70 350 100 350 150 
           C350 200 300 250 200 350 Z" 
        fill="none" stroke="black" stroke-width="3"/>
</svg>'''

# 3. Square (continuous closed path)
square_svg = '''<svg width="400" height="400" xmlns="http://www.w3.org/2000/svg">
  <rect x="100" y="100" width="200" height="200" fill="none" stroke="black" stroke-width="3"/>
</svg>'''

# 4. Triangle (continuous closed path)
triangle_svg = '''<svg width="400" height="400" xmlns="http://www.w3.org/2000/svg">
  <polygon points="200,80 320,280 80,280" fill="none" stroke="black" stroke-width="3"/>
</svg>'''

# 5. Three Separate Circles (disconnected - NOT recommended for epicycles)
disconnected_circles_svg = '''<svg width="400" height="400" xmlns="http://www.w3.org/2000/svg">
  <circle cx="120" cy="120" r="40" fill="none" stroke="black" stroke-width="3"/>
  <circle cx="280" cy="120" r="40" fill="none" stroke="black" stroke-width="3"/>
  <circle cx="200" cy="280" r="40" fill="none" stroke="black" stroke-width="3"/>
</svg>'''

# 6. Dots / Points (disconnected - NOT recommended for epicycles)
dots_svg = '''<svg width="400" height="400" xmlns="http://www.w3.org/2000/svg">
  <circle cx="200" cy="200" r="5" fill="black"/>
  <circle cx="250" cy="150" r="5" fill="black"/>
  <circle cx="300" cy="200" r="5" fill="black"/>
  <circle cx="250" cy="250" r="5" fill="black"/>
  <circle cx="150" cy="200" r="5" fill="black"/>
  <circle cx="200" cy="150" r="5" fill="black"/>
  <circle cx="200" cy="250" r="5" fill="black"/>
</svg>'''

# 7. Letter "X" (two separate lines - disconnected)
x_svg = '''<svg width="400" height="400" xmlns="http://www.w3.org/2000/svg">
  <line x1="100" y1="100" x2="300" y2="300" stroke="black" stroke-width="4"/>
  <line x1="300" y1="100" x2="100" y2="300" stroke="black" stroke-width="4"/>
</svg>'''

# 8. Simple Wave (continuous path)
wave_svg = '''<svg width="600" height="300" xmlns="http://www.w3.org/2000/svg">
  <path d="M0 150 Q75 50 150 150 T300 150 T450 150 T600 150" 
        fill="none" stroke="black" stroke-width="3"/>
</svg>'''

# Write all files
files = {
    "svg_examples/circle.svg": circle_svg,
    "svg_examples/heart.svg": heart_svg,
    "svg_examples/square.svg": square_svg,
    "svg_examples/triangle.svg": triangle_svg,
    "svg_examples/disconnected_circles.svg": disconnected_circles_svg,
    "svg_examples/dots.svg": dots_svg,
    "svg_examples/letter_x.svg": x_svg,
    "svg_examples/wave.svg": wave_svg,
}

for filepath, content in files.items():
    with open(filepath, 'w') as f:
        f.write(content)

print("SVG files created successfully!")
for f in files.keys():
    print(f"  - {f}")


svg_files = [
    "svg_examples/circle.svg",
    "svg_examples/heart.svg",
    "svg_examples/square.svg",
    "svg_examples/triangle.svg",
    "svg_examples/disconnected_circles.svg",
    "svg_examples/dots.svg",
    "svg_examples/letter_x.svg",
    "svg_examples/wave.svg",
]

# Verify files exist
for f in svg_files:
    if os.path.exists(f):
        print(f"✓ {f} exists ({os.path.getsize(f)} bytes)")
    else:
        print(f"✗ {f} NOT FOUND")