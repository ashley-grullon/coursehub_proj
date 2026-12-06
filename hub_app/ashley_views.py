import requests
import json
from django.shortcuts import render, redirect, get_object_or_404
from django.http import FileResponse
from django.contrib.auth.decorators import login_required
from .ashley_forms import WeeklyTopicForm
from .models import WeeklyTopic, GradeEntry


@login_required(login_url="my-login")
def topics_page(request):
    form = WeeklyTopicForm()

    if request.method == "POST":
        form = WeeklyTopicForm(request.POST, request.FILES)

        if form.is_valid():
            topic = form.save(commit=False)
            topic.user = request.user

            already_uploaded = WeeklyTopic.objects.filter(
                user=request.user,
                week_number=topic.week_number
            ).exists()

            if already_uploaded:
                form.add_error(
                    "week_number",
                    "You already uploaded slides for this week."
                )
            else:
                topic.save()
                return redirect("topics")

    topics = WeeklyTopic.objects.filter(
        user=request.user
    ).order_by("week_number")

    return render(request, "hub_app/topics.html", {
        "form": form,
        "topics": topics
    })


@login_required(login_url="my-login")
def topic_detail(request, week_num):
    topic = get_object_or_404(
        WeeklyTopic,
        user=request.user,
        week_number=week_num
    )

    return FileResponse(
        topic.pdf_file.open("rb"),
        content_type="application/pdf"
    )


@login_required(login_url="my-login")
def home_page(request):
    uploaded_weeks = WeeklyTopic.objects.filter(
        user=request.user
    ).values("week_number").distinct().count()

    overall_grade = calculate_grade(request.user)

    weather = "Weather is unavailable right now."

    url = "https://api.open-meteo.com/v1/forecast?latitude=40.58&longitude=-74.15&current=temperature_2m&temperature_unit=fahrenheit"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            data = json.loads(response.text)
            temperature = data["current"]["temperature_2m"]
            weather = str(temperature) + " °F"

    except (requests.RequestException, ValueError, KeyError):
        weather = "Weather is unavailable right now."

    return render(request, "hub_app/index.html", {
        "uploaded_weeks": uploaded_weeks,
        "overall_grade": overall_grade,
        "weather": weather
    })


@login_required(login_url="my-login")
def assignments_page(request):
    error = ""

    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        category = request.POST.get("category", "")

        categories = [
            "Attendance",
            "Homework",
            "Midterm Exam",
            "Final Project"
        ]

        try:
            score = float(request.POST.get("score", ""))
            maximum = float(request.POST.get("maximum", ""))
        except (ValueError, TypeError):
            error = "Please enter valid numbers."
        else:
            if title == "" or len(title) > 200:
                error = "Enter a title with 1 to 200 characters."
            elif category not in categories:
                error = "Choose a valid category."
            elif not (0 < maximum < float("inf")):
                error = "Maximum points must be a positive, finite number."
            elif not (0 <= score <= maximum):
                error = "The score must be between zero and maximum points."
            else:
                GradeEntry.objects.create(
                    user=request.user,
                    title=title,
                    category=category,
                    score_earned=score,
                    max_points=maximum
                )
                return redirect("assignments")

    grades = GradeEntry.objects.filter(user=request.user)
    overall_grade = calculate_grade(request.user)

    return render(request, "hub_app/assignments.html", {
        "error": error,
        "grades": grades,
        "overall_grade": overall_grade
    })



def calculate_grade(user):
    weights = {
        "Attendance": 10,
        "Homework": 20,
        "Midterm Exam": 20,
        "Final Project": 50
    }

    weighted_total = 0
    included_weight = 0

    for category in weights:
        grades = GradeEntry.objects.filter(
            user=user,
            category=category
        )

        earned = 0
        possible = 0

        for grade in grades:
            earned = earned + grade.score_earned
            possible = possible + grade.max_points

        if possible > 0:
            percentage = earned / possible * 100
            weighted_total = weighted_total + percentage * weights[category]
            included_weight = included_weight + weights[category]

    if included_weight == 0:
        return None

    return round(weighted_total / included_weight, 2)