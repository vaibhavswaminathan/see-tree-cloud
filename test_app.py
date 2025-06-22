#!/usr/bin/env python3
"""
Test script to verify the app functionality without running Streamlit
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import functions from app.py
from app import load_tree_data, load_tree_descriptors, get_available_trees, create_3d_visualization

def test_app_functionality():
    """Test the main app functions"""
    print("🌳 Testing Forest Tree 3D Visualizer Components")
    print("=" * 50)
    
    # Test 1: Check available trees
    print("\n1. Checking available trees...")
    available_trees = get_available_trees("data")
    print(f"   Found {len(available_trees)} trees: {available_trees}")
    
    if not available_trees:
        print("   ❌ No trees found. Please run generate_sample_data.py first.")
        return False
    
    # Test 2: Load tree descriptors
    print(f"\n2. Testing tree descriptor loading...")
    tree_id = available_trees[0]
    descriptors = load_tree_descriptors(tree_id, "data")
    
    if descriptors:
        print(f"   ✅ Successfully loaded descriptors for tree {tree_id}")
        print(f"   DBH: {descriptors.get('dbh', 'N/A')} cm")
        print(f"   Height: {descriptors.get('height', 'N/A')} m")
        print(f"   Species: {descriptors.get('species', 'N/A')}")
    else:
        print(f"   ❌ Failed to load descriptors for tree {tree_id}")
        return False
    
    # Test 3: Load tree point cloud
    print(f"\n3. Testing point cloud loading...")
    points = load_tree_data(tree_id, "data")
    
    if points is not None:
        print(f"   ✅ Successfully loaded point cloud for tree {tree_id}")
        print(f"   Points: {len(points):,}")
        print(f"   X range: {points[:, 0].min():.2f} to {points[:, 0].max():.2f}")
        print(f"   Y range: {points[:, 1].min():.2f} to {points[:, 1].max():.2f}")
        print(f"   Z range: {points[:, 2].min():.2f} to {points[:, 2].max():.2f}")
    else:
        print(f"   ❌ Failed to load point cloud for tree {tree_id}")
        return False
    
    # Test 4: Create 3D visualization
    print(f"\n4. Testing 3D visualization creation...")
    fig = create_3d_visualization(points, tree_id, descriptors)
    
    if fig:
        print(f"   ✅ Successfully created 3D visualization")
        print(f"   Figure type: {type(fig)}")
    else:
        print(f"   ❌ Failed to create 3D visualization")
        return False
    
    print(f"\n🎉 All tests passed! The app is ready to run.")
    print(f"   Run 'streamlit run app.py' to start the application.")
    return True

if __name__ == "__main__":
    success = test_app_functionality()
    sys.exit(0 if success else 1) 