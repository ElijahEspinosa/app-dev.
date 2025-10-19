#!/usr/bin/env python3
"""
3D Colored Cubes with Geometric Transformations
===============================================

This program creates an object made of 5 colored cubes and applies various
geometric transformations to it using matplotlib for 3D visualization.

Author: AI Assistant
Date: 2025-10-19
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import matplotlib.colors as mcolors


class Cube:
    """Represents a single cube with position, size, and color."""
    
    def __init__(self, position=(0, 0, 0), size=1.0, color='blue'):
        """
        Initialize a cube.
        
        Args:
            position: (x, y, z) tuple for cube center
            size: edge length of the cube
            color: color name or RGB tuple
        """
        self.position = np.array(position)
        self.size = size
        self.color = color
        self.vertices = self._generate_vertices()
        self.faces = self._generate_faces()
    
    def _generate_vertices(self):
        """Generate the 8 vertices of the cube."""
        half_size = self.size / 2
        x, y, z = self.position
        
        vertices = np.array([
            [x - half_size, y - half_size, z - half_size],  # 0: bottom-left-back
            [x + half_size, y - half_size, z - half_size],  # 1: bottom-right-back
            [x + half_size, y + half_size, z - half_size],  # 2: top-right-back
            [x - half_size, y + half_size, z - half_size],  # 3: top-left-back
            [x - half_size, y - half_size, z + half_size],  # 4: bottom-left-front
            [x + half_size, y - half_size, z + half_size],  # 5: bottom-right-front
            [x + half_size, y + half_size, z + half_size],  # 6: top-right-front
            [x - half_size, y + half_size, z + half_size],  # 7: top-left-front
        ])
        return vertices
    
    def _generate_faces(self):
        """Generate the 6 faces of the cube using vertex indices."""
        faces = [
            [0, 1, 2, 3],  # back face
            [4, 7, 6, 5],  # front face
            [0, 4, 5, 1],  # bottom face
            [2, 6, 7, 3],  # top face
            [0, 3, 7, 4],  # left face
            [1, 5, 6, 2],  # right face
        ]
        return faces
    
    def get_face_vertices(self):
        """Get vertices for each face for 3D plotting."""
        face_vertices = []
        for face in self.faces:
            face_verts = [self.vertices[i] for i in face]
            face_vertices.append(face_verts)
        return face_vertices
    
    def transform(self, transformation_matrix):
        """Apply a 4x4 transformation matrix to the cube."""
        # Convert vertices to homogeneous coordinates
        homogeneous_vertices = np.hstack([self.vertices, np.ones((8, 1))])
        
        # Apply transformation
        transformed = homogeneous_vertices @ transformation_matrix.T
        
        # Convert back to 3D coordinates
        self.vertices = transformed[:, :3]
        
        # Update position to center of transformed vertices
        self.position = np.mean(self.vertices, axis=0)


class CubeObject:
    """Represents an object made of multiple colored cubes."""
    
    def __init__(self):
        """Initialize the object with 5 different colored cubes."""
        self.cubes = []
        self._create_cubes()
    
    def _create_cubes(self):
        """Create 5 cubes with different colors and positions."""
        # Define colors for the 5 cubes
        colors = ['red', 'blue', 'green', 'yellow', 'purple']
        
        # Define positions to create an interesting shape
        positions = [
            (0, 0, 0),      # center cube
            (2, 0, 0),      # right cube
            (-2, 0, 0),     # left cube
            (0, 2, 0),      # top cube
            (0, 0, 2),      # front cube
        ]
        
        # Create cubes
        for i, (pos, color) in enumerate(zip(positions, colors)):
            cube = Cube(position=pos, size=1.5, color=color)
            self.cubes.append(cube)
    
    def apply_transformation(self, transformation_matrix):
        """Apply transformation to all cubes in the object."""
        for cube in self.cubes:
            cube.transform(transformation_matrix)
    
    def get_all_face_vertices(self):
        """Get face vertices for all cubes."""
        all_faces = []
        all_colors = []
        
        for cube in self.cubes:
            face_vertices = cube.get_face_vertices()
            all_faces.extend(face_vertices)
            # Add the same color for all 6 faces of this cube
            all_colors.extend([cube.color] * 6)
        
        return all_faces, all_colors


class TransformationEngine:
    """Handles various geometric transformations."""
    
    @staticmethod
    def translation_matrix(dx, dy, dz):
        """Create a translation transformation matrix."""
        return np.array([
            [1, 0, 0, dx],
            [0, 1, 0, dy],
            [0, 0, 1, dz],
            [0, 0, 0, 1]
        ])
    
    @staticmethod
    def rotation_matrix_x(angle_degrees):
        """Create a rotation matrix around X-axis."""
        angle = np.radians(angle_degrees)
        cos_a, sin_a = np.cos(angle), np.sin(angle)
        return np.array([
            [1, 0, 0, 0],
            [0, cos_a, -sin_a, 0],
            [0, sin_a, cos_a, 0],
            [0, 0, 0, 1]
        ])
    
    @staticmethod
    def rotation_matrix_y(angle_degrees):
        """Create a rotation matrix around Y-axis."""
        angle = np.radians(angle_degrees)
        cos_a, sin_a = np.cos(angle), np.sin(angle)
        return np.array([
            [cos_a, 0, sin_a, 0],
            [0, 1, 0, 0],
            [-sin_a, 0, cos_a, 0],
            [0, 0, 0, 1]
        ])
    
    @staticmethod
    def rotation_matrix_z(angle_degrees):
        """Create a rotation matrix around Z-axis."""
        angle = np.radians(angle_degrees)
        cos_a, sin_a = np.cos(angle), np.sin(angle)
        return np.array([
            [cos_a, -sin_a, 0, 0],
            [sin_a, cos_a, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1]
        ])
    
    @staticmethod
    def scaling_matrix(sx, sy, sz):
        """Create a scaling transformation matrix."""
        return np.array([
            [sx, 0, 0, 0],
            [0, sy, 0, 0],
            [0, 0, sz, 0],
            [0, 0, 0, 1]
        ])
    
    @staticmethod
    def combine_transformations(*matrices):
        """Combine multiple transformation matrices."""
        result = np.eye(4)
        for matrix in matrices:
            result = result @ matrix
        return result


class Visualizer:
    """Handles 3D visualization of the cube object."""
    
    def __init__(self, figsize=(15, 10)):
        """Initialize the visualizer."""
        self.figsize = figsize
    
    def plot_object(self, cube_object, title="3D Colored Cubes", subplot_pos=None):
        """Plot the cube object in 3D."""
        if subplot_pos is None:
            fig = plt.figure(figsize=self.figsize)
            ax = fig.add_subplot(111, projection='3d')
        else:
            ax = subplot_pos
        
        # Get face vertices and colors
        faces, colors = cube_object.get_all_face_vertices()
        
        # Create 3D polygon collection
        poly_collection = Poly3DCollection(faces, alpha=0.8, linewidths=1, edgecolors='black')
        poly_collection.set_facecolors(colors)
        
        # Add to plot
        ax.add_collection3d(poly_collection)
        
        # Set axis properties
        self._set_axis_properties(ax, cube_object)
        ax.set_title(title, fontsize=14, fontweight='bold')
        
        return ax
    
    def _set_axis_properties(self, ax, cube_object):
        """Set axis properties for better visualization."""
        # Calculate bounds
        all_vertices = []
        for cube in cube_object.cubes:
            all_vertices.extend(cube.vertices)
        all_vertices = np.array(all_vertices)
        
        # Set equal aspect ratio and limits
        max_range = np.array([
            all_vertices[:, 0].max() - all_vertices[:, 0].min(),
            all_vertices[:, 1].max() - all_vertices[:, 1].min(),
            all_vertices[:, 2].max() - all_vertices[:, 2].min()
        ]).max() / 2.0
        
        mid_x = (all_vertices[:, 0].max() + all_vertices[:, 0].min()) * 0.5
        mid_y = (all_vertices[:, 1].max() + all_vertices[:, 1].min()) * 0.5
        mid_z = (all_vertices[:, 2].max() + all_vertices[:, 2].min()) * 0.5
        
        ax.set_xlim(mid_x - max_range, mid_x + max_range)
        ax.set_ylim(mid_y - max_range, mid_y + max_range)
        ax.set_zlim(mid_z - max_range, mid_z + max_range)
        
        # Labels
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
    
    def create_transformation_showcase(self, original_object):
        """Create a showcase of different transformations."""
        fig = plt.figure(figsize=(20, 15))
        
        # Original object
        ax1 = fig.add_subplot(2, 3, 1, projection='3d')
        self.plot_object(original_object, "Original Object", ax1)
        
        # Translation
        translated_object = CubeObject()
        translation = TransformationEngine.translation_matrix(3, 2, 1)
        translated_object.apply_transformation(translation)
        ax2 = fig.add_subplot(2, 3, 2, projection='3d')
        self.plot_object(translated_object, "Translated (3, 2, 1)", ax2)
        
        # Rotation around Y-axis
        rotated_object = CubeObject()
        rotation = TransformationEngine.rotation_matrix_y(45)
        rotated_object.apply_transformation(rotation)
        ax3 = fig.add_subplot(2, 3, 3, projection='3d')
        self.plot_object(rotated_object, "Rotated Y-axis (45°)", ax3)
        
        # Scaling
        scaled_object = CubeObject()
        scaling = TransformationEngine.scaling_matrix(1.5, 0.5, 2.0)
        scaled_object.apply_transformation(scaling)
        ax4 = fig.add_subplot(2, 3, 4, projection='3d')
        self.plot_object(scaled_object, "Scaled (1.5, 0.5, 2.0)", ax4)
        
        # Combined transformation
        combined_object = CubeObject()
        combined_transform = TransformationEngine.combine_transformations(
            TransformationEngine.rotation_matrix_z(30),
            TransformationEngine.rotation_matrix_x(20),
            TransformationEngine.scaling_matrix(1.2, 1.2, 0.8),
            TransformationEngine.translation_matrix(1, 1, 0)
        )
        combined_object.apply_transformation(combined_transform)
        ax5 = fig.add_subplot(2, 3, 5, projection='3d')
        self.plot_object(combined_object, "Combined Transform", ax5)
        
        # Animated rotation (multiple rotations)
        animated_object = CubeObject()
        rotation_combo = TransformationEngine.combine_transformations(
            TransformationEngine.rotation_matrix_x(60),
            TransformationEngine.rotation_matrix_y(30),
            TransformationEngine.rotation_matrix_z(45)
        )
        animated_object.apply_transformation(rotation_combo)
        ax6 = fig.add_subplot(2, 3, 6, projection='3d')
        self.plot_object(animated_object, "Multi-axis Rotation", ax6)
        
        plt.tight_layout()
        return fig


def main():
    """Main function to demonstrate the 3D colored cubes with transformations."""
    print("🎨 3D Colored Cubes with Geometric Transformations")
    print("=" * 50)
    
    # Create the original object
    print("Creating object with 5 colored cubes...")
    cube_object = CubeObject()
    
    # Create visualizer
    visualizer = Visualizer()
    
    # Show transformation showcase
    print("Generating transformation showcase...")
    fig = visualizer.create_transformation_showcase(cube_object)
    
    # Add a main title to the entire figure
    fig.suptitle('5 Colored Cubes - Geometric Transformations Showcase', 
                 fontsize=16, fontweight='bold', y=0.95)
    
    # Display the plot
    plt.show()
    
    # Print cube information
    print("\n📊 Cube Object Information:")
    print(f"Number of cubes: {len(cube_object.cubes)}")
    for i, cube in enumerate(cube_object.cubes):
        print(f"  Cube {i+1}: Color={cube.color}, Position={cube.position}, Size={cube.size}")
    
    print("\n🔄 Transformations Applied:")
    print("1. Translation: Moving object by (3, 2, 1)")
    print("2. Rotation: 45° around Y-axis")
    print("3. Scaling: (1.5, 0.5, 2.0) - stretch X, compress Y, extend Z")
    print("4. Combined: Multiple transformations in sequence")
    print("5. Multi-axis: Rotations around X, Y, and Z axes")
    
    print("\n✨ Program completed successfully!")


if __name__ == "__main__":
    main()