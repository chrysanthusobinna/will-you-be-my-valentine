from django.db import models


class Visitor(models.Model):
    """Records each person (by name) who receives / opens a valentine link."""
    name = models.CharField(max_length=255)
    first_visited_at = models.DateTimeField(auto_now_add=True)
    link_open_count = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['-first_visited_at']

    def __str__(self):
        return f"{self.name} — opened {self.link_open_count} time(s)"


class VisitLog(models.Model):
    """Individual log entry every time the link is opened."""
    visitor = models.ForeignKey(Visitor, on_delete=models.CASCADE, related_name='visits')
    visited_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-visited_at']

    def __str__(self):
        return f"{self.visitor.name} @ {self.visited_at:%Y-%m-%d %H:%M}"
