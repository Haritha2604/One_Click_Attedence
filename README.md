# One Click Attendance System

A facial recognition-based attendance system that automatically identifies students in classroom photos and marks their attendance. This system simplifies the attendance process by using AI to recognize faces in group photos, eliminating the need for manual roll calls.

## 📋 Project Overview

This system allows you to:
- Store reference images of students
- Upload a classroom photo
- Automatically identify students present in the photo
- Mark attendance with timestamps
- Export attendance records as CSV

## 📂 Project Structure

```
one_click_attendance/
│
├── students/                  # Known student images (1 image per student)
│   └── (place student images here, named after the student)
│
├── class_photos/              # Classroom photos will be saved here
│
├── encode_faces.py            # Script to encode student faces
├── main.py                    # Main Streamlit app
├── encodings.pkl              # Generated file with face data
├── attendance.csv             # Attendance records
├── requirements.txt           # Python dependencies
├── setup_ubuntu.sh            # Helper script for Ubuntu setup
└── README.md                  # This documentation
```

## 🚀 Quick Start Guide

### Prerequisites

Before you begin, make sure you have:

- **Python 3.7 or higher** installed on your system
  - [Download Python](https://www.python.org/downloads/)
  - Verify with `python --version` or `python3 --version`

- **Git** (optional, for cloning)
  - [Download Git](https://git-scm.com/downloads)

- **Student Images**
  - One clear, front-facing photo of each student
  - Preferably with good lighting and minimal background distractions

- **Operating System**
  - Ubuntu is recommended for best performance
  - Windows is also supported but may require additional setup

### Installation

#### Option 1: Download the Project

1. **Download as ZIP**:
   - Download this project as a ZIP file
   - Extract it to your preferred location
   - Open a terminal/command prompt and navigate to the extracted folder:
     ```bash
     cd path/to/one-click-attendance
     ```

#### Option 2: Clone with Git

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/one-click-attendance-system.git
   cd one-click-attendance-system
   ```

2. **Install dependencies:**
   
   **On Ubuntu (Recommended):**
   ```bash
   # Install system dependencies
   sudo apt-get update
   sudo apt-get install -y python3-pip cmake build-essential
   sudo apt-get install -y libboost-all-dev libgtk-3-dev 
   sudo apt-get install -y libboost-python-dev
   
   # Install Python dependencies
   pip3 install -r requirements.txt
   ```
   
   **On Windows:**
   ```bash
   pip install -r requirements.txt
   ```

### Setup

1. **Add student images:**
   - Place one clear frontal face image of each student in the `students/` folder
   - **IMPORTANT**: Name each image with the student's name exactly as you want it to appear in the attendance record
     - Example: `John_Smith.jpg` will be recorded as "John_Smith"
     - Example: `Maria.jpg` will be recorded as "Maria"
   - Make sure each image:
     - Contains only ONE face
     - Shows the face clearly (good lighting, minimal shadows)
     - Has the student looking directly at the camera
     - Has reasonable resolution (at least 200x200 pixels)

2. **Encode student faces:**
   ```bash
   # On Ubuntu
   python3 encode_faces.py
   
   # On Windows
   python encode_faces.py
   ```

3. **Launch the application:**
   ```bash
   # On Ubuntu
   streamlit run main.py
   
   # On Windows
   streamlit run main.py
   ```

4. **Open in browser:**
   - The app will typically be available at http://localhost:8501

### Using the Application

1. **Upload a classroom photo**:
   - Click the file upload button in the Streamlit interface
   - Select a photo that contains student faces
   - The photo will be displayed on screen

2. **Process attendance**:
   - Click the "Process Attendance" button
   - The system will:
     - Detect all faces in the uploaded image
     - Compare them with the known student faces
     - Mark students as Present/Absent

3. **Review results**:
   - The system will display a table with:
     - Student names
     - Attendance status (Present/Absent)
     - Timestamp

4. **Export attendance**:
   - Click "Download Attendance CSV" if you want to save or print the records
   - The attendance is automatically saved to `attendance.csv` in the project folder

### Understanding the Process

1. **Face Encoding**: 
   - When you run `encode_faces.py`, it converts each student's facial features into a 128-dimensional vector
   - These vectors are stored in `encodings.pkl`

2. **Face Recognition**:
   - When processing a classroom photo, the system:
     - Detects all faces in the photo
     - Encodes each detected face into a 128-dimensional vector
     - Compares these vectors with the stored student encodings
     - Identifies the closest matches

3. **Attendance Marking**:
   - Students whose faces are recognized are marked "Present"
   - Other registered students are marked "Absent"
   - All records include a timestamp

### Troubleshooting

#### No Faces Detected
- Ensure the classroom photo has clear, well-lit faces
- Try a photo with students facing the camera directly
- Check that the image is not too dark, blurry, or low-resolution

#### Incorrect Identification
- Improve the quality of student reference photos
- Make sure each student's reference photo contains only their face
- Try adjusting lighting conditions when taking classroom photos

#### Installation Issues
- For Ubuntu installation issues, run the `setup_ubuntu.sh` script:
  ```bash
  chmod +x setup_ubuntu.sh
  ./setup_ubuntu.sh
  ```
- For Windows dependency issues, try installing Visual C++ Build Tools

## Technologies Used in the One Click Attendance System

The One Click Attendance System uses the following key technologies:

## Core Technologies

1. **Python** - The primary programming language used for the entire project

2. **face_recognition** - A Python library built on dlib that provides:
   - Facial detection capabilities
   - Face encoding/embedding generation
   - Face comparison algorithms

3. **dlib** - The underlying C++ library that powers face_recognition with:
   - HOG (Histogram of Oriented Gradients) for face detection
   - CNN (Convolutional Neural Network) for facial landmark detection
   - Face recognition models for generating 128-dimensional face embeddings

4. **Streamlit** - A Python framework for creating web applications with:
   - Interactive user interface components
   - File upload capabilities
   - Data visualization elements

## Supporting Technologies

5. **OpenCV (cv2)** - Computer vision library used for:
   - Image processing and manipulation
   - Drawing facial recognition boxes on images
   - Image format conversions

6. **NumPy** - Scientific computing library for:
   - Array operations on face embeddings
   - Mathematical operations on image data

7. **Pandas** - Data manipulation library for:
   - Creating and managing attendance data
   - CSV file operations

8. **Pickle** - Python serialization module for:
   - Saving face encodings to disk
   - Loading encodings for comparison

9. **CSV** - Module for handling comma-separated values files:
   - Writing attendance records
   - Reading existing attendance data

10. **datetime** - Python module for:
    - Timestamping attendance records
    - Date and time operations

## Infrastructure

11. **File System Operations** - For:
    - Organizing student images
    - Storing classroom photos
    - Managing attendance records

These technologies work together to create a complete facial recognition-based attendance system that processes images, identifies students, and maintains attendance records.

## 📝 How to Contribute

If you want to contribute to this project:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add some amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## 📜 License

This project is available as open source under the terms of the MIT License.

## 🙏 Acknowledgments

- Face recognition powered by the [face_recognition](https://github.com/ageitgey/face_recognition) library
- UI built with [Streamlit](https://streamlit.io/)

## 📧 Contact

If you have any questions or suggestions, please open an issue in the GitHub repository.