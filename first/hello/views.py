from django.shortcuts import render
from .models import *
from django.db.models import Count, Avg, Min, Max
# Create your views here.

# Задание 1.

def one(request):
    books = Book.objects.filter(is_available = True).order_by('title')
    context = {
        'books' : books
    }
    return render(request, 'first.html', context)

# Создайте функцию, которая должна: 

#     получить все книги, которые в наличии и отсортируйте их по названию в алфавитном порядке,
#     передать список книг в шаблон.
     
# В шаблоне: 

#     отобразите заголовок «Книги в наличии»,
#     выведите таблицу с колонками: Название, Автор, Год издания, Цена (формат 2 знака после запятой используя фильтр),
#     если книг нет — покажите сообщение: «Нет доступных книг».
     
# Подсказка: {% empty %} - если нет данных



# Задание 2

def two(request):
    author_id = 1
    authors = Author.objects.get(id = author_id)
    author_books = Book.objects.filter(author=author_id).order_by('-publication_year')
    context = {
        'authors': authors,
        'author_books': author_books
    }
    return render(request, 'second.html', context)

# Создайте функцию, которая должна: 

#     получить автора по author_id,
#     получить все книги этого автора, отсортированные по году издания (от новых к старым),
#     передать в шаблон самого автора и его книги.
     
# В шаблоне: 

#     отобразите заголовок: «Книги автора: author»,
#     выведите список книг в виде нумерованного списка,
#     для каждой книги укажите: название, год издания и цену,
#     если у автора нет книг — напишите: «У этого автора пока нет книг в каталоге».
 
# Подсказка: Для получения всех книг автора можно обращаться по id Book.objects.filter(author=author_id).



# Задание 3

def three(request):
    books_amount = Book.objects.aggregate(amount = Count('id'))
    books_avg = Book.objects.aggregate(avgg = Avg('price'))
    books_max = Book.objects.aggregate(max_date=Max('publication_year'))
    books_min = Book.objects.aggregate(min_date=Min('publication_year'))
    list_authors = Author.objects.annotate(ann=Count('book')).filter(ann__gt=1)

    context = {
        'books_amount': books_amount['amount'],
        'books_avg': books_avg['avgg'],
        'books_max': books_max['max_date'],
        'books_min': books_min['min_date'],
        'list_authors': list_authors

    }
    return render(request, 'third.html', context)

# Создайте функцию, которая должна с помощью агрегатных функций и аннотаций получить: 

#     Общее количество книг в каталоге.
#     Среднюю цену всех книг (округлена до 2 знаков).
#     Самый ранний и самый поздний год издания.
#     Список авторов, у которых более одной книги, с указанием количества их книг.
     
# В шаблоне : 

#     отобразите раздел «Общая статистика»:
#         «Всего книг: X»
#         «Средняя цена: Y»
#         «Годы издания: от A до B»
         
#     ниже — раздел «Авторы с несколькими книгами»:
#         если таких авторов нет — напишите «Таких авторов нет»,
#         иначе выведите таблицу: Имя автора | Количество книг.

# Подсказка: используйте from django.db.models import Count, Avg, Min, Max.
# Для пункта 4 методы сравнения: value__cond, где value - переменная, cond - оператор
# Самые популярные операторы:
# gt - больше чем
# gte- больше чем и равно
# lt - меньше чем
# lte - меньше чем и равно



# Задание 4

def four(request):
    antiques = Book.objects.filter(price__gt=1000).filter(publication_year__lt=1980).order_by('-price')
    context= {
        'antiques': antiques
    }
    return render(request, 'fourth.html', context)

# Создайте функцию, которая должна: 

#     выбрать книги, которые одновременно:
#         дороже 1000 рублей,
#         опубликованы до 1980 года,     
#     отсортировать их по убыванию цены,
     
# В шаблоне: 

#     заголовок: «Дорогие старые книги»,
#     таблица с колонками: Название, Автор, Год, Цена
#     если таких книг нет — сообщение: «Не найдено дорогих старых книг».