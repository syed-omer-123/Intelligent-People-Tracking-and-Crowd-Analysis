🧠 Intelligent People Tracking and Crowd Analysis
🚶‍♂️ Real-time People Detection, Tracking & Counting using YOLOv8


🎯 Project Overview:
This project leverages Computer Vision and Deep Learning to detect, track, and count people in real-time from a video stream.
It’s ideal for applications like:
👮‍♂️ Crowd management
🏬 Footfall analysis
🧍‍♀️ Public safety monitoring
🚇 Smart surveillance systems
✨ Key Features

✅ Detects people using YOLOv8
✅ Tracks each person with a unique ID using YOLO’s built-in tracker (SORT)
✅ Displays real-time people count in the frame
✅ Saves processed output video with bounding boxes and tracking IDs
✅ Works on any video input (CCTV, public footage, etc.)

🧰 Tech Stack:
Component	Description
🐍 Language	Python 3
💡 Framework	Ultralytics YOLOv8
🎥 Computer Vision	OpenCV
🧮 Tracker	Built-in SORT (Simple Online and Realtime Tracking)
🧾 Input	Video file or camera feed
📤 Output	Processed video with tracking annotations
⚙️ Installation

🧩 How It Works:
🎞️ Video Input — The system reads each frame using OpenCV.
🧍 Detection — YOLOv8 identifies all objects; we only keep "person" detections.
🪪 Tracking — SORT assigns a unique ID to every detected person and follows them across frames.
🔢 Counting — The number of detected people per frame is dynamically updated.
💾 Saving & Display — Frames are displayed live and saved as a new annotated video file
📊 Results

✅ Real-time tracking with bounding boxes
✅ Unique ID assigned to each detected person
✅ Dynamic people count display
✅ Output video saved automatically

🧠 Concepts Learned
🎯 Object Detection using YOLOv8
🔄 Multi-object Tracking with SORT
🧩 Frame-by-frame analysis using OpenCV
🧮 Real-time data visualization (count display)
🧱 Video output generation in Python

🚀 Future Improvements:
🔹 Use DeepSORT or ByteTrack for smoother ID tracking
🔹 Implement line crossing detection to count entries/exits
🔹 Add crowd heatmaps for density visualization
🔹 Deploy on edge devices (Raspberry Pi, Jetson Nano) for real-world use

📷 Output Preview:
🟩 Green Boxes → Detected People
🟨 Yellow Text → Total Count
🟦 Blue Labels → Unique Track IDs

🏁 Conclusion:
This project demonstrates how YOLOv8 + SORT can be combined to build a lightweight yet effective crowd analysis and tracking system.
It forms the foundation for applications like smart surveillance, people counting, and movement analytics.

👨‍💻 Developed by:
Syed Omer Hussaini
farazhussaini124@gmail.com
https://www.linkedin.com/in/syed-omer-hussaini-b023437a/
📍 Hyderabad, India
💡 Passionate about AI | ML | Computer Vision | Deep Learning