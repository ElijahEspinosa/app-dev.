import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection


def build_cube_vertices(min_corner, size):
    x, y, z = min_corner
    s = size
    # 8 vertices of an axis-aligned cube
    return np.array([
        [x,     y,     z    ],
        [x + s, y,     z    ],
        [x + s, y + s, z    ],
        [x,     y + s, z    ],
        [x,     y,     z + s],
        [x + s, y,     z + s],
        [x + s, y + s, z + s],
        [x,     y + s, z + s],
    ], dtype=float)


# Faces are defined by vertex indices (each as a quad)
FACE_QUADS = [
    [0, 1, 2, 3],  # bottom
    [4, 5, 6, 7],  # top
    [0, 1, 5, 4],  # front
    [2, 3, 7, 6],  # back
    [1, 2, 6, 5],  # right
    [0, 3, 7, 4],  # left
]


def to_homogeneous(points):
    ones = np.ones((points.shape[0], 1), dtype=points.dtype)
    return np.hstack([points, ones])


def apply_transform(points, transform_4x4):
    # points: (N, 3)
    ph = to_homogeneous(points)  # (N, 4)
    transformed = (transform_4x4 @ ph.T).T  # (N, 4)
    return transformed[:, :3] / transformed[:, 3:4]


def rotation_matrix_xyz(rx_deg, ry_deg, rz_deg):
    rx, ry, rz = np.deg2rad([rx_deg, ry_deg, rz_deg])

    Rx = np.array([
        [1, 0, 0, 0],
        [0, np.cos(rx), -np.sin(rx), 0],
        [0, np.sin(rx),  np.cos(rx), 0],
        [0, 0, 0, 1],
    ])
    Ry = np.array([
        [ np.cos(ry), 0, np.sin(ry), 0],
        [ 0,          1, 0,          0],
        [-np.sin(ry), 0, np.cos(ry), 0],
        [ 0,          0, 0,          1],
    ])
    Rz = np.array([
        [np.cos(rz), -np.sin(rz), 0, 0],
        [np.sin(rz),  np.cos(rz), 0, 0],
        [0,           0,          1, 0],
        [0,           0,          0, 1],
    ])
    return Rz @ Ry @ Rx


def scaling_matrix(sx, sy, sz):
    return np.array([
        [sx, 0,  0,  0],
        [0,  sy, 0,  0],
        [0,  0,  sz, 0],
        [0,  0,  0,  1],
    ], dtype=float)


def translation_matrix(tx, ty, tz):
    return np.array([
        [1, 0, 0, tx],
        [0, 1, 0, ty],
        [0, 0, 1, tz],
        [0, 0, 0, 1],
    ], dtype=float)


def draw_cubes(ax, cubes, transform=None):
    all_points = []
    for cube in cubes:
        verts = build_cube_vertices(cube["min_corner"], cube["size"])  # (8,3)
        if transform is not None:
            verts = apply_transform(verts, transform)

        # Accumulate all vertices for bounds
        all_points.append(verts)

        # Add the 6 faces
        faces = [[verts[i] for i in face] for face in FACE_QUADS]
        poly = Poly3DCollection(faces, facecolors=cube["color"], edgecolors="black", linewidths=0.8, alpha=0.95)
        ax.add_collection3d(poly)

    if all_points:
        pts = np.vstack(all_points)
        mins = pts.min(axis=0)
        maxs = pts.max(axis=0)
        # Expand a bit for nicer view
        padding = 0.5 * (maxs - mins).max()
        center = (mins + maxs) / 2.0
        ax.set_xlim(center[0] - padding, center[0] + padding)
        ax.set_ylim(center[1] - padding, center[1] + padding)
        ax.set_zlim(center[2] - padding, center[2] + padding)
        ax.set_box_aspect((1, 1, 1))

    ax.set_axis_off()


def main():
    # Define an object made of five adjacent unit cubes (plus-shape in XY plane)
    cubes = [
        {"min_corner": (0, 0, 0), "size": 1.0, "color": "#e74c3c"},  # red
        {"min_corner": (1, 0, 0), "size": 1.0, "color": "#27ae60"},  # green
        {"min_corner": (2, 0, 0), "size": 1.0, "color": "#2980b9"},  # blue
        {"min_corner": (1, 1, 0), "size": 1.0, "color": "#f39c12"},  # orange
        {"min_corner": (1,-1, 0), "size": 1.0, "color": "#8e44ad"},  # purple
    ]

    # Compose a transformation: scale, then rotate, then translate
    S = scaling_matrix(0.9, 1.1, 0.8)
    R = rotation_matrix_xyz(rx_deg=25, ry_deg=35, rz_deg=15)
    T = translation_matrix(1.5, -0.8, 1.2)
    transform = T @ R @ S

    fig = plt.figure(figsize=(12, 6))

    ax1 = fig.add_subplot(1, 2, 1, projection="3d")
    ax1.set_title("Original", pad=12)
    draw_cubes(ax1, cubes, transform=None)

    ax2 = fig.add_subplot(1, 2, 2, projection="3d")
    ax2.set_title("Transformed", pad=12)
    draw_cubes(ax2, cubes, transform=transform)

    plt.tight_layout()
    plt.savefig("cubes_transform.png", dpi=200)
    print("Saved cubes_transform.png")


if __name__ == "__main__":
    main()
