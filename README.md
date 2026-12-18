# Real-Time-Object-Detection

A real-time object detection application built using Python, YOLO, OpenCV, and Streamlit. Detect multiple objects in images, videos, and live camera feeds with bounding boxes, labels, and confidence scores. Features an interactive dashboard, multiple detection modes, and detection history.

# Real-Time Object Detection Using YOLO, OpenCV & Streamlit

A Python-based computer vision application developed to detect, identify, and locate multiple objects in images, videos, and live camera feeds using the YOLO deep learning model. Built with OpenCV and Streamlit, this project combines deep learning, image processing, and an interactive web interface to provide a practical object detection experience.

The application allows users to explore different object detection workflows through a single interface. It supports image uploads, video processing, and live camera detection, displaying identified objects with bounding boxes, class labels, and confidence scores.

---

# Real-Time Object Detection – Screenshot Documentation

## 1. Main Dashboard – Application Overview

![Dashboard Overview](screenshots/p1.jpeg)

The Main Dashboard is the landing interface of the Real-Time Object Detection application. It introduces the computer vision platform and provides an overview of its capabilities.

The interface displays the application branding, navigation menu, and an introductory section with the heading "SEE MORE. UNDERSTAND BETTER." It briefly explains the purpose of the platform and its use of deep learning for intelligent visual analysis.

The navigation menu provides access to five major sections: Dashboard, Image Detection, Video Detection, Live Detection, and Detection History.

### Main functionalities:
- Displaying the application introduction.
- Providing navigation between detection modules.
- Presenting the computer vision platform overview.
- Showing the available detection workflows.
- Providing access to different application features.

### Purpose:
To provide a centralized starting point for users to explore the Real-Time Object Detection application.

**Screenshot Path:** `screenshots/p1.jpeg`

---

## 2. Dashboard – Performance Overview and Technology Stack

![Dashboard Performance Overview](screenshots/p2.jpeg)

This screenshot displays the performance overview and detection workspace section of the Dashboard.

The Performance Overview presents four indicators:

1. **Total Detections:** Displays the total number of recorded detection sessions. The screenshot shows 12.
2. **Objects Identified:** Displays the total number of identified objects. The screenshot shows 41.
3. **Images Processed:** Displays the number of processed images. The screenshot shows 8.
4. **System Status:** Indicates the current application status, displayed as READY.

Below the performance indicators, the Detection Workspace section introduces three available workflows: Image Analysis, Video Analysis, and Live Monitoring.

The Technology Stack section highlights the technologies used to develop the application, including YOLO, OpenCV, and Streamlit.

### Main functionalities:
- Displaying detection performance statistics.
- Showing the number of identified objects.
- Presenting image processing information.
- Indicating application readiness.
- Introducing the available detection workflows.
- Displaying the technology stack.

### Purpose:
To provide users with a quick overview of detection activity, available workflows, and the technologies powering the application.

**Screenshot Path:** `screenshots/p2.jpeg`

---

## 3. Image Detection – Image Upload Interface

![Image Detection Interface](screenshots/p3.jpeg)

The Image Detection module allows users to upload images and perform object detection using the YOLO11 Nano model.

The interface provides an image upload component that supports image files such as JPG and PNG. Users can select an image from their computer and provide it as input for the detection process.

The module also provides a confidence threshold control, allowing users to specify the minimum confidence level for displaying object detection results.

### Main functionalities:
- Uploading image files.
- Supporting JPG and PNG image formats.
- Providing a confidence threshold control.
- Submitting images for object detection.
- Preparing visual input for YOLO-based analysis.

### Purpose:
To provide an interface for uploading images and configuring object detection before analyzing the visual content.

**Screenshot Path:** `screenshots/p3.jpeg`

---

## 4. Image Detection – Detection Results

![Image Detection Results](screenshots/p4.jpeg)

This screenshot demonstrates the output generated after processing an uploaded image through the YOLO object detection model.

The application identifies objects present in the image and displays the detection results with visual annotations.

The screenshot shows a detected cat with a confidence score of 94.07%. A green status message indicates that one object has been detected successfully.

The application also provides an option to download the annotated detection image for future reference.

### Main functionalities:
- Identifying objects in uploaded images.
- Displaying the total number of detected objects.
- Showing predicted object labels.
- Displaying individual confidence scores.
- Generating annotated detection images.
- Providing an option to download detection results.

### Purpose:
To present the results of image-based object detection in a visual and understandable format.

**Screenshot Path:** `screenshots/p4.jpeg`

---

## 5. Video Detection – Video Upload Interface

![Video Detection Interface](screenshots/p5.jpeg)

The Video Detection module allows users to upload video files for object detection using the YOLO model.

The interface provides a video upload component with support for formats such as MP4, AVI, and MOV.

Users can select a video file and configure the confidence threshold before starting the detection process.

The application uses OpenCV to read and process the video frames, while YOLO identifies objects within those frames.

### Main functionalities:
- Uploading video files.
- Supporting MP4, AVI, and MOV formats.
- Configuring the detection confidence threshold.
- Processing video frames using OpenCV.
- Running YOLO-based object detection on video input.

### Purpose:
To provide an interface for submitting video files and configuring the object detection process.

**Screenshot Path:** `screenshots/p5.jpeg`

---

## 6. Video Detection – Processing Results

![Video Detection Results](screenshots/p6.jpeg)

This screenshot demonstrates the results generated after successfully processing an uploaded video.

The application displays a success notification indicating that video detection has been completed. The screenshot shows that 88 frames were processed.

The Detection Results section presents the annotated video output, where objects are identified across the processed frames.

Detected objects are highlighted with bounding boxes, class labels, and confidence scores.

### Main functionalities:
- Processing video frames.
- Displaying video detection completion status.
- Reporting the number of processed frames.
- Identifying objects throughout the video.
- Displaying annotated detection results.
- Presenting object labels and confidence information.

### Purpose:
To demonstrate the application's ability to perform object detection across video frames and generate annotated video results.

**Screenshot Path:** `screenshots/p6.jpeg`

---

## 7. Live Detection – Camera Interface

![Live Detection Interface](screenshots/p7.jpeg)

The Live Detection module provides an interface for performing object detection using a live camera feed.

The screenshot shows the Live Monitoring section, where users can access the camera interface and initiate a live detection session.

The interface includes a Start button and a device selection option, allowing users to select the available camera device.

The live camera stream is used as the input source for real-time object detection.

### Main functionalities:
- Providing access to a live camera feed.
- Starting a live detection session.
- Selecting an available camera device.
- Receiving video frames from the camera.
- Supporting real-time object detection.

### Purpose:
To provide a camera-based interface for monitoring visual input and performing object detection in real time.

**Screenshot Path:** `screenshots/p7.jpeg`

---

## 8. Live Detection – Active Monitoring and History Saving

![Live Detection Session](screenshots/p8.jpeg)

This screenshot demonstrates an active live detection session.

The camera interface displays the running video stream and provides controls to stop the session and select a camera device.

The application also includes a Save Live Detection History button. This allows users to save information about detected objects from the live monitoring session into the detection history.

This feature connects real-time object detection with the application's history management functionality.

### Main functionalities:
- Displaying the active camera stream.
- Managing the live detection session.
- Providing a Stop control.
- Selecting the camera device.
- Saving live detection records.
- Maintaining a record of detected objects.

### Purpose:
To demonstrate active camera monitoring and the ability to preserve live detection information for future reference.

**Screenshot Path:** `screenshots/p8.jpeg`

---

## 9. Detection History – History Interface

![Detection History Interface](screenshots/p9.jpeg)

The Detection History module provides an overview of previously recorded object detection activities.

The interface contains a navigation menu and a dedicated Detection History section. It presents detection records in a structured table.

The history table includes four important fields:

1. **Date:** Displays the date on which the detection activity was recorded.
2. **Time:** Displays the time of the detection activity.
3. **Source:** Identifies the input source, such as Image, Video, or Live.
4. **Detected Objects:** Displays the object categories identified during the detection process.

The records allow users to review previous detection sessions and understand which objects were identified.

### Main functionalities:
- Displaying previous detection records.
- Recording detection dates and times.
- Identifying the source of each detection.
- Displaying detected object categories.
- Organizing detection information in a table.

### Purpose:
To provide a centralized interface for reviewing and managing previously recorded object detection activities.

**Screenshot Path:** `screenshots/p9.jpeg`

---

## 10. Detection History – Records and CSV Download

![Detection History Records](screenshots/p10.jpeg)

This screenshot provides a closer view of the Detection History table and its recorded entries.

The table displays multiple detection sessions, including image, video, and live detection activities.

Each record contains the date, time, detection source, and identified objects. The screenshot also demonstrates the Download Detection History button, which allows users to download the stored detection records.

The history is maintained in CSV format, making it convenient to store, access, and review detection information.

---

## Project Overview

Real-Time Object Detection is a computer vision project designed to recognize and locate objects within visual data using deep learning techniques.

The application uses the YOLO (You Only Look Once) object detection framework, which processes visual input and predicts the objects present in each image or video frame. Detected objects are represented using bounding boxes, along with their corresponding class names and confidence scores.

The project integrates YOLO with OpenCV for image and video processing and Streamlit for building an interactive application interface.

Users can choose between different detection modes depending on the type of input they want to analyze. The application also includes a dashboard for navigating its features and a detection history section for maintaining records of previous detection activities.

This project demonstrates how modern computer vision technologies can be integrated into a practical Python application.

## Features

### 1. Image Detection

The Image Detection module allows users to upload images and perform object detection using the YOLO model.

Features include:

- Upload image files directly through the application.
- Detect multiple objects within a single image.
- Identify recognized objects using the YOLO model.
- Display bounding boxes around detected objects.
- Show object class labels.
- Display confidence scores for individual detections.
- Present annotated images with detection results.
- View identified objects and their detection information.

This module provides a simple way to analyze images and understand how object detection models identify different objects in visual content.

### 2. Video Detection

The Video Detection module processes uploaded video files and identifies objects across individual video frames.

Features include:

- Upload video files for object detection.
- Process videos frame by frame using OpenCV.
- Apply YOLO object detection to video frames.
- Identify multiple objects throughout the video.
- Draw bounding boxes around detected objects.
- Display object labels and confidence scores.
- Generate annotated video output.
- Maintain detection information for processed videos.

This module demonstrates how computer vision techniques can be applied to video analysis rather than processing only individual images.

### 3. Live Object Detection

The Live Detection module provides an interface for performing object detection using a live camera feed.

Features include:

- Access a live camera stream through the application.
- Process incoming video frames.
- Perform object detection using YOLO.
- Identify objects in real time.
- Display detected objects with visual annotations.
- Support interactive live monitoring.

This feature demonstrates the use of deep learning models in real-time visual applications.

### 4. Dashboard

The Dashboard serves as the main overview page of the application.

Features include:

- Display the application introduction.
- Present an overview of the detection platform.
- Show detection performance statistics.
- Provide access to the available detection workflows.
- Display information about the technologies used.
- Offer a centralized starting point for navigating the application.

The dashboard is designed to provide a clear overview of the application's capabilities and available features.

### 5. Detection History

The Detection History module maintains records of previous detection activities.

Features include:

- Store detection records in a CSV file.
- Record the source of detection activities.
- Maintain information about identified objects.
- Track previous image and video detection sessions.
- Provide a history of completed detection activities.

The application uses CSV-based storage to maintain detection records locally, allowing users to refer to previously processed inputs.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language used to develop the application |
| YOLO (Ultralytics) | Deep learning model used for object detection |
| OpenCV | Image processing, video processing, and frame handling |
| Streamlit | Development of the interactive web application interface |
| NumPy | Numerical operations and array processing |
| Pillow | Image loading and handling |
| Pandas | Data analysis support |

### Technology Overview

**Python:** Used as the primary programming language to implement the application's functionality and integrate the different libraries.

**YOLO:** Used to detect and identify objects in images and video frames through deep learning.

**OpenCV:** Used for image manipulation, video reading, frame processing, and visual annotation.

**Streamlit:** Used to create an interactive interface that allows users to access different detection modules through a web browser.

**NumPy:** Supports numerical operations and array-based image processing.

**Pillow:** Provides image handling functionality for uploaded image files.

---

## Installation and Setup

Follow the instructions below to download, configure, and run the project on your local computer.

### Prerequisites

Make sure the following software is installed:

- Python 3.11
- Visual Studio Code
- Git
- A modern web browser
- Internet connection for installing dependencies and downloading model weights when required

### Step 1: Clone the Repository

Open your terminal or VS Code terminal and execute:

```bash
git clone https://github.com/shreyasudheer504-dev/Real-Time-Object-Detection.git
```

Navigate into the project directory:

```bash
cd Real-Time-Object-Detection
```

### Step 2: Create a Virtual Environment

Creating a virtual environment helps keep the project's Python dependencies separate from other Python projects.

Run:

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

After activation, the terminal should display the virtual environment name.

### Step 4: Install Dependencies

Install the required Python packages using:

```bash
pip install -r requirements.txt
```

This installs the libraries needed to run the application.

### Step 5: Run the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

Streamlit will start a local application server and display the address where the application can be accessed.

---

## How to Use the Application

Once the application is running, follow these steps:

1. Open the application in your web browser.
2. Start from the Dashboard to explore the application overview.
3. Navigate to Image Detection to upload and analyze an image.
4. Navigate to Video Detection to upload and process a video.
5. Open Live Detection to use a camera feed for real-time object detection.
6. Visit Detection History to review previously recorded detection activities.
7. Explore the available information and results within each section.

Each detection mode provides a different way to analyze visual input using the YOLO model.

---

## Project Structure

The project is organized into the following files:

```text
Real-Time-Object-Detection/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
├── .gitignore
│
└── detection_history.csv
```

### File Description

| File | Description |
|---|---|
| `app.py` | Main Python file containing the Streamlit application and object detection functionality |
| `requirements.txt` | Contains the Python dependencies required to run the project |
| `README.md` | Project documentation, installation instructions, and feature descriptions |
| `.gitignore` | Specifies files and folders that should not be uploaded to GitHub |
| `detection_history.csv` | Stores local detection history records when generated by the application |

Additional files, such as YOLO model weights, may be downloaded or generated when the application runs.

---

## Object Detection Model

This project uses the **YOLO11 Nano model (`yolo11n.pt`)** from Ultralytics.

YOLO stands for You Only Look Once. It is a deep learning-based object detection framework designed to identify objects and predict their locations within visual data.

The model processes input images or video frames and produces detection results containing:

- Object class information.
- Bounding box coordinates.
- Confidence scores.
- Identified object categories.

The YOLO11 Nano model is used as the detection model in this application.

For more information about YOLO, visit the official documentation:

https://docs.ultralytics.com/

---

## Project Objectives

The primary objectives of this project are:

- Understand the fundamentals of computer vision and object detection.
- Explore deep learning-based object recognition.
- Implement YOLO using Python.
- Process images and video files using OpenCV.
- Develop a real-time detection workflow using a camera feed.
- Build an interactive web application using Streamlit.
- Display detection results through bounding boxes and confidence scores.
- Maintain detection records using CSV storage.
- Gain practical experience in integrating multiple Python libraries into one application.

---

## Applications of Object Detection

Object detection is an important area of computer vision with applications across several fields.

Some potential application areas include:

- **Surveillance:** Identifying objects within camera footage.
- **Traffic Monitoring:** Detecting vehicles and other road objects.
- **Retail:** Recognizing products and monitoring store environments.
- **Smart Systems:** Supporting automated visual recognition tasks.
- **Industrial Applications:** Identifying objects during visual inspection.
- **Computer Vision Research:** Experimenting with deep learning-based object recognition.

This project provides a basic practical implementation that can be extended for different computer vision use cases.

---

## Future Improvements

The project can be further enhanced with additional functionality and performance improvements.

Possible future developments include:

- Integration of additional YOLO model versions.
- Improved detection performance and processing speed.
- Advanced detection statistics and visual analytics.
- Downloadable detection reports.
- Enhanced detection history management.
- Object tracking across video frames.
- Support for additional input formats.
- More advanced camera monitoring features.
- Cloud deployment to make the application accessible through a public URL.

---

## Running the Project Locally

This project is currently designed to run locally on the developer's computer. It is not deployed as a public web application.

To start the application, open the project directory in VS Code, activate the virtual environment, and execute:

```bash
streamlit run app.py
```

After starting the application, Streamlit will provide a local address.

**Local URL:**

```text
http://localhost:8501
```

**Alternative Local URL:**

```text
http://127.0.0.1:8501
```

Copy either address into your web browser to open the application.

These URLs are accessible only from the computer where the Streamlit application is running. They are not public internet links and cannot be used by other people to access the application from their own devices.

The project source code and documentation are available in this GitHub repository, while the application itself runs locally.

---

## Author

**Shreya Sudheer U**

GitHub Profile:  
https://github.com/shreyasudheer504-dev

Project Repository:  
https://github.com/shreyasudheer504-dev/Real-Time-Object-Detection

LinkedIn Profile: 
https://www.linkedin.com/in/shreya-sudheer-7641b9345/


---

## Acknowledgements

This project uses the following open-source technologies and resources:

- [Ultralytics YOLO](https://docs.ultralytics.com/) — Object detection framework.
- [OpenCV](https://opencv.org/) — Computer vision and image processing library.
- [Streamlit](https://streamlit.io/) — Interactive application development framework.
- [Python](https://www.python.org/) — Programming language.

---

**Developed as a learning project to explore Python programming, deep learning, computer vision, and real-time object detection.**
