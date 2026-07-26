from django.contrib import admin
from .models import SentimentHistory


@admin.register(SentimentHistory)
class SentimentHistoryAdmin(admin.ModelAdmin):
    list_display  = ('sentiment', 'polarity', 'subjectivity', 'created_at', 'short_text')
    list_filter   = ('sentiment',)
    search_fields = ('input_text',)
    readonly_fields = ('created_at',)

    def short_text(self, obj):
        return obj.input_text[:60] + ('...' if len(obj.input_text) > 60 else '')
    short_text.short_description = 'Input Text'
