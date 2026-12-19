
# 🎓 AI Student Performance Predictor

An intelligent student learning and academic performance platform built using Python, Streamlit, and Machine Learning.

## 📌 About the Project

The AI Student Performance Predictor is designed to help students understand and monitor their academic performance.

The system uses Machine Learning to predict a student's likely performance based on academic factors such as:

- Daily study hours
- Attendance percentage
- Previous examination scores
- Assignment completion percentage

Along with performance prediction, the platform provides learning management and progress tracking features to support students in improving their academic journey.

## ✨ Features

### 1. Dashboard
- Student activity overview
- Performance overview
- Daily study progress
- Upcoming assignments
- Subject-wise progress
- Learning insights

### 2. Learning Path
- Create subject-wise learning paths
- Add learning topics
- Track completed topics
- Monitor learning progress

### 3. Resources
- Save learning resources
- Organize materials by subject
- Store tutorials, websites, PDFs, and documentation
- Search and filter saved resources

### 4. Progress Tracking
- Set daily study goals
- Record study sessions
- Track total study hours
- View subject-wise study time
- Analyze study history

### 5. Assignments
- Add academic assignments
- Set assignment deadlines
- Track pending and completed tasks
- Identify overdue assignments

### 6. Performance Analytics
- Predict student performance using Machine Learning
- Display predicted performance categories
- Show model-estimated probabilities
- Provide improvement suggestions

### 7. Practice Zone
- Attempt practice questions
- Receive instant answer feedback
- Calculate practice scores
- Review previous attempts

## 🛠️ Technologies Used

**Frontend and Application**
- Streamlit
- HTML
- CSS

**Backend and Programming**
- Python

**Machine Learning and Data Analysis**
- Scikit-learn
- Pandas
- NumPy
- XGBoost

**Visualization**
- Matplotlib
- Seaborn

## 📂 Project Structure

```text
AI-Student-Performance-Predictor/
│
├── app.py
├── config.py
├── utils.py
├── train_model.py
├── prediction.py
│
├── dashboard.py
├── learning_path.py
├── resources.py
├── progress.py
├── assignments.py
├── analytics.py
├── practices.py
│
├── student_data.csv
├── trained_model.pkl
│
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd AI-Student-Performance-Predictor
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Train the Machine Learning Model

Make sure your student dataset is available as `student_data.csv`.

```bash
python train_model.py
```

This generates the trained model file:

```text
trained_model.pkl
```

### Step 7: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🤖 Machine Learning

The prediction module uses academic information to estimate a student's performance category.

**Input Features:**
- Study hours
- Attendance
- Previous score
- Assignment completion

**Prediction Output:**
- Predicted performance category
- Estimated class probabilities

The model's output is an estimate based on patterns in the training dataset. It should not be treated as a guaranteed academic result.

## 🎯 Project Objectives

- Support students in monitoring academic activities.
- Identify areas that may need improvement.
- Encourage consistent study habits.
- Provide data-driven performance estimates.
- Organize learning resources and assignments.
- Promote independent learning and self-assessment.

## 🔮 Future Enhancements

- Student registration and login.
- Database integration for permanent storage.
- Teacher and student dashboards.
- More advanced Machine Learning models.
- Personalized learning recommendations.
- Automatic performance reports.
- Subject-wise prediction and analysis.

## 👩‍💻 Project Status

Academic project – Under Development.

## 📄 License

This project is developed for educational and academic purposes.
