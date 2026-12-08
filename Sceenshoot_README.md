# Real-Time Object Detection – Screenshot Documentation

## 1. Main Dashboard – Application Overview

![Dashboard Overview](screenshots/p1.webp)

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

**Screenshot Path:** `screenshots/p1.webp`

---

## 2. Dashboard – Performance Overview and Technology Stack

![Dashboard Performance Overview](screenshots/p2.webp)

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

**Screenshot Path:** `screenshots/p2.webp`

---

## 3. Image Detection – Image Upload Interface

![Image Detection Interface](screenshots/p3.webp)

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

**Screenshot Path:** `screenshots/p3.webp`

---

## 4. Image Detection – Detection Results

![Image Detection Results](screenshots/p4.webp)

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

**Screenshot Path:** `screenshots/p4.webp`

---

## 5. Video Detection – Video Upload Interface

![Video Detection Interface](screenshots/p5.webp)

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

**Screenshot Path:** `screenshots/p5.webp`

---

## 6. Video Detection – Processing Results

![Video Detection Results](screenshots/p6.webp)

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

**Screenshot Path:** `screenshots/p6.webp`

---

## 7. Live Detection – Camera Interface

![Live Detection Interface](screenshots/p7.webp)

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

**Screenshot Path:** `screenshots/p7.webp`

---

## 8. Live Detection – Active Monitoring and History Saving

![Live Detection Session](screenshots/p8.webp)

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

**Screenshot Path:** `screenshots/p8.webp`

---

## 9. Detection History – History Interface

![Detection History Interface](screenshots/p9.webp)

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

**Screenshot Path:** `screenshots/p9.webp`

---

## 10. Detection History – Records and CSV Download

![Detection History Records](screenshots/p10.webp)

This screenshot provides a closer view of the Detection History table and its recorded entries.

The table displays multiple detection sessions, including image, video, and live detection activities.

Each record contains the date, time, detection source, and identified objects. The screenshot also demonstrates the Download Detection History button, which allows users to download the stored detection records.

The history is maintained in CSV format, making it convenient to store, access, and review detection information.

### Main functionalities:
- Displaying recorded detection sessions.
- Reviewing image detection records.
- Reviewing video detection records.
- Reviewing live detection records.
- Viewing identified object categories.
- Downloading detection history as a CSV file.

### Purpose:
To maintain a downloadable record of object detection activities and provide users with a convenient way to review previous results.

**Screenshot Path:** `screenshots/p10.webp`

---

## Conclusion

The screenshots demonstrate the different modules and functionalities of the Real-Time Object Detection application.

They showcase the complete workflow, beginning with the application dashboard and continuing through image detection, video processing, live camera monitoring, and detection history management.

The project integrates YOLO11 for deep learning-based object detection, OpenCV for image and video processing, and Streamlit for developing an interactive application interface.

These screenshots serve as visual documentation of the application's implementation and demonstrate its practical use of computer vision technologies.

---

**Project:** Real-Time Object Detection

**Technologies:** Python, YOLO11, OpenCV, Streamlit

**Author:** Shreya Sudheer U
