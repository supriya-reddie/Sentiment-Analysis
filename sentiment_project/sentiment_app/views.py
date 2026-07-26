"""
views.py — Core Logic for Sentiment Analysis App

This file contains:
  1. analyze_sentiment() — NLP helper function using TextBlob
  2. index()             — Main view: handles form submission & displays results
  3. clear_history()     — Clears the analysis history
  4. api_analyze()       — JSON API endpoint for AJAX chart updates
"""

import json
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt

# TextBlob is our NLP library — it scores text polarity & subjectivity
from textblob import TextBlob

from .models import SentimentHistory


# ─── NLP Helper ──────────────────────────────────────────────────────────────

def analyze_sentiment(text):
    """
    Uses TextBlob to analyze sentiment of a given text string.

    TextBlob returns two scores:
      • polarity    : float in [-1.0, +1.0]
                      -1 = very negative, 0 = neutral, +1 = very positive
      • subjectivity: float in [0.0, 1.0]
                      0 = very objective (factual), 1 = very subjective (opinionated)

    We convert polarity into a human-readable label + emoji.
    """
    blob = TextBlob(text)
    polarity     = round(blob.sentiment.polarity, 4)      # e.g. 0.35
    subjectivity = round(blob.sentiment.subjectivity, 4)  # e.g. 0.60

    # Classify based on polarity thresholds
    if polarity > 0.05:
        sentiment = 'Positive'
        emoji     = '😊'
        css_class = 'positive'
    elif polarity < -0.05:
        sentiment = 'Negative'
        emoji     = '😡'
        css_class = 'negative'
    else:
        sentiment = 'Neutral'
        emoji     = '😐'
        css_class = 'neutral'

    return {
        'sentiment'    : sentiment,
        'emoji'        : emoji,
        'css_class'    : css_class,
        'polarity'     : polarity,
        'subjectivity' : subjectivity,
        'polarity_pct' : round(abs(polarity) * 100, 1),  # Used in progress bar
    }


# ─── Main View ───────────────────────────────────────────────────────────────

def index(request):
    """
    Main page view.

    GET  → Render empty form + last 5 history entries
    POST → Analyze submitted text, save to DB, re-render with result
    """
    result  = None
    error   = None
    history = SentimentHistory.objects.all()[:5]  # Last 5 analyses

    if request.method == 'POST':
        text = request.POST.get('input_text', '').strip()

        # ── Validation ──
        if not text:
            error = 'Please enter some text before clicking Analyze.'
        elif len(text) < 3:
            error = 'Text is too short. Please enter at least 3 characters.'
        elif len(text) > 2000:
            error = 'Text is too long. Please keep it under 2000 characters.'
        else:
            # ── Run NLP Analysis ──
            result = analyze_sentiment(text)
            result['input_text'] = text

            # ── Save to Database ──
            SentimentHistory.objects.create(
                input_text   = text,
                sentiment    = result['sentiment'],
                polarity     = result['polarity'],
                subjectivity = result['subjectivity'],
            )

            # Refresh history after saving
            history = SentimentHistory.objects.all()[:5]

    # Build chart data from history (for Chart.js)
    history_list = list(history)
    chart_labels = [f"#{i+1}" for i in range(len(history_list))]
    chart_data   = [h.polarity for h in reversed(history_list)]  # oldest→newest

    context = {
        'result'       : result,
        'error'        : error,
        'history'      : history_list,
        'chart_labels' : json.dumps(chart_labels[::-1]),  # oldest first for chart
        'chart_data'   : json.dumps(chart_data),
    }
    return render(request, 'sentiment_app/index.html', context)


# ─── Clear History ───────────────────────────────────────────────────────────

def clear_history(request):
    """Deletes all history records and redirects back to homepage."""
    if request.method == 'POST':
        SentimentHistory.objects.all().delete()
    return redirect('index')


# ─── AJAX API Endpoint ───────────────────────────────────────────────────────

@csrf_exempt
def api_analyze(request):
    """
    JSON API endpoint for real-time analysis (used by the live preview).
    Accepts POST with {'text': '...'} and returns sentiment JSON.
    Does NOT save to the database — used for live typing previews.
    """
    if request.method == 'POST':
        try:
            body = json.loads(request.body)
            text = body.get('text', '').strip()
            if not text or len(text) < 3:
                return JsonResponse({'error': 'Too short'}, status=400)
            result = analyze_sentiment(text)
            return JsonResponse(result)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'POST only'}, status=405)
