from django.shortcuts import render

def index(request):
    context = {
        'total_value': 12500000,
        'profit_loss': 850000,
        'profit_rate': 7.3,
        'assets_count': 8,
    }
    return render(request, 'dashboard/index.html', context)