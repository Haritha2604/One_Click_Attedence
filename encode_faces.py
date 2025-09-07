import face_recognition
import os
import pickle
import cv2
import numpy as np
from pathlib import Path

def encode_faces():
    """
    Encode all student faces from the students/ directory
    and save the encodings to a pickle file
    """
    print("[INFO] Encoding student faces...")
    
    # Path to student images directory
    students_dir = Path("students")
    
    # Create directory if it doesn't exist
    if not students_dir.exists():
        print(f"[INFO] Creating {students_dir} directory")
        students_dir.mkdir(parents=True, exist_ok=True)
    
    # Dictionary to store names and their encodings
    known_face_encodings = []
    known_face_names = []
    
    # Print all files in student directory for debugging
    print("[DEBUG] Files in students directory:")
    for file in students_dir.glob("*"):
        print(f"  - {file.name}")
    
    # Loop through each image file in the students directory
    for img_path in students_dir.glob("*"):
        # Skip non-image files
        if img_path.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
            continue
        
        # Get student name from filename (without extension)
        student_name = img_path.stem
        print(f"[INFO] Processing image for student: {student_name}")
        
        try:
            # Load the image
            image = face_recognition.load_image_file(img_path)
            print(f"[INFO] Image loaded successfully: {img_path}")
            print(f"[INFO] Image shape: {image.shape}")
            
            # For debugging - check if image is loaded correctly
            if image is None or image.size == 0:
                print(f"[ERROR] Image is empty: {img_path}")
                continue
                
            # Get face encodings from the image - use more lenient model
            face_locations = face_recognition.face_locations(image, model="hog")
            print(f"[INFO] Detected {len(face_locations)} faces in image")
            
            if not face_locations:
                print(f"[WARNING] No face found in {img_path}. Skipping...")
                continue
                
            face_encodings = face_recognition.face_encodings(image, face_locations)
            
            # If no encodings generated, skip this image
            if not face_encodings:
                print(f"[WARNING] Could not encode face in {img_path}. Skipping...")
                continue
            
            # Use the first face found (assuming one face per student image)
            encoding = face_encodings[0]
            
            # Add to our lists
            known_face_encodings.append(encoding)
            known_face_names.append(student_name)
            
            print(f"[SUCCESS] Encoded face for {student_name}")
        
        except Exception as e:
            print(f"[ERROR] Could not process {img_path}: {e}")
    
    print(f"[INFO] Total faces encoded: {len(known_face_encodings)}")
    
    # Save the encodings to a pickle file
    data = {
        "encodings": known_face_encodings,
        "names": known_face_names
    }
    
    with open("encodings.pkl", "wb") as f:
        pickle.dump(data, f)
    
    print("[INFO] Face encodings saved to encodings.pkl")

if __name__ == "__main__":
    encode_faces()
