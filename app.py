import streamlit as st
import cv2
import os
import sqlite3
import pandas as pd
from deepface import DeepFace
from PIL import Image
import numpy as np
import datetime

st.title("AI Attendance System")

def log_attendance(name):
    conn = sqlite3.connect('attendance.db')
    cursor = conn.cursor()
    current_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    cursor.execute("INSERT INTO logs (name ,time) VALUES (?, ?)" , (name,current_time))
    conn.commit()
    conn.close()


img_file = st.camera_input("scan your face")

if img_file:
        img = Image.open(img_file)
        img_bgr = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
        cv2.imwrite("temp.jpg", img_bgr)

        try:
            results = DeepFace.find(img_path="temp.jpg", 
                                    db_path="student_db", 
                                    model_name='Facenet512',
                                    distance_metric='cosine',
                                    enforce_detection=False)
            
            

            if isinstance(results, list) and len(results) > 0:
                df = results[0]
                if not df.empty:
                    best_match = df.iloc[0]
                    dist = best_match['distance']
                    
                    
                    if dist < 0.50: 
                        
                        full_path = best_match['identity']
                        folder_path = os.path.dirname(full_path)
                        name = os.path.basename(folder_path)
                        log_attendance(name)
                        st.success(f"✅ Recognized: {name} (Distance: {dist:.2f})")
                       
                    else:
                        st.warning(f"🤔 Person found, but match is weak (Distance: {dist:.2f})")
                else:
                    st.error("❌ No match found in the database. Try adding more photos of yourself.")
            else:
                st.error("❌ The AI could not process the database.")

        except Exception as e:
            st.error(f"⚠️ An error occurred: {e}")

if st.button("Show Attendance Log"):
    try:
        conn = sqlite3.connect('attendance.db')
        # We use ORDER BY time DESC so the newest attendance shows at the top
        df = pd.read_sql_query("SELECT * FROM logs ORDER BY time DESC", conn)
        conn.close()

        if not df.empty:
            st.write("### Current Attendance Records")
            st.table(df)
        else:
            st.info("The log is currently empty. Scan your face to add a record!")
            
    except Exception as e:
        st.error("⚠️ The attendance table doesn't exist yet. Please run your database.py script or scan a face first.")