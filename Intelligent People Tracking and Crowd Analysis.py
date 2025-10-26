#!/usr/bin/env python
# coding: utf-8

# In[23]:


import cv2
from ultralytics import YOLO
model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(r"C:\Users\SYED OMER HUSSAINI\OneDrive\Desktop\TECHZONE\DATASETS\Sample Videos\6387-191695740.mp4")

fps = cap.get(cv2.CAP_PROP_FPS)

fourcc = cv2.VideoWriter_fourcc(*"mp4v")

out = cv2.VideoWriter("Intelligent People Tracking and Crowd Analysis.mp4",fourcc,fps,(int(cap.get(3)),(int(cap.get(4)))))

while True:
    r,frame = cap.read()
    if not r:
        break
        
    results = model.track(frame,persist=True,conf=0.3,stream = True)
    count = 0
    
    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]
            conf = float(box.conf[0])
            
            if label == "person" :
                x1,y1,x2,y2 = map(int,box.xyxy[0])
                count += 1
                track_id = int(box.id[0])
                
                cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)
                cv2.putText(frame,f"ID {track_id}",(x1,y1-10),cv2.FONT_HERSHEY_SIMPLEX,(0.5),(255,255,0),2)
                
    cv2.putText(frame,f"People in frame: {count}",(20,50),cv2.FONT_HERSHEY_SIMPLEX,1.2,(0,255,255),3)
    
    cv2.imshow("People Tracking + Counting.",frame)
    
    out.write(frame)
    
    if cv2.waitKey(1) & 0xff == ord("q"):
        break
        
cap.release()
out.release()
cv2.destroyAllWindows()                
                


# In[ ]:




