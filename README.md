# 3D Colored Cubes with Geometric Transformations

A Python program that creates and visualizes an object made of 5 different colored cubes, then applies various geometric transformations to demonstrate 3D graphics concepts.

## Features

- **5 Colored Cubes**: Creates an object composed of 5 cubes in different colors (red, blue, green, yellow, purple)
- **3D Visualization**: Uses matplotlib for interactive 3D plotting
- **Geometric Transformations**: Implements translation, rotation, scaling, and combined transformations
- **Interactive Display**: Shows multiple transformation examples in a single showcase

## Structure

The program consists of several key classes:

### `Cube`
- Represents a single 3D cube with position, size, and color
- Generates vertices and faces for 3D rendering
- Supports transformation operations

### `CubeObject`
- Manages a collection of 5 colored cubes arranged in a cross pattern
- Applies transformations to all cubes simultaneously

### `TransformationEngine`
- Provides static methods for creating transformation matrices:
  - Translation (movement in 3D space)
  - Rotation around X, Y, Z axes
  - Scaling (resize along different axes)
  - Combined transformations

### `Visualizer`
- Handles 3D plotting using matplotlib
- Creates transformation showcases with multiple subplots

## Installation

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

Or manually:
```bash
pip install matplotlib numpy
```

## Usage

### Interactive Mode
Run the main program to see an interactive 3D visualization:
```bash
python3 colored_cubes_3d.py
```

### Demo Mode (Save Image)
Generate and save the visualization as a PNG image:
```bash
python3 demo_cubes.py
```

## Transformations Demonstrated

1. **Original**: The base object with 5 cubes in cross formation
2. **Translation**: Moving the entire object by (3, 2, 1)
3. **Rotation**: 45° rotation around the Y-axis
4. **Scaling**: Non-uniform scaling (1.5x, 0.5x, 2.0x)
5. **Combined**: Multiple transformations applied sequentially
6. **Multi-axis Rotation**: Rotations around all three axes

## Technical Details

- **Coordinate System**: Standard 3D Cartesian coordinates (X, Y, Z)
- **Transformation Matrices**: 4x4 homogeneous transformation matrices
- **Rendering**: Polygon-based 3D rendering with face colors and edge lines
- **Colors**: Named colors (red, blue, green, yellow, purple) with transparency

## Output

The program generates:
- Interactive 3D plots (when run directly)
- Console output with cube information and transformation details
- PNG image file (when using demo mode)

## Example Output

```
🎨 3D Colored Cubes with Geometric Transformations
==================================================
Creating object with 5 colored cubes...
Generating transformation showcase...

📊 Cube Object Information:
Number of cubes: 5
  Cube 1: Color=red, Position=[0 0 0], Size=1.5
  Cube 2: Color=blue, Position=[2 0 0], Size=1.5
  Cube 3: Color=green, Position=[-2  0  0], Size=1.5
  Cube 4: Color=yellow, Position=[0 2 0], Size=1.5
  Cube 5: Color=purple, Position=[0 0 2], Size=1.5

🔄 Transformations Applied:
1. Translation: Moving object by (3, 2, 1)
2. Rotation: 45° around Y-axis
3. Scaling: (1.5, 0.5, 2.0) - stretch X, compress Y, extend Z
4. Combined: Multiple transformations in sequence
5. Multi-axis: Rotations around X, Y, and Z axes

✨ Program completed successfully!
```

## Requirements

- Python 3.7+
- matplotlib 3.10+
- numpy 2.3+

## Files

- `colored_cubes_3d.py` - Main program with all classes and functionality
- `demo_cubes.py` - Simple demo that saves visualization as image
- `requirements.txt` - Python dependencies
- `colored_cubes_transformations.png` - Generated visualization image
- `README.md` - This documentation file