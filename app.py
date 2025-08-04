from flask import Flask, render_template, request
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Initialize LLM
llm_resto = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile",
    temperature=0.3
)

# Prompt templates
# --- Breakfast ---
breakfast_prompt = PromptTemplate(
    input_variables=['age', 'weight', 'bmi', 'disease', 'veg_or_nonveg', 'goal'],
    template=(
        "Suggest 6 healthy breakfast items for a person with the following details:\n"
        "Age: {age}, Weight: {weight}kg, BMI: {bmi}, Diet: {veg_or_nonveg}, Goal: {goal}, Health Condition: {disease}.\n"
        "For each item, provide: Name | Approx Calories | Healthiness Rating (1-5).\n"
        "Output format: 'Food Name - Calories kcal - Rating/5'.\n"
        "Do NOT add explanations or extra text."
    )
)

# --- Dinner ---
dinner_prompt = PromptTemplate(
    input_variables=['age', 'weight', 'bmi', 'disease', 'veg_or_nonveg', 'goal'],
    template=(
        "Suggest 5 healthy dinner items for a person with the following details:\n"
        "Age: {age}, Weight: {weight}kg, BMI: {bmi}, Diet: {veg_or_nonveg}, Goal: {goal}, Health Condition: {disease}.\n"
        "For each item, provide: Name | Approx Calories | Healthiness Rating (1-5).\n"
        "Output format: 'Food Name - Calories kcal - Rating/5'.\n"
        "Do NOT add explanations or extra text."
    )
)

# --- Workouts ---
workout_prompt = PromptTemplate(
    input_variables=['age', 'gender', 'disease', 'goal'],
    template=(
        "Suggest 6 workouts suitable for a {gender} aged {age} with condition: {disease} and goal: {goal}.\n"
        "Include a mix of strength and cardio. List only names, one per line."
    )
)

# --- Restaurants ---
restaurant_prompt = PromptTemplate(
    input_variables=['region', 'foodtype'],
    template=(
        "List 6 top-rated restaurants in {region} that serve {foodtype} food.\n"
        "Include Name and Rating in the format: 'Restaurant Name - Rating/5'.\n"
        "Only names and ratings. Do NOT explain."
    )
)

# --- Explanation ---
explanation_prompt = PromptTemplate(
    input_variables=['bmi', 'bmr', 'disease', 'veg_or_nonveg', 'goal'],
    template=(
        "Provide a clear, friendly explanation of why the recommended meals and workouts are ideal for someone with:\n"
        "BMI: {bmi}, BMR: {bmr}, Diet: {veg_or_nonveg}, Goal: {goal}, Health condition: {disease}.\n"
        "Keep it conversational, motivational, and beginner-friendly. Use bullet points for clarity."
    )
)

# Helper to clean LLM outputs
def clean_list(text):
    return [line.strip("- ").strip() for line in text.strip().split("\n") if line.strip()]

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/recommend', methods=['POST'])
def recommend():
    if request.method == "POST":
        # Get form data
        age = request.form['age']
        gender = request.form['gender']
        weight = request.form['weight']
        height = request.form['height']  # in feet
        veg_or_nonveg = request.form['veg_or_nonveg']
        disease = request.form['disease']
        region = request.form['region']
        allergics = request.form['allergics']
        foodtype = request.form['foodtype']
        goal = request.form['goal']

        # Calculate BMI and BMR
        height_ft = float(height)
        height_m = height_ft * 0.3048
        bmi = round(float(weight) / (height_m ** 2), 2)

        if gender.lower() == 'male':
            bmr = 10 * float(weight) + 6.25 * (height_m * 100) - 5 * int(age) + 5
        else:
            bmr = 10 * float(weight) + 6.25 * (height_m * 100) - 5 * int(age) - 161
        bmr = round(bmr, 2)

        # Common input data
        input_data = {
            'age': age,
            'gender': gender,
            'weight': weight,
            'height': height,
            'veg_or_nonveg': veg_or_nonveg,
            'disease': disease,
            'region': region,
            'allergics': allergics,
            'foodtype': foodtype,
            'goal': goal,
            'bmi': bmi,
            'bmr': bmr
        }

        # Create Chains
        breakfast_chain = LLMChain(llm=llm_resto, prompt=breakfast_prompt)
        dinner_chain = LLMChain(llm=llm_resto, prompt=dinner_prompt)
        workout_chain = LLMChain(llm=llm_resto, prompt=workout_prompt)
        restaurant_chain = LLMChain(llm=llm_resto, prompt=restaurant_prompt)
        explanation_chain = LLMChain(llm=llm_resto, prompt=explanation_prompt)

        # Run LLM chains
        breakfast_output = breakfast_chain.run(input_data)
        dinner_output = dinner_chain.run(input_data)
        workout_output = workout_chain.run(input_data)
        restaurant_output = restaurant_chain.run(input_data)
        explanation = explanation_chain.run(input_data)

        # Clean outputs
        breakfast_names = clean_list(breakfast_output)
        dinner_names = clean_list(dinner_output)
        workout_names = clean_list(workout_output)
        restaurant_names = clean_list(restaurant_output)

        return render_template(
            'result.html',
            restaurant_names=restaurant_names,
            breakfast_names=breakfast_names,
            dinner_names=dinner_names,
            workout_names=workout_names,
            explanation=explanation,
            goal=goal
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
