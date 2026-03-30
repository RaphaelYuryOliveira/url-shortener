from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import redirect
from app.services.get_full_url import get_url_by_code
from app.exceptions import UrlNotFound, UrlExpired

@csrf_exempt
def url_redirect(request, short_code: str): 
    if request.method != 'GET':
        return JsonResponse({"error": "Method not allowed"}, status=405)

    try:
        original_url = get_url_by_code(short_code)
        return redirect(original_url, permanent=True)
    except UrlNotFound as e:
        return JsonResponse({"error": str(e)}, status=404)
    except UrlExpired as e:
        return JsonResponse({"error": str(e)}, status=410)
