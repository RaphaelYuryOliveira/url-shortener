Small POC to test Django

- Run migrations -> docker compose exec web python manage.py migrate
- Run tests -> docker compose run --rm web python manage.py test app/tests
- Create a short URL: POST http://localhost:8000/api/create
  ~~~
  {
	  "original_url": "https://docs.djangoproject.com/en/6.0/topics/migrations/",
  	"custom_code": "poIrO2" (optional)
  }
  ~~~
- Open the short URL: GET http://localhost:8000/api/<code_here>
