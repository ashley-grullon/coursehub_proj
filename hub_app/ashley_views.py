from django.shortcuts import render, redirect, get_object_or_404
from django.http import FileResponse
from django.contrib.auth.decorators import login_required
from .ashley_forms import WeeklyTopicForm
from .models import WeeklyTopic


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
                    "You Already uploaded slides for this week."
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

    return render(request, "hub_app/index.html", {
        "uploaded_weeks": uploaded_weeks
    })