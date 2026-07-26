"""
models.py — Database models for Sentiment Analysis App

This model stores the history of all sentiment analyses performed.
Each entry records the input text, the result, and when it was analyzed.
"""

from django.db import models


class SentimentHistory(models.Model):
    """
    Stores one record per sentiment analysis performed.
    
    Fields:
        input_text  — The text the user submitted
        sentiment   — 'Positive', 'Neutral', or 'Negative'
        polarity    — Float score from -1.0 (most negative) to +1.0 (most positive)
        subjectivity— Float score from 0.0 (objective) to 1.0 (very subjective)
        created_at  — Timestamp of when analysis was done
    """

    SENTIMENT_CHOICES = [
        ('Positive', 'Positive'),
        ('Neutral',  'Neutral'),
        ('Negative', 'Negative'),
    ]

    input_text   = models.TextField()                            # The raw user input
    sentiment    = models.CharField(max_length=10, choices=SENTIMENT_CHOICES)
    polarity     = models.FloatField()                           # -1.0 to +1.0
    subjectivity = models.FloatField()                           # 0.0 to 1.0
    created_at   = models.DateTimeField(auto_now_add=True)       # Auto-set on creation

    class Meta:
        ordering = ['-created_at']  # Newest first
        verbose_name_plural = 'Sentiment Histories'

    def __str__(self):
        # Truncate long texts for admin display
        preview = self.input_text[:50] + ('...' if len(self.input_text) > 50 else '')
        return f"[{self.sentiment}] {preview}"

    def polarity_percent(self):
        """Returns polarity as a percentage string, e.g. '+75%'"""
        pct = round(self.polarity * 100)
        return f"+{pct}%" if pct >= 0 else f"{pct}%"
