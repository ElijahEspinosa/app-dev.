#!/usr/bin/env python3
"""
Simple demo of the 3D Colored Cubes program that saves output as image.
"""

import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from colored_cubes_3d import CubeObject, Visualizer

def main():
    """Simple demo that saves the visualization."""
    print("Creating 3D colored cubes demo...")
    
    # Create the object and visualizer
    cube_object = CubeObject()
    visualizer = Visualizer()
    
    # Create and save the showcase
    fig = visualizer.create_transformation_showcase(cube_object)
    fig.suptitle('5 Colored Cubes - Geometric Transformations Showcase', 
                 fontsize=16, fontweight='bold', y=0.95)
    
    # Save the figure
    plt.savefig('colored_cubes_transformations.png', dpi=300, bbox_inches='tight')
    print("✅ Visualization saved as 'colored_cubes_transformations.png'")
    
    plt.close()

if __name__ == "__main__":
    main()