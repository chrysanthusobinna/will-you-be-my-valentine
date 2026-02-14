from django.contrib import admin
from .models import Visitor, VisitLog


class VisitLogInline(admin.TabularInline):
    model = VisitLog
    readonly_fields = ('visited_at',)
    extra = 0


@admin.register(Visitor)
class VisitorAdmin(admin.ModelAdmin):
    list_display = ('name', 'link_open_count', 'first_visited_at')
    search_fields = ('name',)
    readonly_fields = ('first_visited_at',)
    inlines = [VisitLogInline]


@admin.register(VisitLog)
class VisitLogAdmin(admin.ModelAdmin):
    list_display = ('visitor', 'visited_at')
    list_filter = ('visited_at',)
    readonly_fields = ('visited_at',)
