import os
import joblib
import numpy as np
from django.shortcuts import render
from .models import Student


# Base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Model path
model_path = os.path.join(BASE_DIR, "student_model.pkl")

# Load ML model safely
model = None
if os.path.exists(model_path):
    model = joblib.load(model_path)


# Home page
def home(request):
    return render(request, "upload.html")


# Prediction function
def predict(request):

    if request.method == "POST":

        # Check if model exists
        if model is None:
            return render(request, "result.html", {
                "result": "Model file not found. Please train the model."
            })

        try:
            # Get form values
            attendance = float(request.POST.get("attendance"))
            marks = float(request.POST.get("marks"))
            assignments = int(request.POST.get("assignments"))
            study_hours = float(request.POST.get("study_hours"))

            fees = request.POST.get("fees")

            # Convert yes/no to numeric
            fees_paid = 1 if fees == "yes" else 0

            # ML input
            data = np.array([[attendance, marks, assignments, fees_paid, study_hours]])

            # Prediction
            prediction = model.predict(data)
            result = prediction[0]

            # Convert prediction to readable text
            if result == 0:
                result_text = "No Dropout Risk"
            else:
                result_text = "High Dropout Risk"

            # Save record in database
            Student.objects.create(
                attendance=attendance,
                marks=marks,
                assignments=assignments,
                fees_paid=fees_paid,
                study_hours=study_hours,
                prediction=result_text
            )

            return render(request, "result.html", {"result": result_text})

        except Exception as e:
            return render(request, "result.html", {
                "result": f"Error occurred: {str(e)}"
            })

    return render(request, "upload.html")