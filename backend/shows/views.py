import json
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.utils.dateparse import parse_date
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import TvShow


def _parse_payload(request):
    if request.POST:
        return request.POST
    if request.body:
        try:
            return json.loads(request.body.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return {}
    return {}


def _pick(data, *keys, default=""):
    for k in keys:
        if k in data and data[k] is not None:
            return data[k]
    return default


@csrf_exempt
@require_http_methods(["GET", "POST"])
def tvshow_list(request):
    if request.method == "GET":
        items = [show.to_dict() for show in TvShow.objects.order_by("id")]
        return JsonResponse(items, safe=False)

    data = _parse_payload(request)
    premiere_raw = str(_pick(data, "premiere", "Premiere", default="")).strip()
    show = TvShow.objects.create(
        title=str(_pick(data, "title", "Title", default="")).strip(),
        genre=str(_pick(data, "genre", "Genre", default="")).strip(),
        premiere=parse_date(premiere_raw) if premiere_raw else None,
        showrunner=str(_pick(data, "showrunner", "Showrunner", default="")).strip(),
        description=str(_pick(data, "description", "Description", default="")).strip(),
        poster=str(_pick(data, "poster", "Poster", default="")).strip(),
    )
    return JsonResponse(show.to_dict(), status=201)


@csrf_exempt
@require_http_methods(["GET", "PUT", "PATCH", "DELETE"])
def tvshow_detail(request, pk):
    show = get_object_or_404(TvShow, pk=pk)

    if request.method == "GET":
        return JsonResponse(show.to_dict())

    if request.method == "DELETE":
        show.delete()
        return JsonResponse({"deleted": True}, status=200)

    data = _parse_payload(request)
    premiere_raw = _pick(data, "premiere", "Premiere", default=None)

    show.title = str(_pick(data, "title", "Title", default=show.title)).strip()
    show.genre = str(_pick(data, "genre", "Genre", default=show.genre)).strip()
    if premiere_raw is not None:
        premiere_str = str(premiere_raw).strip()
        show.premiere = parse_date(premiere_str) if premiere_str else None
    show.showrunner = str(_pick(data, "showrunner", "Showrunner", default=show.showrunner)).strip()
    show.description = str(_pick(data, "description", "Description", default=show.description)).strip()
    show.poster = str(_pick(data, "poster", "Poster", default=show.poster)).strip()
    show.save()
    return JsonResponse(show.to_dict())