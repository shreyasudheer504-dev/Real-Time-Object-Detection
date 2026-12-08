import streamlit as st
import cv2
import numpy as np
from PIL import Image
from io import BytesIO
from ultralytics import YOLO
import tempfile
import os
import subprocess
import imageio_ffmpeg
import pandas as pd


# LOAD YOLO MODEL
@st.cache_resource
def load_model():
    return YOLO("yolo11n.pt")
# DETECTION HISTORY
import csv
from datetime import datetime

HISTORY_FILE = "detection_history.csv"

def save_detection(source, objects):
    file_exists = os.path.exists(HISTORY_FILE)

    with open(HISTORY_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Date", "Time", "Source", "Detected Objects"])

        now = datetime.now()

        writer.writerow([
            now.strftime("%Y-%m-%d"),
            now.strftime("%H:%M:%S"),
            source,
            ", ".join(objects)
        ])

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="VISION AI | OBJECT DETECTION",
    page_icon="V",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

.stApp {
    background: #090b10;
    color: #e8eaf0;
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stSidebar"] {
    background: #0d1018;
    border-right: 1px solid #202632;
}

[data-testid="stSidebar"] * {
    font-family: 'DM Sans', sans-serif;
}

.main .block-container {
    padding-top: 3rem;
    padding-bottom: 4rem;
    max-width: 1450px;
}

.brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 27px;
    font-weight: 700;
    letter-spacing: -1px;
    color: #ffffff;
}

.brand span {
    color: #568cff;
}

.brand-caption {
    color: #687386;
    font-size: 10px;
    letter-spacing: 3px;
    margin-top: 5px;
}

.eyebrow {
    color: #6195ff;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
    margin-bottom: 15px;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(38px, 5vw, 66px);
    font-weight: 600;
    letter-spacing: -3px;
    line-height: 1.08;
    color: #f4f6fb;
}

.hero-title span {
    color: #6195ff;
}

.hero-description {
    color: #8993a5;
    font-size: 15px;
    line-height: 1.8;
    max-width: 650px;
    margin-top: 20px;
}

.section-heading {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 19px;
    font-weight: 600;
    letter-spacing: 1px;
    color: #f0f2f7;
}

.section-caption {
    font-size: 12px;
    color: #778297;
    letter-spacing: 1px;
}

.stat-number {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 35px;
    font-weight: 600;
    color: #f4f6fb;
}

.stat-label {
    color: #8490a3;
    font-size: 11px;
    letter-spacing: 2px;
    margin-top: 5px;
}

.stat-column {
    border-top: 1px solid #283143;
    padding-top: 20px;
}

.horizontal-line {
    height: 1px;
    background: #222a38;
    margin-top: 38px;
    margin-bottom: 38px;
}

.feature-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 17px;
    font-weight: 600;
    color: #edf1f8;
}

.feature-description {
    color: #8993a5;
    font-size: 13px;
    line-height: 1.7;
    margin-top: 9px;
}

.feature-number {
    color: #568cff;
    font-size: 12px;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

.status-dot {
    color: #64d6a0;
    font-size: 12px;
    letter-spacing: 1px;
}

div[data-testid="stRadio"] > label {
    color: #718096;
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 700;
}

div[data-testid="stRadio"] label {
    color: #aeb8c9;
    font-size: 13px;
}

div[data-testid="stRadio"] [data-testid="stMarkdownContainer"] p {
    font-size: 13px;
}

.stButton > button {
    background: #568cff;
    color: #ffffff;
    border: none;
    border-radius: 3px;
    padding: 10px 23px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #3974e6;
    color: #ffffff;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif;
}
/* LARGER NAVIGATION FONT */
div[data-testid="stRadio"] label,
div[data-testid="stRadio"] label p,
div[data-testid="stRadio"] label span {
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: 17px !important;
    font-weight: 300 !important;
    letter-spacing: 0.3px !important;
}

/* BALANCED TOP SPACING */
[data-testid="stMain"] .block-container {
    padding-top: 2rem !important;
}

/* HEADER HEIGHT AND ALIGNMENT */
.topline {
    height: 65px !important;
    display: flex !important;
    align-items: center !important;
    margin-top: 0 !important;
    padding-top: 8px !important;
    box-sizing: border-box !important;
}

.topline {
    margin-top: 0 !important;
    padding-top: 0 !important;
}
/* BIG, BOLD TOP NAVIGATION */

div[data-testid="stRadio"] [role="radiogroup"] label {
    font-family: 'Inter', sans-serif !important;
    font-size: 19px !important;
    font-weight: 800 !important;
    letter-spacing: 0.2px !important;
    color: #F4F6FB !important;
    padding: 12px 16px 15px !important;
}

/* NAVIGATION TEXT */
div[data-testid="stRadio"] [role="radiogroup"] label p,
div[data-testid="stRadio"] [role="radiogroup"] label span {
    font-family: 'Inter', sans-serif !important;
    font-size: 19px !important;
    font-weight: 800 !important;
    color: #F4F6FB !important;
}

/* SELECTED PAGE — ELECTRIC BLUE */
div[data-testid="stRadio"] [role="radiogroup"] label:has(input:checked),
div[data-testid="stRadio"] [role="radiogroup"] label:has(input:checked) p,
div[data-testid="stRadio"] [role="radiogroup"] label:has(input:checked) span {
    color: #229DFB !important;
}

/* HOVER EFFECT */
div[data-testid="stRadio"] [role="radiogroup"] label:hover,
div[data-testid="stRadio"] [role="radiogroup"] label:hover p {
    color: #229DFB !important;
}
/* SAME FONT TYPEFACE AS HERO HEADLINE */

.section-kicker,
.metric-label,
.metric-value {
    font-family: 'Inter', sans-serif !important;}
.hero-title {
    font-weight: 700 !important;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# TOP WEBSITE NAVIGATION
# --------------------------------------------------

st.markdown("""
<style>
header[data-testid="stHeader"] {
    background: #090b10;
}

.top-brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 27px;
    font-weight: 700;
    letter-spacing: -1px;
    color: #ffffff;
}

.top-brand span {
    color: #568cff;
}

.top-caption {
    color: #687386;
    font-size: 9px;
    letter-spacing: 2.5px;
    margin-top: 3px;
}

div[data-testid="stRadio"] > label {
    display: none;
}

div[data-testid="stRadio"] > div {
    gap: 8px;
    flex-wrap: wrap;
}

div[data-testid="stRadio"] label {
    border-radius: 3px;
    padding: 7px 11px;
    color: #aeb8c9;
    font-size: 12px;
    font-weight: 600;
}

div[data-testid="stRadio"] label:has(input:checked) {
    background: #172b4d;
    color: #70a0ff;
}

div[data-testid="stRadio"] input {
    display: none;
}

.top-divider {
    height: 1px;
    background: #222a38;
    margin: 18px 0 32px 0;
}
</style>
""", unsafe_allow_html=True)

brand_col, status_col = st.columns([2, 1])

with brand_col:
    st.markdown("""
    <div class="top-brand">VISION<span>AI</span></div>
    <div class="top-caption">INTELLIGENT VISION SYSTEM</div>
    """, unsafe_allow_html=True)

with status_col:
    st.markdown(
        "<div style='text-align:right;color:#64d6a0;"
        "font-size:11px;padding-top:12px;letter-spacing:1px;'>"
        "● APPLICATION ONLINE</div>",
        unsafe_allow_html=True
    )

st.markdown('<div class="top-divider"></div>', unsafe_allow_html=True)

page = st.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Image Detection",
        "Video Detection",
        "Live Detection",
        "Detection History",
    ],
    horizontal=True,
    label_visibility="collapsed"
)

st.markdown('<div class="top-divider"></div>', unsafe_allow_html=True)
st.markdown("""
<style>

/* MATCH NAVIGATION FONT WITH HERO HEADLINE */

div[data-testid="stRadio"] label,
div[data-testid="stRadio"] label p,
div[data-testid="stRadio"] label span,
div[data-testid="stRadio"] label div {
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    letter-spacing: -0.3px !important;
}

/* NAVIGATION FONT SIZE */

div[data-testid="stRadio"] label p {
    font-size: 13px !important;
}

</style>
""", unsafe_allow_html=True)
# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.markdown(
        '<div class="eyebrow">COMPUTER VISION / OVERVIEW</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="hero-title">
        SEE MORE.<br>
        <span>UNDERSTAND BETTER.</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="hero-description">
        An intelligent object detection platform powered by deep learning.
        Analyze images, process video streams and identify objects
        with precision using the YOLO detection framework.
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="horizontal-line"></div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="eyebrow">01 / PERFORMANCE OVERVIEW</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    total_detections = 0
    objects_identified = 0
    images_processed = 0

    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                total_detections += 1

                detected = row.get("Detected Objects", "").strip()

                if detected:
                    objects_identified += len(
                        [obj for obj in detected.split(",") if obj.strip()]
                    )

                if row.get("Source", "").strip().lower() == "image":
                    images_processed += 1

    stats = [
        (str(total_detections), "TOTAL DETECTIONS"),
        (str(objects_identified), "OBJECTS IDENTIFIED"),
        (str(images_processed), "IMAGES PROCESSED"),
        ("READY", "SYSTEM STATUS")
    ]

    for col, (value, label) in zip(
        [col1, col2, col3, col4], stats
    ):
        with col:
            st.markdown(f"""
            <div class="stat-column">
                <div class="stat-number">{value}</div>
                <div class="stat-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="horizontal-line"></div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="eyebrow">02 / DETECTION WORKSPACE</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">CHOOSE YOUR ANALYSIS MODE</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-caption">'
        'SELECT A WORKFLOW TO BEGIN OBJECT DETECTION'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("<div style='height:25px'></div>", unsafe_allow_html=True)

    feature1, feature2, feature3 = st.columns(3)

    features = [
        (
            feature1,
            "01",
            "IMAGE ANALYSIS",
            "Upload an image and identify multiple objects with detection confidence and annotated results."
        ),
        (
            feature2,
            "02",
            "VIDEO ANALYSIS",
            "Process video files frame by frame and examine detected objects throughout the footage."
        ),
        (
            feature3,
            "03",
            "LIVE MONITORING",
            "Use a camera feed for real-time object detection and visual monitoring."
        )
    ]

    for col, number, title, description in features:
        with col:
            st.markdown(f"""
            <div class="feature-number">{number} / WORKFLOW</div>
            <div class="feature-title">{title}</div>
            <div class="feature-description">{description}</div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="horizontal-line"></div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="eyebrow">03 / TECHNOLOGY STACK</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="section-heading">
        BUILT FOR INTELLIGENT VISUAL ANALYSIS
    </div>
    <div class="hero-description">
        YOLO for object recognition. OpenCV for image and video processing.
        Streamlit for an interactive analytical interface.
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# REMAINING PAGES
# --------------------------------------------------


elif page == "Image Detection":
    st.markdown('<div class="eyebrow">02 / COMPUTER VISION</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">IMAGE DETECTION</div>', unsafe_allow_html=True)

    st.write("Upload an image to detect objects using YOLO.")

    uploaded_file = st.file_uploader(
        "Choose an image",
        type=["jpg", "jpeg", "png"]
    )

    confidence = st.session_state.get("confidence_setting", 0.25)
    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")
        image_array = np.array(image)

        st.image(image, caption="Original Image", width="stretch")
        if st.button("RUN OBJECT DETECTION"):
            with st.spinner("Detecting objects..."):
                model = load_model()
                results = model.predict(
                    image_array,
                    conf=confidence
                )
                detected_objects = []

                for result in results:
                    for box in result.boxes:
                        class_id = int(box.cls[0])
                        object_name = model.names[class_id]
                        detected_objects.append(object_name)

                save_detection(
                    "Image",
                    detected_objects
                )

                detected_image = results[0].plot()
                detected_image = cv2.cvtColor(
                    detected_image,
                    cv2.COLOR_BGR2RGB
                )

                st.subheader("Detection Results")
                st.image(
                    detected_image,
                    caption="Detected Objects",
                    width="stretch"
                )

                boxes = results[0].boxes

                if boxes is not None and len(boxes) > 0:
                    st.success(f"Detected {len(boxes)} object(s)")

                    for box in boxes:
                        class_id = int(box.cls[0])
                        confidence_score = float(box.conf[0])
                        object_name = results[0].names[class_id]
                        if st.session_state.get("show_labels", True):
                            if st.session_state.get("show_confidence", True):
                                st.write(
                                    f"**{object_name}** — "
                                    f"Confidence: {confidence_score:.2%}"
                                )
                            else:
                                st.write(f"**{object_name}**")
                        elif st.session_state.get("show_confidence", True):
                            st.write(f"Confidence: {confidence_score:.2%}")
                else:
                    st.warning("No objects detected.")

                output_buffer = BytesIO()
                Image.fromarray(detected_image).save(
                    output_buffer,
                    format="PNG"
                )

                st.download_button(
                    label="DOWNLOAD DETECTED IMAGE",
                    data=output_buffer.getvalue(),
                    file_name="detected_image.png",
                    mime="image/png"
                )


elif page == "Video Detection":
    st.markdown(
        '<div class="eyebrow">03 / VIDEO ANALYTICS</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-heading">VIDEO DETECTION</div>',
        unsafe_allow_html=True
    )

    st.write("Upload a video to detect objects using YOLO.")

    uploaded_video = st.file_uploader(
        "Choose a video",
        type=["mp4", "avi", "mov"]
    )

    confidence = st.slider(
        "Confidence Threshold",
        min_value=0.1,
        max_value=1.0,
        value=0.25,
        step=0.05,
        key="video_confidence"
    )

    if uploaded_video is not None:
        st.video(uploaded_video)

        if st.button("RUN VIDEO DETECTION"):
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".mp4"
            ) as input_file:
                input_file.write(uploaded_video.getvalue())
                input_path = input_file.name

            output_path = input_path.replace(".mp4", "_detected.mp4")
            browser_output_path = input_path.replace(".mp4", "_browser.mp4")

            try:
                with st.spinner("Processing video..."):
                    model = load_model()

                    cap = cv2.VideoCapture(input_path)

                    fps = cap.get(cv2.CAP_PROP_FPS)
                    if fps <= 0:
                        fps = 25.0

                    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

                    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

                    writer = cv2.VideoWriter(
                        output_path,
                        fourcc,
                        fps,
                        (width, height)
                    )

                    frame_count = 0
                    detected_objects = []

                    while cap.isOpened():
                        success, frame = cap.read()

                        if not success:
                            break

                        results = model.predict(
                            frame,
                            conf=confidence,
                            verbose=False
                        )
                        for box in results[0].boxes:
                            class_id = int(box.cls[0])
                            object_name = model.names[class_id]
                            detected_objects.append(object_name)
                        detected_frame = results[0].plot()

                        writer.write(detected_frame)
                        frame_count += 1

                    cap.release()
                    writer.release()
                    if frame_count > 0:
                      save_detection(
        "Video",
        sorted(set(detected_objects))
    )
                    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()

                subprocess.run(
                    [
                        ffmpeg_exe,
                        "-y",
                        "-i", output_path,
                        "-c:v", "libx264",
                        "-pix_fmt", "yuv420p",
                        "-movflags", "+faststart",
                        "-an",
                        browser_output_path
                    ],
                    check=True,
                    capture_output=True,
                    text=True
                )

                if frame_count > 0:
                    st.success(
                        f"Video detection completed! "
                        f"Processed {frame_count} frames."
                    )

                    st.subheader("Detection Results")
                    st.video(browser_output_path)

                    with open(browser_output_path, "rb") as video_file:
                        st.download_button(
                            label="DOWNLOAD DETECTED VIDEO",
                            data=video_file.read(),
                            file_name="detected_video.mp4",
                            mime="video/mp4"
                        )
                else:
                    st.error("Could not process this video.")

            except Exception as e:
                st.error(f"Video processing failed: {e}")

            finally:
                for file_path in [
                    input_path,
                    output_path,
                    browser_output_path
                ]:
                    if os.path.exists(file_path):
                        os.remove(file_path)



elif page == "Live Detection":
    st.markdown(
        '<div class="eyebrow">04 / REAL-TIME ANALYTICS</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">LIVE MONITORING</div>',
        unsafe_allow_html=True
    )

    st.write("Detect objects using your webcam in real time.")

    from streamlit_webrtc import webrtc_streamer, VideoProcessorBase
    import av
    import threading

    model = load_model()

    class YOLOVideoProcessor(VideoProcessorBase):

        def __init__(self):
            self.detected_objects = set()
            self.lock = threading.Lock()

        def recv(self, frame):
            image = frame.to_ndarray(format="bgr24")

            results = model.predict(
                image,
                conf=0.25,
                verbose=False
            )

            for box in results[0].boxes:
                class_id = int(box.cls[0])
                object_name = model.names[class_id]

                with self.lock:
                    self.detected_objects.add(object_name)

            detected_image = results[0].plot(boxes=st.session_state.get("show_boxes", True),
    labels=st.session_state.get("show_labels", True),
    conf=st.session_state.get("show_confidence", True))

            return av.VideoFrame.from_ndarray(
                detected_image,
                format="bgr24"
            )

    ctx = webrtc_streamer(
        key="live-detection",
        video_processor_factory=YOLOVideoProcessor,
        media_stream_constraints={
            "video": True,
            "audio": False
        },
        async_processing=True
    )

    if ctx.video_processor is not None:

        if st.button("SAVE LIVE DETECTION HISTORY"):

            with ctx.video_processor.lock:
                detected_objects = sorted(
                    ctx.video_processor.detected_objects
                )

            if detected_objects:
                save_detection("Live", detected_objects)

                st.success(
                    "Live detection history saved successfully!"
                )
            else:
                st.warning("No objects detected yet.")

elif page == "Detection History":
    st.markdown(
        '<div class="eyebrow">05 / RECORDS</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-heading">DETECTION HISTORY</div>',
        unsafe_allow_html=True
    )

    if os.path.exists(HISTORY_FILE):
        history = pd.read_csv(HISTORY_FILE)

        if not history.empty:
            st.dataframe(
    history,
    width="stretch",
    hide_index=True
)

            csv_data = history.to_csv(index=False).encode("utf-8")

            st.download_button(
                "DOWNLOAD DETECTION HISTORY",
                data=csv_data,
                file_name="detection_history.csv",
                mime="text/csv"
            )
        else:
            st.info("No detection records available.")
    else:
        st.info("No detection history available yet.")

