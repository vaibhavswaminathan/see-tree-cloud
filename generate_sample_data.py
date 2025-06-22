#!/usr/bin/env python3
"""
Script to generate sample LAS files for demonstration purposes.
This creates realistic tree point clouds for testing the Streamlit app.
"""

import numpy as np
import laspy
import os
from pathlib import Path

def generate_tree_point_cloud(tree_id, descriptors):
    """
    Generate a realistic tree point cloud based on tree descriptors
    """
    # Extract tree parameters
    height = descriptors['height']
    dbh = descriptors['dbh'] / 100  # Convert cm to m
    x_center = descriptors['x']
    y_center = descriptors['y']
    
    # Generate trunk points (cylinder)
    trunk_height = height * 0.3  # Trunk is 30% of total height
    trunk_points = int(1000 * trunk_height)  # Points per meter
    
    # Trunk cylinder
    trunk_radius = dbh / 2
    trunk_z = np.linspace(0, trunk_height, trunk_points)
    trunk_angles = np.random.uniform(0, 2*np.pi, trunk_points)
    trunk_r = np.random.normal(trunk_radius, trunk_radius*0.1, trunk_points)
    
    trunk_x = x_center + trunk_r * np.cos(trunk_angles)
    trunk_y = y_center + trunk_r * np.sin(trunk_angles)
    
    # Generate crown points (cone/sphere)
    crown_height = height - trunk_height
    crown_points = int(5000 * crown_height)  # More points for crown
    
    # Crown shape (cone with some randomness)
    crown_z = np.random.uniform(trunk_height, height, crown_points)
    crown_radius_max = dbh * 2  # Crown radius at base
    
    # Radius decreases with height
    crown_radius = crown_radius_max * (1 - (crown_z - trunk_height) / crown_height) * 0.8
    crown_angles = np.random.uniform(0, 2*np.pi, crown_points)
    crown_r = np.random.exponential(crown_radius * 0.3, crown_points)
    crown_r = np.clip(crown_r, 0, crown_radius)
    
    crown_x = x_center + crown_r * np.cos(crown_angles)
    crown_y = y_center + crown_r * np.sin(crown_angles)
    
    # Combine trunk and crown
    all_x = np.concatenate([trunk_x, crown_x])
    all_y = np.concatenate([trunk_y, crown_y])
    all_z = np.concatenate([trunk_z, crown_z])
    
    # Add some noise for realism
    noise_scale = 0.05
    all_x += np.random.normal(0, noise_scale, len(all_x))
    all_y += np.random.normal(0, noise_scale, len(all_y))
    all_z += np.random.normal(0, noise_scale, len(all_z))
    
    return np.column_stack([all_x, all_y, all_z])

def create_las_file(points, filename):
    """
    Create a LAS file from point cloud data
    """
    # Create header
    header = laspy.LasHeader(point_format=2, version="1.2")
    header.add_extra_dim(laspy.ExtraBytesParams(name="random", type=np.int32))
    
    # Create LAS file
    las = laspy.LasData(header)
    
    # Set point data
    las.x = points[:, 0]
    las.y = points[:, 1]
    las.z = points[:, 2]
    
    # Add some additional fields for realism
    las.intensity = np.random.randint(0, 255, len(points))
    las.return_number = np.ones(len(points), dtype=np.uint8)
    las.number_of_returns = np.ones(len(points), dtype=np.uint8)
    las.classification = np.ones(len(points), dtype=np.uint8)  # Ground class
    
    # Write file
    las.write(filename)
    print(f"Created {filename} with {len(points):,} points")

def main():
    """Generate sample LAS files for all trees"""
    # Load descriptors
    data_dir = Path("data")
    
    for json_file in data_dir.glob("*.json"):
        tree_id = json_file.stem
        
        # Load descriptors
        import json
        with open(json_file, 'r') as f:
            descriptors = json.load(f)
        
        # Generate point cloud
        points = generate_tree_point_cloud(tree_id, descriptors)
        
        # Create LAS file
        las_filename = data_dir / f"{tree_id}.las"
        create_las_file(points, las_filename)

if __name__ == "__main__":
    main() 