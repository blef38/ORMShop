from django.http import Http404
from django.shortcuts import render, get_object_or_404
from main.models import Car, Sale


def cars_list_view(request):
    # получите список авто
    cars = Car.objects.all()
    template_name = 'main/list.html'
    return render(request, template_name, {'cars': cars})  # передайте необходимый контекст


def car_details_view(request, car_id):
    # получите авто, если же его нет, выбросьте ошибку 404
    car = get_object_or_404(Car, id=car_id)
#    template_name = 'main/details.html'
#    return render(request, template_name, {'cars': car})  # передайте необходимый контекст
    return render(request, 'main/details.html', {'car': car})


def sales_by_car(request, car_id):
    try:
        # получите авто и его продажи
        car = Car.objects.get(id=car_id)
        sales = Sale.objects.filter(car=car)  # ← ДОБАВЬТЕ ЭТУ СТРОЧКУ!

        template_name = 'main/sales.html'
        return render(request, template_name, {
            'car': car,
            'sales': sales  # ← ПЕРЕДАЙТЕ ПРОДАЖИ В КОНТЕКСТ
        })
    except Car.DoesNotExist:
        raise Http404('Car not found')