import streamlit as st
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import numpy as np
import math
import time
from lsystem import LSystem
from turtle_2d import TurtleGraphics2D
from fractal_3d import Fractal3D
from presets import get_presets

# Configure page
st.set_page_config(
    page_title="L-System Fractal Generator",
    page_icon="🌿",
    layout="wide"
)

def main():
    st.title("🌿 L-System Fractal Generator")
    st.markdown("Create and visualize 2D and 3D fractals using Lindenmayer systems")
    
    # Sidebar for controls
    st.sidebar.title("Fractal Controls")
    
    # Fractal type selection
    fractal_type = st.sidebar.selectbox(
        "Fractal Type",
        ["2D", "3D"]
    )
    
    # Preset selection
    presets = get_presets()
    preset_names = list(presets.keys())
    selected_preset = st.sidebar.selectbox(
        "Select Preset",
        ["Custom"] + preset_names
    )
    
    # Initialize with preset or custom values
    if selected_preset != "Custom":
        preset = presets[selected_preset]
        default_axiom = preset["axiom"]
        default_rules = preset["rules"]
        default_angle = preset.get("angle", 90)
        default_iterations = preset.get("iterations", 4)
    else:
        default_axiom = "F"
        default_rules = {"F": "F+F-F-F+F"}
        default_angle = 90
        default_iterations = 4
    
    # L-System parameters
    st.sidebar.subheader("L-System Rules")
    axiom = st.sidebar.text_input("Axiom", value=default_axiom)
    
    # Rules input
    rules = {}
    st.sidebar.write("Production Rules:")
    
    if selected_preset != "Custom":
        for symbol, rule in default_rules.items():
            rules[symbol] = st.sidebar.text_input(f"{symbol} →", value=rule)
    else:
        # Custom rules interface
        num_rules = st.sidebar.number_input("Number of Rules", min_value=1, max_value=10, value=1)
        for i in range(num_rules):
            col1, col2 = st.sidebar.columns(2)
            with col1:
                symbol = st.text_input(f"Symbol {i+1}", value="F" if i == 0 else "", key=f"symbol_{i}")
            with col2:
                rule = st.text_input(f"Rule {i+1}", value="F+F-F-F+F" if i == 0 else "", key=f"rule_{i}")
            if symbol and rule:
                rules[symbol] = rule
    
    # Generation parameters
    st.sidebar.subheader("Generation Parameters")
    iterations = st.sidebar.slider("Iterations", min_value=0, max_value=8, value=default_iterations)
    angle = st.sidebar.slider("Angle (degrees)", min_value=1, max_value=180, value=default_angle)
    step_size = st.sidebar.slider("Step Size", min_value=1, max_value=20, value=10)
    
    # Animation controls
    st.sidebar.subheader("Animation")
    enable_animation = st.sidebar.checkbox("Enable Animation")
    
    if enable_animation:
        col1, col2, col3 = st.sidebar.columns(3)
        with col1:
            play_animation = st.button("▶️ Play", key="play")
        with col2:
            pause_animation = st.button("⏸️ Pause", key="pause")
        with col3:
            reset_animation = st.button("🔄 Reset", key="reset")
        
        animation_speed = st.sidebar.slider("Animation Speed (seconds)", min_value=0.1, max_value=2.0, value=0.5, step=0.1)
        
        # Initialize animation state
        if 'animation_running' not in st.session_state:
            st.session_state.animation_running = False
        if 'current_iteration' not in st.session_state:
            st.session_state.current_iteration = 0
        
        # Animation controls
        if play_animation:
            st.session_state.animation_running = True
        if pause_animation:
            st.session_state.animation_running = False
        if reset_animation:
            st.session_state.current_iteration = 0
            st.session_state.animation_running = False
    else:
        animation_speed = 0.5  # Default speed when animation is disabled
    
    # Generate button
    generate_fractal = st.sidebar.button("Generate Fractal", type="primary") or enable_animation
    
    # Main content area
    anim_speed = animation_speed if enable_animation else 0.5
    if fractal_type == "2D":
        render_2d_fractal(axiom, rules, iterations, angle, step_size, generate_fractal, enable_animation, anim_speed)
    else:
        render_3d_fractal(axiom, rules, iterations, angle, step_size, generate_fractal, enable_animation, anim_speed)

def render_2d_fractal(axiom, rules, iterations, angle, step_size, generate_fractal, enable_animation=False, animation_speed=0.5):
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("2D Fractal Visualization")
        
        # Animation or static display
        if enable_animation and st.session_state.get('animation_running', False):
            # Animation mode
            plot_placeholder = st.empty()
            
            # Update current iteration
            if st.session_state.current_iteration <= iterations:
                current_iter = st.session_state.current_iteration
                
                try:
                    # Generate L-system string for current iteration
                    lsystem = LSystem(axiom, rules)
                    fractal_string = lsystem.generate(current_iter)
                    
                    # Create turtle graphics
                    turtle = TurtleGraphics2D(angle_deg=angle, step_size=step_size)
                    points = turtle.draw(fractal_string)
                    
                    if points:
                        # Plot with matplotlib
                        fig, ax = plt.subplots(figsize=(12, 8))
                        x_coords, y_coords = zip(*points)
                        ax.plot(x_coords, y_coords, 'b-', linewidth=1)
                        ax.set_aspect('equal')
                        ax.grid(True, alpha=0.3)
                        ax.set_title(f"2D Fractal Animation - Iteration: {current_iter}/{iterations}")
                        
                        with plot_placeholder:
                            st.pyplot(fig)
                    
                    # Advance to next iteration
                    st.session_state.current_iteration += 1
                    
                    # Auto-advance animation
                    time.sleep(animation_speed)
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"Error in animation: {str(e)}")
            else:
                # Animation complete
                st.session_state.animation_running = False
                st.success("Animation complete!")
        
        elif enable_animation and not st.session_state.get('animation_running', False):
            # Animation paused - show current iteration
            current_iter = st.session_state.get('current_iteration', 0)
            if current_iter <= iterations:
                try:
                    lsystem = LSystem(axiom, rules)
                    fractal_string = lsystem.generate(current_iter)
                    
                    turtle = TurtleGraphics2D(angle_deg=angle, step_size=step_size)
                    points = turtle.draw(fractal_string)
                    
                    if points:
                        fig, ax = plt.subplots(figsize=(12, 8))
                        x_coords, y_coords = zip(*points)
                        ax.plot(x_coords, y_coords, 'b-', linewidth=1)
                        ax.set_aspect('equal')
                        ax.grid(True, alpha=0.3)
                        ax.set_title(f"2D Fractal - Iteration: {current_iter}/{iterations} (Paused)")
                        
                        st.pyplot(fig)
                    else:
                        st.info("Click Play to start animation or increase iterations.")
                        
                except Exception as e:
                    st.error(f"Error generating fractal: {str(e)}")
            else:
                st.info("Click Reset to restart animation")
        
        elif generate_fractal or st.session_state.get('auto_generate', False):
            # Static mode
            try:
                # Generate L-system string
                lsystem = LSystem(axiom, rules)
                fractal_string = lsystem.generate(iterations)
                
                # Create turtle graphics
                turtle = TurtleGraphics2D(angle_deg=angle, step_size=step_size)
                points = turtle.draw(fractal_string)
                
                if points:
                    # Plot with matplotlib
                    fig, ax = plt.subplots(figsize=(12, 8))
                    x_coords, y_coords = zip(*points)
                    ax.plot(x_coords, y_coords, 'b-', linewidth=1)
                    ax.set_aspect('equal')
                    ax.grid(True, alpha=0.3)
                    ax.set_title(f"2D Fractal - Iterations: {iterations}")
                    
                    st.pyplot(fig)
                else:
                    st.error("No valid drawing commands found in the generated string")
                    
            except Exception as e:
                st.error(f"Error generating fractal: {str(e)}")
    
    with col2:
        st.subheader("Generation Info")
        
        if generate_fractal:
            try:
                lsystem = LSystem(axiom, rules)
                fractal_string = lsystem.generate(iterations)
                
                st.write(f"**Axiom:** {axiom}")
                st.write(f"**Rules:** {rules}")
                st.write(f"**Iterations:** {iterations}")
                st.write(f"**String Length:** {len(fractal_string)}")
                
                if len(fractal_string) < 500:
                    st.write(f"**Generated String:** {fractal_string}")
                else:
                    st.write(f"**Generated String:** {fractal_string[:100]}... (truncated)")
                    
            except Exception as e:
                st.error(f"Error: {str(e)}")
        
        # Drawing commands help
        st.subheader("Drawing Commands")
        st.write("""
        - **F**: Move forward and draw
        - **f**: Move forward without drawing
        - **+**: Turn right
        - **-**: Turn left
        - **[**: Save position and angle
        - **]**: Restore position and angle
        """)

def render_3d_fractal(axiom, rules, iterations, angle, step_size, generate_fractal, enable_animation=False, animation_speed=0.5):
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("3D Fractal Visualization")
        
        # 3D visualization controls
        col3, col4 = st.columns(2)
        with col3:
            rotation_x = st.slider("Rotation X", min_value=0, max_value=360, value=45)
            rotation_y = st.slider("Rotation Y", min_value=0, max_value=360, value=45)
        with col4:
            rotation_z = st.slider("Rotation Z", min_value=0, max_value=360, value=0)
            zoom = st.slider("Zoom", min_value=0.1, max_value=3.0, value=1.0, step=0.1)
        
        # Animation or static display for 3D
        if enable_animation and st.session_state.get('animation_running', False):
            # Animation mode
            plot_placeholder = st.empty()
            
            # Update current iteration
            if st.session_state.current_iteration <= iterations:
                current_iter = st.session_state.current_iteration
                
                try:
                    # Generate L-system string for current iteration
                    lsystem = LSystem(axiom, rules)
                    fractal_string = lsystem.generate(current_iter)
                    
                    # Create 3D fractal
                    fractal_3d = Fractal3D(angle_deg=angle, step_size=step_size)
                    points = fractal_3d.generate_3d(fractal_string)
                    
                    if points:
                        # Create 3D plot with Plotly
                        x_coords, y_coords, z_coords = zip(*points)
                        
                        fig = go.Figure(data=go.Scatter3d(
                            x=x_coords,
                            y=y_coords,
                            z=z_coords,
                            mode='lines',
                            line=dict(
                                color='blue',
                                width=2
                            ),
                            name='3D Fractal'
                        ))
                        
                        # Apply transformations
                        camera = dict(
                            eye=dict(x=zoom*1.2, y=zoom*1.2, z=zoom*1.2)
                        )
                        
                        fig.update_layout(
                            title=f"3D Fractal Animation - Iteration: {current_iter}/{iterations}",
                            scene=dict(
                                xaxis_title="X",
                                yaxis_title="Y",
                                zaxis_title="Z",
                                aspectmode='cube',
                                camera=camera
                            ),
                            width=800,
                            height=600
                        )
                        
                        with plot_placeholder:
                            st.plotly_chart(fig, use_container_width=True)
                    
                    # Advance to next iteration
                    st.session_state.current_iteration += 1
                    
                    # Auto-advance animation
                    time.sleep(animation_speed)
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"Error in 3D animation: {str(e)}")
            else:
                # Animation complete
                st.session_state.animation_running = False
                st.success("3D Animation complete!")
        
        elif enable_animation and not st.session_state.get('animation_running', False):
            # Animation paused - show current iteration
            current_iter = st.session_state.get('current_iteration', 0)
            if current_iter <= iterations:
                try:
                    lsystem = LSystem(axiom, rules)
                    fractal_string = lsystem.generate(current_iter)
                    
                    fractal_3d = Fractal3D(angle_deg=angle, step_size=step_size)
                    points = fractal_3d.generate_3d(fractal_string)
                    
                    if points:
                        x_coords, y_coords, z_coords = zip(*points)
                        
                        fig = go.Figure(data=go.Scatter3d(
                            x=x_coords,
                            y=y_coords,
                            z=z_coords,
                            mode='lines',
                            line=dict(
                                color='blue',
                                width=2
                            ),
                            name='3D Fractal'
                        ))
                        
                        camera = dict(
                            eye=dict(x=zoom*1.2, y=zoom*1.2, z=zoom*1.2)
                        )
                        
                        fig.update_layout(
                            title=f"3D Fractal - Iteration: {current_iter}/{iterations} (Paused)",
                            scene=dict(
                                xaxis_title="X",
                                yaxis_title="Y",
                                zaxis_title="Z",
                                aspectmode='cube',
                                camera=camera
                            ),
                            width=800,
                            height=600
                        )
                        
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("Click Play to start 3D animation or increase iterations.")
                        
                except Exception as e:
                    st.error(f"Error generating 3D fractal: {str(e)}")
            else:
                st.info("Click Reset to restart 3D animation")
        
        elif generate_fractal or st.session_state.get('auto_generate', False):
            # Static mode
            try:
                # Generate L-system string
                lsystem = LSystem(axiom, rules)
                fractal_string = lsystem.generate(iterations)
                
                # Create 3D fractal
                fractal_3d = Fractal3D(angle_deg=angle, step_size=step_size)
                points = fractal_3d.generate_3d(fractal_string)
                
                if points:
                    # Create 3D plot with Plotly
                    x_coords, y_coords, z_coords = zip(*points)
                    
                    fig = go.Figure(data=go.Scatter3d(
                        x=x_coords,
                        y=y_coords,
                        z=z_coords,
                        mode='lines',
                        line=dict(
                            color='blue',
                            width=2
                        ),
                        name='3D Fractal'
                    ))
                    
                    # Apply transformations
                    camera = dict(
                        eye=dict(x=zoom*1.2, y=zoom*1.2, z=zoom*1.2)
                    )
                    
                    fig.update_layout(
                        title=f"3D Fractal - Iterations: {iterations}",
                        scene=dict(
                            xaxis_title="X",
                            yaxis_title="Y",
                            zaxis_title="Z",
                            aspectmode='cube',
                            camera=camera
                        ),
                        width=800,
                        height=600
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.error("No valid drawing commands found in the generated string")
                    
            except Exception as e:
                st.error(f"Error generating 3D fractal: {str(e)}")
    
    with col2:
        st.subheader("3D Generation Info")
        
        if generate_fractal:
            try:
                lsystem = LSystem(axiom, rules)
                fractal_string = lsystem.generate(iterations)
                
                st.write(f"**Axiom:** {axiom}")
                st.write(f"**Rules:** {rules}")
                st.write(f"**Iterations:** {iterations}")
                st.write(f"**String Length:** {len(fractal_string)}")
                
                if len(fractal_string) < 500:
                    st.write(f"**Generated String:** {fractal_string}")
                else:
                    st.write(f"**Generated String:** {fractal_string[:100]}... (truncated)")
                    
            except Exception as e:
                st.error(f"Error: {str(e)}")
        
        # 3D drawing commands help
        st.subheader("3D Drawing Commands")
        st.write("""
        - **F**: Move forward and draw
        - **f**: Move forward without drawing
        - **+**: Turn right (yaw)
        - **-**: Turn left (yaw)
        - **&**: Pitch down
        - **^**: Pitch up
        - **\\**: Roll left
        - **/**: Roll right
        - **|**: Turn around
        - **[**: Save position and orientation
        - **]**: Restore position and orientation
        """)
    
    # Auto-generate toggle
    st.session_state['auto_generate'] = st.checkbox("Auto-generate on parameter change")

if __name__ == "__main__":
    main()
