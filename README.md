🏋️ GYM-BUDDY

📌 Overview

**GYM-BUDDY** is an intelligent fitness coaching application designed to make personalized workout guidance more accessible.

Traditional workouts often require a personal trainer to monitor exercise form, count repetitions, and provide corrective feedback. GYM-BUDDY aims to bring these capabilities into a computer-based fitness assistant.

By combining Computer Vision and Generative AI, the application analyzes a user's body movements through a live camera feed, tracks workout progress, and provides AI-generated coaching feedback through voice.

Instead of simply counting repetitions, GYM-BUDDY focuses on helping users understand their exercise technique and maintain better workout discipline.

🎯 The Goal

To build an AI-powered virtual gym trainer that can:

- Observe human body movements in real time.
- Analyze exercise posture and movement patterns.
- Automatically count repetitions.
- Track sets and workout progress.
- Identify common form-related issues.
- Deliver personalized voice-based coaching.
- Maintain workout history.

---

 ✨ Key Features

1. 🎥 Real-Time Human Pose Detection

- Uses MediaPipe for human pose estimation.
- Processes live webcam input.
- Extracts body landmarks for movement analysis.
- Uses body-joint positions and angles to evaluate exercise movements.

2. 💪 Intelligent Exercise Monitoring

GYM-BUDDY currently supports multiple exercises:

| Exercise       | Monitored Parameters                             |
| -------------- | ------------------------------------------------ |
| Squats         | Knee Angle, Back Angle, Squat Depth              |
| Push-ups       | Elbow Angle, Body Alignment, Hip Position        |
| Biceps Curls   | Elbow Angle, Shoulder Stability, Swing Detection |
| Shoulder Press | Elbow Angle, Arm Extension, Back Arch            |
| Lunges         | Front Knee Angle, Torso Angle, Balance Status    |

 3. 🔢 Automatic Rep & Set Tracking

- Automatically tracks exercise repetitions.
- Maintains current-set repetition counts.
- Tracks completed sets.
- Displays workout progress through an interactive dashboard.

4. 🤖 AI-Powered Voice Coaching

GYM-BUDDY integrates Generative AI to provide an interactive coaching experience.

- Uses Groq API for AI-powered coaching responses.
- Processes workout-related events.
- Generates contextual coaching feedback.
- Uses text-to-speech functionality for audio feedback.
- Provides voice interaction during workout sessions.

5. 📊 Workout Dashboard

The Streamlit dashboard provides:

- Exercise selection.
- Custom workout planning.
- Target sets and repetitions.
- Live workout metrics.
- Exercise-specific performance indicators.
- Workout completion status.

6. 📅 Workout History

- Stores workout information in an SQLite database.
- Maintains exercise, repetition, set, and duration records.
- Retrieves previous workout sessions.
- Displays aggregated workout history.

7. 🔐 User Authentication

- Includes a login interface.
- Maintains user-specific session information.
- Supports personalized workout tracking.

---

🛠️ Technology Stack

| Technology       | Purpose                      |
| ---------------- | ---------------------------- |
| Python           | Core programming language    |
| OpenCV           | Image and video processing   |
| MediaPipe        | Human pose estimation        |
| Streamlit        | Interactive web application  |
| Streamlit-WebRTC | Real-time webcam streaming   |
| Groq API         | Generative AI coaching       |
| gTTS             | Text-to-speech conversion    |
| Pandas           | Workout data processing      |
| SQLite           | Workout history storage      |
| HTML/CSS         | User interface customization |

---

## 🏗️ Project Architecture

The project follows a modular structure to separate application logic, computer vision, exercise detection, AI coaching, and data persistence.

```text
GYM-BUDDY/
│
├── core/
│   └── Core application components
│
├── detectors/
│   └── Exercise detection modules
│
├── ml_models/
│   └── Machine learning and pose-related models
│
├── pages/
│   └── Application pages
│
├── services/
│   ├── Authentication
│   ├── Configuration
│   ├── Computer vision
│   ├── AI coaching
│   ├── Voice pipeline
│   ├── Workout tracking
│   ├── Database persistence
│   └── Session management
│
├── static/
│   └── CSS, fonts, and UI assets
│
├── main.py
│   └── Main application entry point
│
├── data.db
│   └── SQLite database
│
├── requirements.txt
│   └── Project dependencies
│
└── README.md
```

---

## ⚙️ How It Works

GYM-BUDDY combines computer vision, exercise-specific movement analysis, and AI-based coaching into a single workout pipeline.

### Step 1: User Authentication

The user logs into the application and accesses their personalized workout dashboard.

### Step 2: Workout Configuration

The user selects:

- Exercise type.
- Number of sets.
- Target repetitions per set.

### Step 3: Real-Time Video Processing

The webcam captures live video using Streamlit-WebRTC.

The video frames are passed to the exercise video processor for analysis.

### Step 4: Pose Estimation

MediaPipe identifies human body landmarks.

These landmarks provide the coordinates required to analyze body posture and joint movements.

### Step 5: Exercise Analysis

Exercise-specific logic evaluates movement parameters such as:

- Joint angles.
- Body alignment.
- Movement depth.
- Arm extension.
- Shoulder stability.

These measurements help determine exercise progression and identify potential form-related issues.

### Step 6: Rep and Set Tracking

The application updates repetition counts, current-set progress, and completed sets.

### Step 7: AI Voice Coaching

Workout events are processed through the AI coaching pipeline.

The Groq API generates contextual feedback, while the text-to-speech component converts coaching responses into audio.

### Step 8: Workout History

Workout information is stored in SQLite and displayed through the workout history dashboard.

---

## 🚀 Getting Started

Follow these instructions to run GYM-BUDDY locally.

### 1. Clone the Repository

```bash
git clone https://github.com/AbhinavPatel03/GYM-BUDDY.git
```

Navigate to the project directory:

```bash
cd GYM-BUDDY
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Groq API Key

GYM-BUDDY uses the Groq API for AI-powered coaching.

Get your API key from:

[https://console.groq.com/](https://console.groq.com/)

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Alternatively, configure the key using Streamlit secrets:

Create `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "your_groq_api_key_here"
```

**Important:** Never upload your API key or `.env` file to GitHub.

### 5. Run the Application

Execute:

```bash
streamlit run main.py
```

The application will start locally.

Open the URL displayed in your terminal, typically:

```text
http://localhost:8501
```

Allow camera access when prompted.

---

## 📦 Dependencies

The primary dependencies include:

- `streamlit`
- `streamlit-webrtc`
- `mediapipe`
- `opencv-python-headless`
- `pandas`
- `groq`
- `gtts`
- `python-dotenv`

All dependencies are listed in `requirements.txt`.

---

## 🔮 Future Improvements

GYM-BUDDY is an evolving project, and several improvements can make it even more intelligent and useful.

Potential future developments include:

- **Advanced Exercise Recognition:** Support for a wider variety of gym exercises.
- **Improved Form Analysis:** More robust posture evaluation and movement quality assessment.
- **Workout Recommendations:** AI-generated personalized workout plans.
- **Performance Analytics:** Visualize workout progress and performance trends.
- **Fatigue Detection:** Explore movement-based indicators of workout fatigue.
- **Calorie Estimation:** Estimate energy expenditure using workout information.
- **Mobile Compatibility:** Extend the experience to mobile devices.
- **Cloud Integration:** Enable secure synchronization of workout history.

---

## ⚠️ Important Notes

- A working webcam is required for real-time exercise monitoring.
- Camera permissions must be enabled.
- An active internet connection is required for Groq API-based coaching and online text-to-speech functionality.
- AI-generated coaching feedback should be treated as general fitness guidance, not professional medical advice.
- Exercise analysis is an assistive feature and should not replace supervision from a qualified fitness professional.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome!

If you would like to contribute:

1. Fork this repository.
2. Create a new feature branch.
3. Make your changes.
4. Commit your changes.
5. Submit a Pull Request.

```bash
git checkout -b feature/your-feature-name
git add .
git commit -m "Add: your feature description"
git push origin feature/your-feature-name
```

---

## 👨‍💻 Developer

**Abhinav Patel**

B.Tech Student | AI/ML & Computer Vision Enthusiast

GitHub: [@AbhinavPatel03](https://github.com/AbhinavPatel03)

Project Repository: [GYM-BUDDY](https://github.com/AbhinavPatel03/GYM-BUDDY)

---

## ⭐ Support

If you find GYM-BUDDY interesting or useful, consider giving this repository a ⭐ on GitHub.

Your support and feedback are always appreciated!

---


