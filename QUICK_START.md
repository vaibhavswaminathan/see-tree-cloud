# 🚀 Quick Start Guide

## Get Started in 3 Steps

### 1. Setup Environment (One-time)
```bash
# Create and activate conda environment
conda create -n forest-visualizer python=3.9 -y
conda activate forest-visualizer

# Install dependencies
pip install streamlit plotly laspy pandas numpy
```

### 2. Generate Sample Data (One-time)
```bash
# Make sure you're in the forest-visualizer environment
conda activate forest-visualizer

# Generate sample tree data
python generate_sample_data.py
```

### 3. Run the App
```bash
# Option A: Use the startup script (recommended)
./run_app.sh

# Option B: Manual start
conda activate forest-visualizer
streamlit run app.py
```

## What You'll See

1. **Web Interface**: Opens at `http://localhost:8501`
2. **Tree Selection**: Dropdown with available tree IDs (1, 2, 3)
3. **3D Visualization**: Interactive tree point clouds
4. **Tree Information**: DBH, height, coordinates, species

## Sample Data Included

- **3 Trees**: IDs 1, 2, and 3
- **Species**: Pinus ponderosa, Quercus garryana, Pseudotsuga menziesii
- **Point Clouds**: ~86K-108K points per tree
- **Descriptors**: Complete tree information

## Interactive Features

- **Rotate**: Click and drag to rotate 3D view
- **Zoom**: Mouse wheel or pinch gestures
- **Pan**: Right-click and drag
- **Tree Switching**: Use dropdown to change trees

## Troubleshooting

### Connection Issues
If you get "Unable to connect" errors:

1. **Check if app is running**:
   ```bash
   python check_app_status.py
   ```

2. **Restart the app**:
   ```bash
   # Stop any running instances
   pkill -f streamlit
   
   # Start fresh
   ./run_app.sh
   ```

3. **Verify environment**:
   ```bash
   conda activate forest-visualizer
   python test_app.py
   ```

4. **Check port availability**:
   ```bash
   netstat -tulpn | grep 8501
   ```

### Common Solutions
- **Onboarding prompt stuck**: The updated `run_app.sh` bypasses this
- **Port conflicts**: Change port in `.streamlit/config.toml`
- **Environment issues**: Recreate with `conda env remove -n forest-visualizer`

## Next Steps

1. **Add Your Data**: Place LAS/LAZ files in `data/` folder
2. **Customize**: Modify `app.py` for your needs
3. **Extend**: Add new visualization features

## Need Help?

- Check `README.md` for detailed documentation
- Run `python test_app.py` to verify setup
- Run `python check_app_status.py` to check app status
- Ensure conda environment is activated

---

**Happy Tree Visualizing! 🌳** 