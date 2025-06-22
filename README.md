# 🌳 Forest Tree 3D Visualizer

A Streamlit application for visualizing 3D forest tree point clouds with interactive features and tree descriptors.

## Features

- **Interactive 3D Visualization**: View tree point clouds in 3D with rotation, zoom, and pan capabilities
- **Tree Selection**: Choose from available trees via dropdown menu
- **Tree Descriptors**: Display comprehensive tree information including:
  - Diameter at Breast Height (DBH)
  - Tree Height
  - X, Y Coordinates
  - Tree Species
  - Additional metadata
- **Point Cloud Statistics**: View statistics about the loaded point cloud
- **Modern UI**: Clean, responsive interface with custom styling

## Setup Instructions

### 1. Prerequisites
- Conda (recommended) or Python 3.9+
- Git

### 2. Environment Setup

```bash
# Clone the repository
git clone <repository-url>
cd show_my_forest

# Create and activate conda environment
conda create -n forest-visualizer python=3.9 -y
conda activate forest-visualizer

# Install dependencies
pip install streamlit plotly laspy pandas numpy
```

### 3. Data Structure

Place your tree data in the `data/` directory with the following structure:

```
data/
├── 1.las          # Point cloud file for tree ID 1
├── 1.json         # Descriptor file for tree ID 1
├── 2.las          # Point cloud file for tree ID 2
├── 2.json         # Descriptor file for tree ID 2
└── ...
```

#### File Formats:
- **LAS/LAZ files**: Point cloud data (named as `{tree_id}.las` or `{tree_id}.laz`)
- **JSON files**: Tree descriptors (named as `{tree_id}.json`)

#### JSON Descriptor Format:
```json
{
    "dbh": 45.2,
    "height": 28.5,
    "x": 12.3,
    "y": 8.7,
    "species": "Pinus ponderosa",
    "crown_diameter": 6.8,
    "age_estimate": 85,
    "health_status": "Good",
    "notes": "Mature ponderosa pine with good crown development"
}
```

### 4. Generate Sample Data (Optional)

If you want to test the app with sample data:

```bash
conda activate forest-visualizer
python generate_sample_data.py
```

This will create sample LAS files and JSON descriptors for demonstration.

## Running the Application

```bash
# Activate the environment
conda activate forest-visualizer

# Run the Streamlit app
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`.

## Usage

1. **Select a Tree**: Use the dropdown in the sidebar to choose a tree ID
2. **Load Tree**: Click the "Load Tree" button to visualize the selected tree
3. **Interact with 3D View**: 
   - **Rotate**: Click and drag to rotate the view
   - **Zoom**: Use mouse wheel or pinch gestures
   - **Pan**: Right-click and drag to pan
4. **View Information**: Tree descriptors and statistics are displayed in the sidebar

## File Structure

```
show_my_forest/
├── app.py                     # Main Streamlit application
├── requirements.txt           # Python dependencies
├── environment.yml           # Conda environment configuration
├── generate_sample_data.py   # Script to generate sample data
├── README.md                 # This file
└── data/                     # Tree data directory
    ├── 1.las
    ├── 1.json
    ├── 2.las
    ├── 2.json
    ├── 3.las
    └── 3.json
```

## Dependencies

- **Streamlit**: Web application framework
- **Plotly**: Interactive 3D visualization
- **Laspy**: LAS/LAZ file reading
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing

## Customization

### Adding New Trees
1. Add your LAS/LAZ file to the `data/` directory
2. Create a corresponding JSON descriptor file
3. Restart the application

### Modifying the UI
- Edit the CSS styles in `app.py` for visual customization
- Modify the layout in the `main()` function
- Add new visualization features in `create_3d_visualization()`

### Extending Functionality
- Add new tree descriptors in the JSON files
- Implement additional visualization options
- Add data analysis features

## Troubleshooting

### Common Issues

1. **"Data directory not found"**
   - Ensure the `data/` folder exists in the project root
   - Check file permissions

2. **"No tree files found"**
   - Verify LAS/LAZ files are in the `data/` directory
   - Check file naming convention (`{tree_id}.las`)

3. **Import errors**
   - Ensure the conda environment is activated
   - Reinstall dependencies: `pip install -r requirements.txt`

4. **Large file loading issues**
   - Consider downsampling large point clouds
   - Check available memory

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues and questions, please open an issue on the repository or contact the development team. 