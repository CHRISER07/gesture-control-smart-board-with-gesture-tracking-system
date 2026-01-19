"""
Unified Gesture Control Desktop Application
Integrates PPT Control, Smartboard, and Hand Tracking with real-time hand gesture recognition.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import cv2
from PIL import Image, ImageTk
import threading
import time
from typing import Optional
import numpy as np

from config.settings import Settings
from src.core.hand_detector import HandDetector
from src.core.gesture_recognizer import GestureRecognizer
from src.controllers.ppt_controller import PPTController
from src.smartboard.canvas import CanvasManager
from src.smartboard.drawing import DrawingManager
from src.smartboard.ai_solver import AISolver
from src.utils.logger import setup_logger
from cvzone.HandTrackingModule import HandDetector as CVZoneDetector

logger = setup_logger(__name__)


class UnifiedGestureApp:
    """Unified desktop application for gesture control."""
    
    def __init__(self):
        """Initialize the application."""
        self.root = tk.Tk()
        self.root.title("Gesture Control System - Unified Desktop Application")
        self.root.geometry("1200x800")
        
        # Application state
        self.running = False
        self.current_mode = "ppt"
        self.camera_active = False
        
        # Camera and detection
        self.cap: Optional[cv2.VideoCapture] = None
        self.hand_detector_mp = None
        self.hand_detector_cvzone = None
        self.gesture_recognizer = GestureRecognizer()
        
        # Controllers
        self.ppt_controller = PPTController()
        self.canvas_manager: Optional[CanvasManager] = None
        self.drawing_manager = DrawingManager()
        self.ai_solver = AISolver()
        
        # Hand tracking state
        self.last_pan_angle = 90
        self.last_tilt_angle = 90
        self.arduino_connected = False
        
        # Performance metrics
        self.fps = 0
        self.frame_count = 0
        self.start_time = time.time()
        
        # UI Components
        self.video_label: Optional[tk.Label] = None
        self.status_var = tk.StringVar(value="Ready")
        self.fps_var = tk.StringVar(value="FPS: 0")
        self.mode_var = tk.StringVar(value="PPT Controller")
        
        # Build UI
        self.create_ui()
        
        logger.info("Unified Gesture Control App initialized")
    
    def create_ui(self):
        """Create the user interface."""
        # Menu bar
        self.create_menu_bar()
        
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Video feed
        video_frame = ttk.LabelFrame(main_frame, text="Camera Feed", padding=10)
        video_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.video_label = tk.Label(video_frame, bg="black")
        self.video_label.pack(fill=tk.BOTH, expand=True)
        
        # Right panel - Controls
        control_frame = ttk.LabelFrame(main_frame, text="Controls", padding=10, width=350)
        control_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(10, 0))
        control_frame.pack_propagate(False)
        
        # Mode selection
        mode_frame = ttk.LabelFrame(control_frame, text="Mode", padding=10)
        mode_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Radiobutton(mode_frame, text="🎤 PPT Controller", variable=self.mode_var, 
                       value="PPT Controller", command=lambda: self.switch_mode("ppt")).pack(anchor=tk.W)
        ttk.Radiobutton(mode_frame, text="🎨 Smartboard", variable=self.mode_var, 
                       value="Smartboard", command=lambda: self.switch_mode("smartboard")).pack(anchor=tk.W)
        ttk.Radiobutton(mode_frame, text="🎯 Hand Tracking", variable=self.mode_var, 
                       value="Hand Tracking", command=lambda: self.switch_mode("tracking")).pack(anchor=tk.W)
        
        # Camera controls
        camera_frame = ttk.LabelFrame(control_frame, text="Camera", padding=10)
        camera_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.start_btn = ttk.Button(camera_frame, text="▶ Start Camera", command=self.start_camera)
        self.start_btn.pack(fill=tk.X, pady=2)
        
        self.stop_btn = ttk.Button(camera_frame, text="⏹ Stop Camera", command=self.stop_camera, state=tk.DISABLED)
        self.stop_btn.pack(fill=tk.X, pady=2)
        
        # Mode-specific controls (dynamic)
        self.mode_controls_frame = ttk.LabelFrame(control_frame, text="Mode Controls", padding=10)
        self.mode_controls_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.create_ppt_controls()
        
        # Performance metrics
        metrics_frame = ttk.LabelFrame(control_frame, text="Performance", padding=10)
        metrics_frame.pack(fill=tk.X)
        
        ttk.Label(metrics_frame, textvariable=self.fps_var).pack(anchor=tk.W)
        ttk.Label(metrics_frame, textvariable=self.status_var).pack(anchor=tk.W)
        
        # Status bar
        status_bar = ttk.Frame(self.root)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        ttk.Label(status_bar, text="Status:", font=("Arial", 9)).pack(side=tk.LEFT, padx=5)
        ttk.Label(status_bar, textvariable=self.status_var, font=("Arial", 9)).pack(side=tk.LEFT)
        ttk.Label(status_bar, textvariable=self.fps_var, font=("Arial", 9)).pack(side=tk.RIGHT, padx=5)
    
    def create_menu_bar(self):
        """Create menu bar."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Settings", command=self.show_settings)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.on_closing)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="Gesture Guide", command=self.show_gesture_guide)
        help_menu.add_command(label="About", command=self.show_about)
    
    def create_ppt_controls(self):
        """Create PPT controller specific controls."""
        for widget in self.mode_controls_frame.winfo_children():
            widget.destroy()
        
        ttk.Label(self.mode_controls_frame, text="Gesture Guide:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(0, 5))
        
        gestures = [
            "👈 Index flick → Previous",
            "👉 Middle flick → Next",
            "▶️ Two fingers → Start",
            "⏹️ Pinky → Stop"
        ]
        
        for gesture in gestures:
            ttk.Label(self.mode_controls_frame, text=gesture).pack(anchor=tk.W, pady=2)
        
        self.last_action_var = tk.StringVar(value="No action yet")
        ttk.Label(self.mode_controls_frame, text="\nLast Action:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(10, 5))
        ttk.Label(self.mode_controls_frame, textvariable=self.last_action_var, foreground="green").pack(anchor=tk.W)
    
    def create_smartboard_controls(self):
        """Create smartboard specific controls."""
        for widget in self.mode_controls_frame.winfo_children():
            widget.destroy()
        
        ttk.Label(self.mode_controls_frame, text="Drawing Tools:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(0, 5))
        
        ttk.Button(self.mode_controls_frame, text="🗑️ Clear Canvas", 
                  command=self.clear_canvas).pack(fill=tk.X, pady=2)
        ttk.Button(self.mode_controls_frame, text="🧮 Solve Math", 
                  command=self.solve_math).pack(fill=tk.X, pady=2)
        
        ttk.Label(self.mode_controls_frame, text="\nGestures:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(10, 5))
        
        gestures = [
            "✏️ Index → Draw",
            "🗑️ Thumb (1s) → Erase",
            "⭕ Both hands → Circle",
            "🔄 3 fingers → Move"
        ]
        
        for gesture in gestures:
            ttk.Label(self.mode_controls_frame, text=gesture).pack(anchor=tk.W, pady=2)
        
        # AI Response
        ttk.Label(self.mode_controls_frame, text="\nAI Response:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(10, 5))
        self.ai_response_text = tk.Text(self.mode_controls_frame, height=6, wrap=tk.WORD)
        self.ai_response_text.pack(fill=tk.BOTH, expand=True)
    
    def create_tracking_controls(self):
        """Create hand tracking specific controls."""
        for widget in self.mode_controls_frame.winfo_children():
            widget.destroy()
        
        ttk.Label(self.mode_controls_frame, text="Servo Control:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(0, 5))
        
        # Pan angle
        ttk.Label(self.mode_controls_frame, text="Pan Angle:").pack(anchor=tk.W)
        self.pan_var = tk.StringVar(value="90°")
        ttk.Label(self.mode_controls_frame, textvariable=self.pan_var, font=("Arial", 12, "bold"), 
                 foreground="blue").pack(anchor=tk.W)
        
        # Tilt angle
        ttk.Label(self.mode_controls_frame, text="Tilt Angle:").pack(anchor=tk.W, pady=(10, 0))
        self.tilt_var = tk.StringVar(value="90°")
        ttk.Label(self.mode_controls_frame, textvariable=self.tilt_var, font=("Arial", 12, "bold"), 
                 foreground="blue").pack(anchor=tk.W)
        
        # Arduino status
        ttk.Label(self.mode_controls_frame, text="\nArduino:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(10, 5))
        self.arduino_status_var = tk.StringVar(value="❌ Not Connected")
        ttk.Label(self.mode_controls_frame, textvariable=self.arduino_status_var).pack(anchor=tk.W)
        
        ttk.Button(self.mode_controls_frame, text="Connect Arduino", 
                  command=self.connect_arduino).pack(fill=tk.X, pady=(5, 0))
    
    def switch_mode(self, mode: str):
        """Switch between different modes."""
        self.current_mode = mode
        logger.info(f"Switched to mode: {mode}")
        
        if mode == "ppt":
            self.create_ppt_controls()
        elif mode == "smartboard":
            self.create_smartboard_controls()
        elif mode == "tracking":
            self.create_tracking_controls()
    
    def start_camera(self):
        """Start the camera and processing."""
        if self.camera_active:
            return
        
        try:
            self.cap = cv2.VideoCapture(Settings.CAMERA_INDEX)
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, Settings.CAMERA_WIDTH)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, Settings.CAMERA_HEIGHT)
            
            if not self.cap.isOpened():
                raise RuntimeError("Could not open camera")
            
            # Initialize detectors
            self.hand_detector_mp = HandDetector(detector_type='mediapipe', max_hands=1)
            self.hand_detector_cvzone = CVZoneDetector(
                staticMode=False,
                maxHands=2,
                modelComplexity=1,
                detectionCon=Settings.CVZONE_DETECTION_CONFIDENCE,
                minTrackCon=Settings.CVZONE_MIN_TRACKING_CONFIDENCE
            )
            
            # Initialize canvas for smartboard
            self.canvas_manager = CanvasManager(Settings.CAMERA_WIDTH, Settings.CAMERA_HEIGHT)
            
            self.camera_active = True
            self.running = True
            self.start_btn.config(state=tk.DISABLED)
            self.stop_btn.config(state=tk.NORMAL)
            
            # Start processing thread
            self.processing_thread = threading.Thread(target=self.process_frames, daemon=True)
            self.processing_thread.start()
            
            self.status_var.set("Camera started")
            logger.info("Camera started successfully")
            
        except Exception as e:
            logger.error(f"Failed to start camera: {e}")
            messagebox.showerror("Camera Error", f"Failed to start camera: {str(e)}")
    
    def stop_camera(self):
        """Stop the camera."""
        self.running = False
        self.camera_active = False
        
        if self.cap:
            self.cap.release()
            self.cap = None
        
        if self.hand_detector_mp:
            self.hand_detector_mp.close()
            self.hand_detector_mp = None
        
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.status_var.set("Camera stopped")
        logger.info("Camera stopped")
    
    def process_frames(self):
        """Main processing loop for camera frames."""
        while self.running and self.cap and self.cap.isOpened():
            ret, frame = self.cap.read()
            if not ret:
                break
            
            frame = cv2.flip(frame, 1)
            
            # Process based on current mode
            if self.current_mode == "ppt":
                frame = self.process_ppt_mode(frame)
            elif self.current_mode == "smartboard":
                frame = self.process_smartboard_mode(frame)
            elif self.current_mode == "tracking":
                frame = self.process_tracking_mode(frame)
            
            # Update FPS
            self.frame_count += 1
            elapsed = time.time() - self.start_time
            if elapsed >= 1.0:
                self.fps = self.frame_count / elapsed
                self.fps_var.set(f"FPS: {self.fps:.1f}")
                self.frame_count = 0
                self.start_time = time.time()
            
            # Display frame
            self.display_frame(frame)
            
            time.sleep(0.01)  # Small delay to prevent CPU overload
    
    def process_ppt_mode(self, frame):
        """Process frame for PPT controller mode."""
        hands_data, frame = self.hand_detector_mp.find_hands(frame, draw=True)
        
        if hands_data:
            landmark_list = self.hand_detector_mp.get_landmark_list(hands_data[0])
            action = self.ppt_controller.process_gestures(landmark_list)
            
            if action:
                self.last_action_var.set(action)
                cv2.putText(frame, f"Action: {action}", (10, 30),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        return frame
    
    def process_smartboard_mode(self, frame):
        """Process frame for smartboard mode."""
        self.canvas_manager.initialize_canvases(frame)
        hands, frame = self.hand_detector_cvzone.findHands(frame, draw=True, flipType=True)
        
        if hands:
            hand1 = hands[0]
            lmList1 = hand1['lmList']
            fingers1 = self.hand_detector_cvzone.fingersUp(hand1)
            tip_of_index = lmList1[8][0:2]
            
            # Drawing
            if self.gesture_recognizer.is_drawing(fingers1):
                start, end = self.drawing_manager.continue_drawing(tip_of_index)
                self.canvas_manager.draw_line(start, end)
            
            # Erase
            elif self.gesture_recognizer.is_erasing(fingers1):
                self.drawing_manager.start_erase_gesture()
                if self.drawing_manager.check_erase_duration():
                    self.canvas_manager.clear_all(frame)
                    self.drawing_manager.clear_drawing_state()
            
            else:
                self.drawing_manager.reset_erase_gesture()
                self.drawing_manager.stop_drawing()
            
            # Two-hand gestures for circles
            if len(hands) == 2:
                hand2 = hands[1]
                lmList2 = hand2['lmList']
                fingers2 = self.hand_detector_cvzone.fingersUp(hand2)
                tip_of_index2 = lmList2[8][0:2]
                
                length, info, frame = self.hand_detector_cvzone.findDistance(
                    tip_of_index, tip_of_index2, frame, color=(255, 0, 0), scale=5
                )
                
                if self.gesture_recognizer.is_creating_circle(fingers1, fingers2):
                    center = (
                        (tip_of_index[0] + tip_of_index2[0]) // 2,
                        (tip_of_index[1] + tip_of_index2[1]) // 2
                    )
                    radius = length / 2
                    
                    if not self.drawing_manager.drawing_circle:
                        self.drawing_manager.start_circle_creation(center, radius)
                    else:
                        self.drawing_manager.update_circle(radius)
                else:
                    if self.drawing_manager.drawing_circle:
                        circle = self.drawing_manager.finish_circle()
                        if circle:
                            self.canvas_manager.add_circle(circle[0], circle[1])
        
        # Blend canvas with frame
        frame = self.canvas_manager.blend_with_frame(frame)
        return frame
    
    def process_tracking_mode(self, frame):
        """Process frame for hand tracking mode."""
        hands_data, frame = self.hand_detector_mp.find_hands(frame, draw=True)
        
        if hands_data:
            landmark_list = self.hand_detector_mp.get_landmark_list(hands_data[0])
            if len(landmark_list) >= 21:
                # Get index finger tip position
                index_tip = landmark_list[8]
                index_pos = (int(index_tip[0] * Settings.CAMERA_WIDTH), 
                           int(index_tip[1] * Settings.CAMERA_HEIGHT))
                
                # Map to servo angles
                pan_angle = int(np.interp(index_pos[0], [0, Settings.CAMERA_WIDTH], [180, 0]))
                tilt_angle = int(np.interp(index_pos[1], [0, Settings.CAMERA_HEIGHT], [0, 180]))
                
                self.last_pan_angle = pan_angle
                self.last_tilt_angle = tilt_angle
                
                self.pan_var.set(f"{pan_angle}°")
                self.tilt_var.set(f"{tilt_angle}°")
                
                # Draw tracking indicator
                cv2.circle(frame, index_pos, 15, (0, 255, 0), -1)
                cv2.putText(frame, f"Pan: {pan_angle}°", (10, 30),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                cv2.putText(frame, f"Tilt: {tilt_angle}°", (10, 60),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        return frame
    
    def display_frame(self, frame):
        """Display frame in the UI."""
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame_rgb)
        imgtk = ImageTk.PhotoImage(image=img)
        
        if self.video_label:
            self.video_label.imgtk = imgtk
            self.video_label.configure(image=imgtk)
    
    def clear_canvas(self):
        """Clear the smartboard canvas."""
        if self.canvas_manager and self.cap:
            ret, frame = self.cap.read()
            if ret:
                self.canvas_manager.clear_all(frame)
                self.drawing_manager.clear_drawing_state()
                logger.info("Canvas cleared")
    
    def solve_math(self):
        """Solve math problem using AI."""
        if not self.canvas_manager:
            return
        
        combined_canvas = self.canvas_manager.get_combined_canvas()
        if combined_canvas is not None:
            response = self.ai_solver.solve(combined_canvas)
            self.ai_response_text.delete(1.0, tk.END)
            self.ai_response_text.insert(1.0, response)
            logger.info("Math problem solved")
    
    def connect_arduino(self):
        """Connect to Arduino (placeholder)."""
        messagebox.showinfo("Arduino", "Arduino connection feature coming soon!\nFor now, angles are displayed only.")
    
    def show_settings(self):
        """Show settings dialog."""
        messagebox.showinfo("Settings", "Settings dialog coming soon!")
    
    def show_gesture_guide(self):
        """Show gesture guide."""
        guide = """
        PPT Controller Gestures:
        • Index flick → Previous slide
        • Middle flick → Next slide
        • Two fingers → Start slideshow
        • Pinky → Stop slideshow
        
        Smartboard Gestures:
        • Index finger → Draw
        • Thumb (hold 1s) → Erase
        • Both hands open → Create circle
        • Three fingers → Move circle
        
        Hand Tracking:
        • Move index finger to control servos
        • Pan/Tilt angles displayed in real-time
        """
        messagebox.showinfo("Gesture Guide", guide)
    
    def show_about(self):
        """Show about dialog."""
        about = """
        Gesture Control System v2.0
        Unified Desktop Application
        
        Features:
        • PPT Controller
        • Smartboard with AI
        • Hand Tracking Control
        
        Built with Python, OpenCV, MediaPipe
        """
        messagebox.showinfo("About", about)
    
    def on_closing(self):
        """Handle window closing."""
        if messagebox.askokcancel("Quit", "Do you want to quit?"):
            self.running = False
            self.stop_camera()
            self.root.destroy()
            logger.info("Application closed")
    
    def run(self):
        """Run the application."""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()


def main():
    """Main entry point."""
    logger.info("Starting Unified Gesture Control Application")
    app = UnifiedGestureApp()
    app.run()


if __name__ == "__main__":
    main()
