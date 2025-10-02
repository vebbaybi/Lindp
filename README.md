# 🌿 Lindpy — L-System Fractal Generator

**Lindpy** is a Python project for generating and visualizing **Lindenmayer System (L-System) fractals** in both **2D** and **3D**, using Streamlit for the interactive interface.

---

## ✨ Features
- Define custom **axioms** and **production rules** for fractal generation
- Preloaded **presets** (Koch curve, Dragon curve, Sierpinski triangle, Barnsley fern, Tree, 3D trees, etc.)
- Interactive controls for:
  - Iterations
  - Angle
  - Step size
- **2D visualization** with Matplotlib
- **3D visualization** with Plotly
- **Export options**: SVG (2D), OBJ/STL (3D)

---

## 📂 Project Structure
- `lsystem.py` → Core L-System string generation
- `turtle_2d.py` → 2D turtle graphics implementation
- `fractal_3d.py` → 3D turtle graphics implementation
- `presets.py` → Preset fractal definitions
- `app.py` → Streamlit app for UI
- `utils/` → Export tools for SVG/OBJ
- `tests/` → Unit tests for components

---

## 🚀 Getting Started

### 1. Clone Repository
```bash
git clone https://github.com/vebbaybi/lindpy.git
cd lindpy