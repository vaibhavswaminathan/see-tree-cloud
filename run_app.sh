#!/bin/bash

# Forest Tree 3D Visualizer Startup Script

echo "🌳 Starting Forest Tree 3D Visualizer..."

# Check if conda is available
if ! command -v conda &> /dev/null; then
    echo "❌ Conda is not installed or not in PATH"
    echo "Please install Anaconda or Miniconda first"
    exit 1
fi

# Activate the environment
echo "📦 Activating conda environment..."
source $(conda info --base)/etc/profile.d/conda.sh
conda activate forest-visualizer

# Check if environment exists
if [ $? -ne 0 ]; then
    echo "❌ Environment 'forest-visualizer' not found"
    echo "Creating environment..."
    conda create -n forest-visualizer python=3.9 -y
    conda activate forest-visualizer
    pip install streamlit plotly laspy pandas numpy
fi

# Check if data directory exists and has files
if [ ! -d "data" ]; then
    echo "📁 Creating data directory..."
    mkdir -p data
fi

# Generate sample data if no LAS files exist
if [ ! -f "data/1.las" ]; then
    echo "🔧 Generating sample data..."
    python generate_sample_data.py
fi

# Run the app
echo "🚀 Starting Streamlit app..."
echo "📱 The app will open in your browser at http://localhost:8501"
echo "🛑 Press Ctrl+C to stop the app"
echo ""

streamlit run app.py 