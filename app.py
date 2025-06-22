import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import laspy
import json
import os
import numpy as np
import pandas as pd
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Forest Tree 3D Visualizer",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #2E8B57;
        text-align: center;
        margin-bottom: 2rem;
    }
    .tree-info {
        background-color: #f0f8f0;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #2E8B57;
        margin: 1rem 0;
    }
    .metric-container {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

def load_tree_data(tree_id, data_dir="data"):
    """
    Load tree point cloud data from .las/.laz file
    """
    # Try different file extensions
    file_extensions = ['.las', '.laz']
    tree_file = None
    
    for ext in file_extensions:
        potential_file = os.path.join(data_dir, f"{tree_id}{ext}")
        if os.path.exists(potential_file):
            tree_file = potential_file
            break
    
    if tree_file is None:
        st.error(f"Tree file for ID {tree_id} not found. Please ensure the file exists in the data directory.")
        return None
    
    try:
        las = laspy.read(tree_file)
        points = np.vstack((las.x, las.y, las.z)).transpose()
        return points
    except Exception as e:
        st.error(f"Error loading tree data: {str(e)}")
        return None

def load_tree_descriptors(tree_id, data_dir="data"):
    """
    Load tree descriptors from JSON file
    """
    json_file = os.path.join(data_dir, f"{tree_id}.json")
    
    if not os.path.exists(json_file):
        st.warning(f"Descriptor file for tree {tree_id} not found.")
        return None
    
    try:
        with open(json_file, 'r') as f:
            descriptors = json.load(f)
        return descriptors
    except Exception as e:
        st.error(f"Error loading tree descriptors: {str(e)}")
        return None

def create_3d_visualization(points, tree_id, descriptors=None):
    """
    Create interactive 3D visualization of tree point cloud
    """
    if points is None or len(points) == 0:
        return None
    
    # Create scatter plot
    fig = go.Figure(data=[go.Scatter3d(
        x=points[:, 0],
        y=points[:, 1],
        z=points[:, 2],
        mode='markers',
        marker=dict(
            size=1,
            color=points[:, 2],  # Color by height
            colorscale='Viridis',
            opacity=0.8
        ),
        name=f'Tree {tree_id}'
    )])
    
    # Update layout for better visualization
    fig.update_layout(
        title=f"3D Visualization of Tree {tree_id}",
        scene=dict(
            xaxis_title="X (m)",
            yaxis_title="Y (m)",
            zaxis_title="Z (m)",
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.5)
            )
        ),
        width=800,
        height=600,
        showlegend=True
    )
    
    return fig

def display_tree_info(descriptors, tree_id):
    """
    Display tree information in an appealing format
    """
    if descriptors is None:
        st.warning("No tree descriptors available.")
        return
    
    st.markdown(f"<div class='tree-info'>", unsafe_allow_html=True)
    st.markdown(f"### 🌳 Tree {tree_id} Information")
    
    # Create columns for metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<div class='metric-container'>", unsafe_allow_html=True)
        st.metric("Diameter at Breast Height", f"{descriptors.get('dbh', 'N/A')} cm")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<div class='metric-container'>", unsafe_allow_html=True)
        st.metric("Tree Height", f"{descriptors.get('height', 'N/A')} m")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='metric-container'>", unsafe_allow_html=True)
        st.metric("X Coordinate", f"{descriptors.get('x', 'N/A')} m")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<div class='metric-container'>", unsafe_allow_html=True)
        st.metric("Y Coordinate", f"{descriptors.get('y', 'N/A')} m")
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Species information
    species = descriptors.get('species', 'Unknown')
    st.markdown(f"**Species:** {species}")
    
    st.markdown("</div>", unsafe_allow_html=True)

def get_available_trees(data_dir="data"):
    """
    Get list of available tree IDs from data directory
    """
    if not os.path.exists(data_dir):
        return []
    
    tree_ids = set()
    
    # Look for .las and .laz files
    for file in os.listdir(data_dir):
        if file.endswith(('.las', '.laz')):
            # Extract tree ID from filename (assuming format: tree_id.las or tree_id.laz)
            tree_id = file.split('.')[0]
            try:
                tree_ids.add(int(tree_id))
            except ValueError:
                continue
    
    return sorted(list(tree_ids))

def main():
    # Header
    st.markdown('<h1 class="main-header">🌳 Forest Tree 3D Visualizer</h1>', unsafe_allow_html=True)
    
    # Sidebar for controls
    st.sidebar.title("Controls")
    
    # Check if data directory exists
    data_dir = "data"
    if not os.path.exists(data_dir):
        st.sidebar.warning("Data directory not found. Please create a 'data' folder with your tree files.")
        st.info("""
        **Setup Instructions:**
        1. Create a 'data' folder in the same directory as this app
        2. Place your .las/.laz files in the data folder (named as tree_id.las or tree_id.laz)
        3. Place corresponding JSON descriptor files (named as tree_id.json) in the same folder
        """)
        return
    
    # Get available trees
    available_trees = get_available_trees(data_dir)
    
    if not available_trees:
        st.sidebar.warning("No tree files found in the data directory.")
        st.info("Please add .las/.laz files to the data directory.")
        return
    
    # Tree selection
    selected_tree = st.sidebar.selectbox(
        "Select Tree ID:",
        available_trees,
        index=0
    )
    
    # Load button
    if st.sidebar.button("Load Tree", type="primary"):
        with st.spinner("Loading tree data..."):
            # Load tree point cloud
            points = load_tree_data(selected_tree, data_dir)
            
            # Load tree descriptors
            descriptors = load_tree_descriptors(selected_tree, data_dir)
            
            if points is not None:
                # Create main layout
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.subheader("3D Tree Visualization")
                    fig = create_3d_visualization(points, selected_tree, descriptors)
                    if fig:
                        st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    st.subheader("Tree Information")
                    display_tree_info(descriptors, selected_tree)
                    
                    # Additional statistics
                    if points is not None:
                        st.markdown("### 📊 Point Cloud Statistics")
                        st.write(f"**Total Points:** {len(points):,}")
                        st.write(f"**Height Range:** {points[:, 2].min():.2f} - {points[:, 2].max():.2f} m")
                        st.write(f"**X Range:** {points[:, 0].min():.2f} - {points[:, 0].max():.2f} m")
                        st.write(f"**Y Range:** {points[:, 1].min():.2f} - {points[:, 1].max():.2f} m")
    
    # Instructions
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    **Instructions:**
    1. Select a tree ID from the dropdown
    2. Click 'Load Tree' to visualize
    3. Use mouse to rotate, zoom, and pan the 3D view
    """)

if __name__ == "__main__":
    main() 