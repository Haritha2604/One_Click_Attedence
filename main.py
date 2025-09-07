import streamlit as st
import cv2
import numpy as np
import face_recognition
import pickle
import pandas as pd
from datetime import datetime
import os
from pathlib import Path

# Set page configuration
st.set_page_config(
    page_title="One Click Attendance System",
    page_icon="📋",
    layout="wide"
)

@st.cache_resource
def load_encodings():
    """Load the saved face encodings"""
    try:
        with open("encodings.pkl", "rb") as f:
            data = pickle.load(f)
        return data
    except FileNotFoundError:
        st.error("Encodings file not found. Please run encode_faces.py first.")
        return None
    except Exception as e:
        st.error(f"Error loading encodings: {e}")
        return None

def normalize_name(name):
    """Normalize student name for consistent matching"""
    # Convert to lowercase for case-insensitive matching
    return name.lower().strip()

def process_attendance(image):
    """Process the uploaded image and mark attendance"""
    # Ensure the class_photos directory exists
    Path("class_photos").mkdir(exist_ok=True)
    
    # Convert the image to numpy array
    image_array = np.array(image)
    
    # Save the uploaded image
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    image_path = f"class_photos/class_{timestamp}.jpg"
    cv2.imwrite(image_path, cv2.cvtColor(image_array, cv2.COLOR_RGB2BGR))
    
    # Load encodings
    data = load_encodings()
    if data is None:
        return None
    
    known_face_encodings = data["encodings"]
    known_face_names = data["names"]
    
    # Debug information
    st.write(f"Loaded {len(known_face_names)} student encodings")
    st.write(f"Students in database: {', '.join(known_face_names)}")
    
    if not known_face_encodings:
        st.error("No face encodings found. Please add student images and run encode_faces.py")
        return None
    
    # Find faces in the uploaded image
    face_locations = face_recognition.face_locations(image_array)
    face_encodings = face_recognition.face_encodings(image_array, face_locations)
    
    # Initialize lists for attendance
    present_students = []
    
    # Loop through each face found in the uploaded image
    for face_encoding in face_encodings:
        # Compare with known faces using a more tolerant approach
        matches = face_recognition.compare_faces(known_face_encodings, face_encoding, tolerance=0.6)
        
        # Also get face distances for better matching
        face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
        
        name = "Unknown"
        
        # Use the best match based on lowest distance if there is a match
        if len(face_distances) > 0:
            best_match_index = np.argmin(face_distances)
            best_match_distance = face_distances[best_match_index]
            
            # Only accept matches with reasonable distance
            if matches[best_match_index] and best_match_distance < 0.6:
                name = known_face_names[best_match_index]
                # Add debugging info
                st.write(f"Recognized: {name} (confidence: {(1-best_match_distance)*100:.1f}%)")
        
        # Add to present students if not unknown
        if name != "Unknown" and name not in present_students:
            present_students.append(name)
    
    # Create attendance DataFrame
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    attendance_list = []
    
    # Create a map of normalized names to original names for matching
    normalized_to_original = {normalize_name(name): name for name in known_face_names}
    normalized_present = [normalize_name(student) for student in present_students]
    
    # Debug information
    st.write("Recognized students:", present_students)
    
    # Mark all students (present or absent)
    for student in known_face_names:
        # Check presence using normalized names for case-insensitive matching
        status = "Present" if normalize_name(student) in normalized_present else "Absent"
        attendance_list.append({
            "Name": student,
            "Status": status,
            "Timestamp": now
        })
    
    attendance_df = pd.DataFrame(attendance_list)
    
    # Save to CSV
    csv_path = "attendance.csv"
    if os.path.exists(csv_path):
        # Append to existing file
        existing_df = pd.read_csv(csv_path)
        updated_df = pd.concat([existing_df, attendance_df], ignore_index=True)
        updated_df.to_csv(csv_path, index=False)
    else:
        # Create new file
        attendance_df.to_csv(csv_path, index=False)
    
    return attendance_df

def main():
    # App title and description
    st.title("One Click Attendance System")
    st.write("Upload a classroom photo to mark attendance automatically")
    
    # Sidebar with information
    with st.sidebar:
        st.header("How It Works")
        st.write("""
        1. Upload a photo containing students' faces
        2. Click 'Process Attendance'
        3. View the attendance results
        4. Download the attendance CSV if needed
        """)
        
        st.header("Statistics")
        try:
            encodings = load_encodings()
            if encodings:
                st.write(f"Total students registered: {len(encodings['names'])}")
                st.write(f"Students: {', '.join(encodings['names'])}")
        except:
            st.write("No student data available")
    
    # Upload image
    uploaded_file = st.file_uploader("Choose a classroom image", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        # Display uploaded image
        image = face_recognition.load_image_file(uploaded_file)
        st.image(image, caption="Uploaded Classroom Image", use_column_width=True)
        
        # Process button
        if st.button("Process Attendance"):
            with st.spinner("Processing attendance..."):
                attendance_df = process_attendance(image)
                
                if attendance_df is not None:
                    # Display results
                    st.success(f"Attendance processed successfully! {sum(attendance_df['Status'] == 'Present')} students present.")
                    
                    # Display attendance table
                    st.subheader("Attendance Results")
                    st.dataframe(attendance_df)
                    
                    # Option to download CSV
                    csv = attendance_df.to_csv(index=False)
                    st.download_button(
                        label="Download Attendance CSV",
                        data=csv,
                        file_name=f"attendance_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                        mime="text/csv"
                    )

if __name__ == "__main__":
    main()
