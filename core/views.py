from django.shortcuts import render
from .models import Visitor, VisitLog


def home(request):
    return render(request, 'home.html')


def game(request):
    from_name = request.GET.get('from', 'Someone')

    # Track the visitor: create or update the record
    visitor, created = Visitor.objects.get_or_create(
        name=from_name,
        defaults={'link_open_count': 1},
    )
    if not created:
        visitor.link_open_count += 1
        visitor.save(update_fields=['link_open_count'])

    # Always log the individual visit
    VisitLog.objects.create(visitor=visitor)

    return render(request, 'game.html', {'from_name': from_name})
