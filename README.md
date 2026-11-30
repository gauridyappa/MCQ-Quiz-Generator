# 📝 MCQ Quiz Generator

An AI-powered Multiple Choice Question (MCQ) Quiz Generator built using Python, Streamlit and Google Gemini AI. The application automatically generates quizzes from user-provided study material, allowing students to practise and evaluate their understanding.

## 📌 Project Overview

Creating quizzes manually can be time-consuming for teachers and educators. This project simplifies the process by using Generative AI to create multiple-choice questions from a chapter, topic or study notes.

Users can paste their study material, select the number of questions and choose a difficulty level. The application generates questions with four options, identifies the correct answers and provides explanations.

## ✨ Features

- **AI-Powered Question Generation:** Generates MCQs using Google Gemini AI.
- **Custom Study Material:** Accepts pasted chapters, notes and educational content.
- **Flexible Question Count:** Generate 5, 10, 15 or 20 questions.
- **Difficulty Selection:** Easy, Medium and Hard.
- **Four Answer Options:** Each question contains options A, B, C and D.
- **Interactive Quiz:** Select answers using radio buttons.
- **Automatic Evaluation:** Calculates scores and percentages.
- **Answer Review:** Displays selected answers, correct answers and explanations.
- **Input Validation:** Checks that all questions are answered before submission.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web application interface |
| Google Gemini AI | MCQ generation |
| Google GenAI SDK | Gemini API integration |
| Pydantic | Data validation |
| Python-dotenv | Environment variable management |

## 📂 Project Structure

```text
MCQ-Quiz-Generator/
│
├── Screenshots/
│   ├── Screenshot1.png
│   ├── Screenshot2.png
│   └── Screenshot3.png
│
├── app.py
├── quiz_generator.py
├── quiz_schema.py
├── test_backend.py
├── test_gemini.py
├── list_models.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

**Note:** The `.env` file and `venv/` directory are excluded from GitHub.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/gauridyappa
cd MCQ-Quiz-Generator
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

For macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root directory.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Replace the placeholder with your own Google Gemini API key.

**Important:** Never share or upload your actual API key.

### 6. Run the application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 🚀 How to Use

1. Open the MCQ Quiz Generator application.
2. Paste your study material into the text area.
3. Select the number of questions.
4. Choose the difficulty level.
5. Click **Generate Quiz**.
6. Attempt the generated questions by selecting the options.
7. Click **Submit Quiz**.
8. View your score, percentage and answer explanations.
9. Click **Generate Another Quiz** to start a new quiz.

## 📸 Screenshots

### Application Interface

![Application Interface](Screenshots/Screenshot1.png)

### Generated Quiz

![Generated Quiz](Screenshots/Screenshot2.png)

### Quiz Results

![Quiz Results](Screenshots/Screenshot3.png)

## 🧪 Testing

The backend was tested using sample Machine Learning study material.

The application was also tested for:

- MCQ generation with different question counts.
- Different difficulty levels.
- Four-option question generation.
- Answer selection and score calculation.
- Correct answer identification.
- Explanation generation.
- Quiz reset functionality.
- Prevention of submission with unanswered questions.

## 🔮 Future Enhancements

- Upload PDF and DOCX study materials.
- Export generated quizzes to PDF.
- Save quiz history and student performance.
- Add user authentication.
- Support additional AI models.
- Provide topic-wise performance analytics.

## 👩‍💻 Author

**Gauri Dyappa**

M.Sc. Artificial Intelligence and Machine Learning

## 📄 License

This project is developed for academic and educational purposes.
