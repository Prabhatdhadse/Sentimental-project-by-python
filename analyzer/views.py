from django.shortcuts import render
from textblob import TextBlob

# Create your views here.


def home(request):

    sentiment = ""
    polarity = ""
    subjectivity = ""
    text = ""

    if request.method == "POST":
        text = request.POST.get("text")
        blob = TextBlob(text)

        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity

        if polarity > 0:
            sentiment = "Positive 😊"
        elif polarity < 0:
            sentiment = "Negative 😠"
        else:
            sentiment = "Neutral 😐"

    context = {
        'sentiment': sentiment,
        'polarity': polarity,
        'subjectivity': subjectivity,
        'text': text
    }

    return render(request, 'index.html', context)
