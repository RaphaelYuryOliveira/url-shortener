import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from app.services.create_url_service import create_short_url
from app.forms.create_url_form import UrlCreateForm
from app.exceptions import InvalidCode

@csrf_exempt
def create_url(request):
    try:
        if request.method == 'POST':
            data = json.loads(request.body)

            form = UrlCreateForm(data)

            if form.is_valid():
                try:
                    new_url = create_short_url(form.cleaned_data)

                    return JsonResponse({
                        "short_code": new_url.short_code,
                        "original_url": new_url.original_url
                    }, status=201)
                except InvalidCode as e:
                    return JsonResponse({"error": str(e)}, status=422)
            else:
                return JsonResponse({
                        "errors": form.errors.get_json_data()
                    }, status=422)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=422)
    
    return JsonResponse({"error": "Method not allowed"}, status=405)