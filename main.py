import numpy as np
from svgpathtools import svg2paths
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


def get_coordinates(filename, samples_per_segment=40):
   
    paths, attributes = svg2paths(filename)

    complex_coordinates = []
    segment_breaks = []  # Track where segments break

    coord_idx = 0
    for path in paths:
        for segment in path:
            for t in np.linspace(0, 1, samples_per_segment, endpoint=False):
                point = segment.point(t)
                complex_coordinates.append(complex(point.real, point.imag))
                coord_idx += 1

        end_point = path[-1].end
        complex_coordinates.append(complex(end_point.real, end_point.imag))
        segment_breaks.append(coord_idx)  # Mark end of path
        coord_idx += 1

    return np.conjugate(np.array(complex_coordinates, dtype=np.complex128)), segment_breaks


def compute_epicycles(cords, n_terms=None):
  
    N = len(cords)

    coeffs = np.fft.fft(cords) / N
    freqs = np.fft.fftfreq(N, d=1 / N)

    epicycles = []
    for k in range(N):
        epicycles.append({
            "radius": np.abs(coeffs[k]),
            "phase": np.angle(coeffs[k]),
            "freq": freqs[k],
            "coeff": coeffs[k],
        })

    epicycles.sort(key=lambda e: e["radius"], reverse=True)

    if n_terms is None:
        n_terms = N

    n_terms = min(n_terms, N)

    return epicycles[:n_terms]


def epicycles_pos_at_t(epicycles, t):
   
    pos = 0 + 0j
    centers = []
    ends = []

    for e in epicycles:
        centers.append(pos)

        contribution = e["radius"] * np.exp(
            1j * (2 * np.pi * e["freq"] * t + e["phase"])
        )

        pos += contribution
        ends.append(pos)

    return centers, ends, pos

def get_plot_limits(epicycles, n_frames, pad_ratio=0.08):
    """
    Compute fixed axis limits that contain all circles, vectors, and traced tip
    for the full animation.
    """
    xmin = np.inf
    xmax = -np.inf
    ymin = np.inf
    ymax = -np.inf

    for frame in range(n_frames):
        t = frame / n_frames
        centers, ends, tip = epicycles_pos_at_t(epicycles, t)

        for c, e in zip(centers, ends):
            r = abs(e - c)

            xmin = min(xmin, c.real - r, e.real)
            xmax = max(xmax, c.real + r, e.real)
            ymin = min(ymin, c.imag - r, e.imag)
            ymax = max(ymax, c.imag + r, e.imag)

        xmin = min(xmin, tip.real)
        xmax = max(xmax, tip.real)
        ymin = min(ymin, tip.imag)
        ymax = max(ymax, tip.imag)

    width = xmax - xmin
    height = ymax - ymin

    pad_x = pad_ratio * width if width > 0 else 1
    pad_y = pad_ratio * height if height > 0 else 1

    return xmin - pad_x, xmax + pad_x, ymin - pad_y, ymax + pad_y


def animate_epicycles(filename, interval=25, n_terms=None, samples_per_segment=20):
    cords, segment_breaks = get_coordinates(filename=filename, samples_per_segment=samples_per_segment)
    N = len(cords)

    epicycles = compute_epicycles(cords=cords, n_terms=n_terms)
    n_used = len(epicycles)

    figure, axis = plt.subplots(figsize=(10, 10))
    axis.axis("off")
    axis.set_aspect("equal")
    axis.set_facecolor("black")
    figure.patch.set_facecolor("black")

    xmin, xmax, ymin, ymax = get_plot_limits(epicycles, n_frames=N, pad_ratio=0.08)

    axis.set_xlim(xmin, xmax)
    axis.set_ylim(ymin, ymax)
    axis.set_aspect("equal", adjustable="box")

    # Create separate line objects for each segment
    traced_lines = []
    for _ in range(len(segment_breaks)):
        line, = axis.plot([], [], color="cyan", lw=1, alpha=0.8)
        traced_lines.append(line)
    
    original_curve, = axis.plot(cords.real, cords.imag, color="gray", lw=0.5, alpha=0.35)

    traced_points = [[] for _ in range(len(segment_breaks))]  # Separate points for each segment
    vectors = []
    circles = []

    for _ in range(n_used):
        circle = plt.Circle((0, 0), 0, color="orange", fill=False, lw=0.75, alpha=0.5)
        axis.add_patch(circle)
        circles.append(circle)

        vector, = axis.plot([], [], color="white", lw=0.75, alpha=0.7)
        vectors.append(vector)

    def init():
        for line in traced_lines:
            line.set_data([], [])

        for vector in vectors:
            vector.set_data([], [])

        for circle in circles:
            circle.center = (0, 0)
            circle.radius = 0

        return traced_lines + [original_curve] + vectors + circles

    def update(frame):
        t = frame / N
        centers, ends, tip = epicycles_pos_at_t(epicycles, t)

        for i in range(n_used):
            c = centers[i]
            e = ends[i]

            circles[i].center = (c.real, c.imag)
            circles[i].radius = abs(e - c)

            vectors[i].set_data([c.real, e.real], [c.imag, e.imag])

        # Determine which segment this frame belongs to
        segment_idx = 0
        for i, break_point in enumerate(segment_breaks):
            if frame < break_point:
                segment_idx = i
                break
        
        # Add point to the correct segment
        traced_points[segment_idx].append(tip)
        
        # Update all segment lines
        for i, points in enumerate(traced_points):
            if points:
                traced_array = np.array(points, dtype=np.complex128)
                traced_lines[i].set_data(traced_array.real, traced_array.imag)

        return traced_lines + [original_curve] + vectors + circles

    ani = FuncAnimation(
        figure,
        update,
        frames=N,
        init_func=init,
        interval=interval,
        blit=False,
        repeat=True
    )

    plt.show()
    return ani


ani = animate_epicycles("phone.svg", interval=25)