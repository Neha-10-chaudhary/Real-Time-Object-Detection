from flask import Flask, Response
import cv2
import numpy as np
from ultralytics import YOLO
import os

app = Flask(__name__)

print("🚀 Starting Object Detection Application...")

# Initialize YOLO model
try:
    print("📦 Loading YOLO model (this may download on first run)...")
    model = YOLO('yolov8n.pt')
    print("✅ YOLO model loaded successfully!")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    model = None

def generate_frames():
    """Generate video frames with object detection"""
    camera = cv2.VideoCapture(0)
    
    if not camera.isOpened():
        print("❌ Error: Could not open webcam")
        return
    
    print("✅ Webcam started successfully!")
    print("🎥 Object detection is running...")
    
    while True:
        success, frame = camera.read()
        if not success:
            break
        
        # Process frame with YOLO if model is loaded
        if model is not None:
            try:
                results = model(frame, verbose=False)
                annotated_frame = results[0].plot()
                ret, buffer = cv2.imencode('.jpg', annotated_frame)
                frame_bytes = buffer.tobytes()
            except Exception as e:
                # Fallback to original frame if detection fails
                ret, buffer = cv2.imencode('.jpg', frame)
                frame_bytes = buffer.tobytes()
        else:
            # No model, just send original frame
            ret, buffer = cv2.imencode('.jpg', frame)
            frame_bytes = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/')
def index():
    """Simple HTML page"""
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Object Detection</title>
        <style>
            body { font-family: Arial; margin: 40px; background: #f0f0f0; }
            .container { max-width: 800px; margin: 0 auto; background: white; padding: 20px; border-radius: 10px; }
            h1 { color: #333; text-align: center; }
            .video-container { text-align: center; margin: 20px 0; }
            img { max-width: 100%; border: 3px solid #ddd; border-radius: 5px; }
            .status { text-align: center; color: #666; padding: 10px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎥 Real-Time Object Detection</h1>
            <div class="status">✅ System is running! Point your webcam at objects.</div>
            <div class="video-container">
                <img src="/video_feed" alt="Live Detection">
            </div>
            <div class="status">
                <p>Objects will be detected automatically with bounding boxes</p>
                <p>Refresh page if video doesn't appear</p>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    print("🌐 Starting web server at http://localhost:5000")
    print("📱 Open the above URL in your browser")
    app.run(host='0.0.0.0', port=5000, debug=True)