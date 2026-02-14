from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


def game(request):
    from_name = request.GET.get('from', 'Someone')
    return render(request, 'game.html', {'from_name': from_name})
