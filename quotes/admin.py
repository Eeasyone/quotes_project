from django.contrib import admin
from .models import Quote, Source

@admin.register(Source)
class SourceAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ('text', 'source', 'weight', 'views', 'likes', 'dislikes')
    list_filter = ('source',)
    search_fields = ('text',)
