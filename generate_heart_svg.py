import math

# Parameters
N = 20  # Number of points per side
scale = 6.25
tx = 100
ty = 137.5

# Function to compute heart point
def heart_point(t):
    x = 16 * math.sin(t)**3
    y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
    x_scaled = x * scale + tx
    y_scaled = y * scale + ty
    return x_scaled, y_scaled

# Generate points
points_right = []
points_left = []

for i in range(N):
    t_right = i * math.pi / (N - 1)
    points_right.append(heart_point(t_right))
    
    t_left = math.pi + i * math.pi / (N - 1)
    points_left.append(heart_point(t_left))

# Generate SVG
svg = '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">\n'

for i in range(N):
    x1, y1 = points_left[i]
    x2, y2 = points_right[N - 1 - i]
    svg += f'  <line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="black" stroke-width="1"/>\n'

svg += '</svg>'

print(svg)