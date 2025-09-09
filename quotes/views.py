from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from .models import Quote
import random


def random_quote_view(request):
    quotes = Quote.objects.all()
    if not quotes:
        return render(request, "quotes/random_quote.html", {"quote": None})

    quote = get_weighted_random_quote()
    quote.views += 1
    quote.save()

    return render(request, "quotes/random_quote.html", {"quote": quote})


@require_POST
def like_quote_view(request, quote_id):
    action = request.POST.get("action")
    quote = get_object_or_404(Quote, id=quote_id)

    if action == "like":
        quote.likes += 1
    elif action == "dislike":
        quote.dislikes += 1

    quote.save()
    return redirect("random_quote")


def top_quotes_view(request):
    sort_by = request.GET.get("sort", "likes")

    if sort_by == "likes":
        quotes = Quote.objects.order_by("-likes")[:10]
    elif sort_by == "dislikes":
        quotes = Quote.objects.order_by("-dislikes")[:10]
    elif sort_by == "views":
        quotes = Quote.objects.order_by("-views")[:10]
    elif sort_by == "recent":
        quotes = Quote.objects.order_by("-id")[:10]
    else:
        quotes = Quote.objects.order_by("-likes")[:10]

    return render(request, "quotes/top_quotes.html", {"quotes": quotes, "sort_by": sort_by})


def get_weighted_random_quote():
    quotes = Quote.objects.all()
    total_weight = sum(q.weight for q in quotes)
    r = random.uniform(0, total_weight)
    upto = 0

    for quote in quotes:
        if upto + quote.weight >= r:
            return quote
        upto += quote.weight

    return quotes.last()


def get_random_quote_json(request):
    quote = get_weighted_random_quote()
    quote.views += 1
    quote.save()

    return JsonResponse({
        "success": True,
        "id": quote.id,
        "text": quote.text,
        "source": quote.source.name,
        "likes": quote.likes,
        "dislikes": quote.dislikes,
        "views": quote.views,
    })
