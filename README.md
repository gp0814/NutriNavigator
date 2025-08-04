# 🧭 NeutriNavigator

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)
![LangChain](https://img.shields.io/badge/LangChain-Latest-orange.svg)
![Groq](https://img.shields.io/badge/Groq-API-purple.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

*Navigate your nutritional journey with AI-powered personalized meal and workout recommendations tailored to your unique health profile.*

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [API](#-api-reference) • [Contributing](#-contributing)

</div>

---

## 🌟 Features

### 🍽️ **Personalized Meal Planning**
- **Breakfast Recommendations**: 6 healthy breakfast options tailored to your profile
- **Dinner Suggestions**: 5 nutritious dinner ideas with calorie counts
- **Dietary Preferences**: Support for vegetarian and non-vegetarian diets
- **Health-Conscious**: Considers medical conditions and allergies

### 💪 **Custom Workout Plans**
- **Age-Appropriate Exercises**: Workouts suitable for your age group
- **Goal-Oriented**: Strength and cardio mix based on your fitness goals
- **Health-Safe**: Considers existing health conditions
- **Gender-Specific**: Tailored recommendations for men and women

### 🏪 **Restaurant Discovery**
- **Local Recommendations**: Top-rated restaurants in your region
- **Cuisine-Specific**: Find restaurants serving your preferred food type
- **Rating System**: Quality ratings for informed dining choices

### 📊 **Health Metrics**
- **BMI Calculator**: Automatic Body Mass Index calculation
- **BMR Calculator**: Basal Metabolic Rate computation
- **Health Analysis**: Comprehensive explanation of recommendations

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Groq API key

### Step 1: Clone the Repository
```bash
git clone https://github.com/gp0814/NeutriNavigator.git
cd NeutriNavigator
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install flask langchain langchain-groq python-dotenv
```

### Step 4: Environment Setup
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
```

### Step 5: Run the Application
```bash
python app.py
```

Visit `http://localhost:5000` in your browser! 🎉

---

## 🎯 Usage

### Input Your Profile
Fill out the comprehensive health form with:

| Field | Description | Example |
|-------|-------------|---------|
| **Age** | Your current age | 25 |
| **Gender** | Male/Female | Male |
| **Weight** | Weight in kilograms | 70 |
| **Height** | Height in feet | 5.8 |
| **Diet Type** | Vegetarian/Non-vegetarian | Vegetarian |
| **Health Condition** | Any medical conditions | Diabetes |
| **Region** | Your location | New York |
| **Allergies** | Food allergies | Nuts |
| **Food Type** | Preferred cuisine | Italian |
| **Fitness Goal** | Weight loss/gain/maintenance | Weight Loss |

### Get AI-Powered Recommendations
The system will generate:
- ✅ Personalized breakfast and dinner suggestions
- ✅ Custom workout routines
- ✅ Local restaurant recommendations
- ✅ Detailed health analysis and explanations

---

## 🏗️ Architecture

```mermaid
graph TD
    A[User Input] --> B[Flask Web App]
    B --> C[Health Calculations]
    C --> D[BMI & BMR Calculator]
    D --> E[LangChain Prompts]
    E --> F[Groq AI Model]
    F --> G[Personalized Recommendations]
    G --> H[Web Interface]
```

### Core Components

#### 🧠 **AI Engine**
- **Model**: Llama-3.3-70b-versatile via Groq
- **Framework**: LangChain for prompt management
- **Temperature**: 0.3 for consistent, reliable outputs

#### 🎨 **Prompt Templates**
- **Breakfast Prompt**: Generates 6 breakfast recommendations with calories and ratings
- **Dinner Prompt**: Creates 5 dinner suggestions with nutritional info
- **Workout Prompt**: Designs 6 exercise routines mixing strength and cardio
- **Restaurant Prompt**: Finds top-rated local dining options
- **Explanation Prompt**: Provides detailed reasoning for all recommendations

#### 📐 **Health Calculations**
```python
# BMI Calculation
BMI = weight(kg) / height(m)²

# BMR Calculation (Mifflin-St Jeor Equation)
Male: BMR = 10 × weight + 6.25 × height(cm) - 5 × age + 5
Female: BMR = 10 × weight + 6.25 × height(cm) - 5 × age - 161
```

---

## 🔧 API Reference

### Main Endpoints

#### `GET /`
Returns the main input form interface.

#### `POST /recommend`
Processes user data and returns personalized recommendations.




---

## 📁 Project Structure

```
NeutriNavigator/
│
├── app.py                 # Main Flask application
├── .env                   # Environment variables (create this)
├── requirements.txt       # Python dependencies
├── README.md             # This file
│
├── templates/
    ├── index.html        # Input form template
    └── result.html       # Results display template

```

---

## 🛠️ Customization

### Adding New Meal Types
```python
lunch_prompt = PromptTemplate(
    input_variables=['age', 'weight', 'bmi', 'disease', 'veg_or_nonveg', 'goal'],
    template="Your custom lunch prompt template here..."
)
```

### Modifying AI Parameters
```python
llm_resto = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile",
    temperature=0.5,  # Adjust for creativity vs consistency
    max_tokens=1000   # Control response length
)
```

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Fork** the repository
2. Create a **feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add some AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. Open a **Pull Request**

### Development Setup
```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
python -m pytest

# Format code
black app.py

# Lint code
flake8 app.py
```

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙋‍♀️ Support

Having issues? We're here to help!

- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/gp0814/NeutriNavigator/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/gp0814/NeutriNavigator/discussions)

---

## 🎖️ Acknowledgments

- **Groq** for providing powerful AI inference
- **LangChain** for excellent prompt management
- **Flask** community for the robust web framework
- **Contributors** who make this project better every day

---

<div align="center">

**Made with ❤️ for healthier nutritional choices**

[⭐ Star this repo](https://github.com/yourusername/NeutriNavigator) if you found it helpful!

</div>
