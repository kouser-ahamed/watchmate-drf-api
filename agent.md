# WatchMate: Revision Notes

The topics covered so far in this project, in the order they were learned. Each topic has the key idea, the code and the common mistakes.

---

## 1. Project setup

**Key idea:** a Django **project** holds the settings. An **app** holds one feature (models, views, URLs). One project can have many apps.

```bash
python3 -m venv menv               # create a virtual environment
source menv/bin/activate           # activate it
pip install Django
django-admin startproject watchmate
cd watchmate
python manage.py startapp watchlist_app
```

Register the app in `watchmate/settings.py`:

```python
INSTALLED_APPS = [
    ...
    'watchlist_app',
]
```

**Remember:**
- `manage.py` is the command-line tool for the project. Run every `python manage.py ...` command from the folder that contains it.
- Activate the virtual environment in every new terminal.

---

## 2. Models

**Key idea:** a model is a Python class that describes a database table. Each class attribute is a column.

```python
from django.db import models

class Movie(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=200)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
```

**Remember:**
- `models.Model` is Django's base class, from `from django.db import models`. It is not your `models.py` file. Inheriting from it turns the class into a database table and gives it `Movie.objects.all()`, `.get()`, `.create()`, `.filter()`.
- Django adds the `id` primary key column on its own.
- `__str__` decides how an object shows as text. Without it, the admin shows `Movie object (1)`. With it, the admin shows the movie name.

---

## 3. Migrations

**Key idea:** a migration turns model changes into database changes.

```bash
python manage.py makemigrations    # write a migration file from model changes
python manage.py migrate           # apply migration files to the database
```

**Remember:**
- `makemigrations` only writes a file in `migrations/`. `migrate` changes the database.
- Run both after every model change.
- The table name is `<app>_<model>`, for example `watchlist_app_movie`.

---

## 4. Django admin

**Key idea:** the admin panel is a ready-made web page to add, edit and delete model data.

```python
# watchlist_app/admin.py
from django.contrib import admin
from watchlist_app.models import Movie

admin.site.register(Movie)
```

```bash
python manage.py createsuperuser
python manage.py runserver         # open http://127.0.0.1:8000/admin/
```

**Remember:**
- The admin builds forms from the model fields: `CharField` becomes a text box, `BooleanField` a checkbox.
- Saving in the admin runs an SQL `INSERT` through the ORM.

---

## 5. URL routing

**Key idea:** the project `urls.py` sends a URL prefix to an app's `urls.py`. The app's `urls.py` sends the rest of the URL to a view.

```python
# watchmate/urls.py
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('movie/', include('watchlist_app.urls')),
]
```

```python
# watchlist_app/urls.py
from django.urls import path
from watchlist_app.views import movie_list, movie_details

urlpatterns = [
    path('list/', movie_list, name='movie_list'),
    path('<int:pk>/', movie_details, name='movie_details'),
]
```

**Remember:**
- The prefixes join together: `'movie/'` + `'list/'` = `/movie/list/`.
- Keep the trailing `/` on the prefix. `'movie'` + `'list/'` gives `/movielist/`.
- `<int:pk>` matches only numbers and passes the value to the view as `pk`.
- `/movie/` alone gives 404 when no pattern is `''`. The prefix is not a URL by itself.
- Import a view from its module: `from watchlist_app.views import movie_list`, not `from watchlist_app import movie_list`.

---

## 6. Plain Django JSON views (before DRF)

**Key idea:** return data as JSON with `JsonResponse`.

```python
from django.http import JsonResponse
from watchlist_app.models import Movie

def movie_list(request):
    movies = Movie.objects.all()
    data = {'movies': list(movies.values())}
    return JsonResponse(data)

def movie_details(request, pk):
    movie = Movie.objects.get(pk=pk)
    data = {
        'id': movie.id,
        'name': movie.name,
        'description': movie.description,
        'active': movie.active,
    }
    return JsonResponse(data)
```

**Remember:**
- A QuerySet cannot become JSON directly. Use `list(queryset.values())`.
- `JsonResponse` takes a dict by default. `JsonResponse()` with no data gives a `TypeError`.
- A QuerySet is lazy: the SQL runs only when the data is used, for example inside `list(...)`.

**Problem this leaves:** the dict is built by hand in every view. There is no easy way to validate incoming JSON and save it. DRF serializers solve this.

---

## 7. Installing Django REST Framework

```bash
pip install djangorestframework
```

```python
INSTALLED_APPS = [
    ...
    'rest_framework',
]
```

**Remember:**
- Without `'rest_framework'` in `INSTALLED_APPS`, the browsable API page cannot find its templates.
- API code goes in its own folder: `watchlist_app/api/` with `serializers.py`, `views.py` and `urls.py`.

---

## 8. Serializers (`serializers.Serializer`)

**Key idea:** a serializer converts in both directions.

- **Serialization** (GET): model object to dict to JSON.
- **Deserialization** (POST, PUT): JSON to dict, then validation, then a model object.

```python
from rest_framework import serializers
from watchlist_app.models import Movie

class MovieSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField()
    description = serializers.CharField()
    active = serializers.BooleanField()

    def create(self, validated_data):
        return Movie.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get('description', instance.description)
        instance.active = validated_data.get('active', instance.active)
        instance.save()
        return instance
```

| Use | Code |
|-----|------|
| One object out | `MovieSerializer(movie).data` |
| Many objects out | `MovieSerializer(movies, many=True).data` |
| Create from JSON | `MovieSerializer(data=request.data)` then `.save()` runs `create()` |
| Update from JSON | `MovieSerializer(movie, data=request.data)` then `.save()` runs `update()` |
| Check input | `.is_valid()`, then read `.errors` when it fails |

**Remember:**
- `read_only=True` on `id`: the client never sends it.
- Forgetting `many=True` for a QuerySet gives an error, because the serializer looks for `name` on the QuerySet.
- `.save()` calls `create()` when there is no instance and `update()` when there is one.

---

## 9. Function-based API views (`@api_view`)

**Key idea:** `@api_view` turns a normal function into a DRF view. `request.method` selects the action.

```python
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET', 'POST'])
def movie_list(request):
    if request.method == 'GET':
        movies = Movie.objects.all()
        serializer = MovieSerializer(movies, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = MovieSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def movie_details(request, pk):
    if request.method == 'GET':
        try:
            movie = Movie.objects.get(pk=pk)
        except Movie.DoesNotExist:
            return Response({'error': 'Movie not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = MovieSerializer(movie)
        return Response(serializer.data)

    if request.method == 'PUT':
        movie = Movie.objects.get(pk=pk)
        serializer = MovieSerializer(movie, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        movie = Movie.objects.get(pk=pk)
        movie.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
```

**Common errors:**

| Error | Cause | Fix |
|-------|-------|-----|
| `"Response" is not defined` | Missing import | `from rest_framework.response import Response` |
| `.accepted_renderer not set on Response` | DRF `Response` used without a DRF view | Add `@api_view()` above the function |
| `Movie.DoesNotExist` with a 500 | `.get()` found nothing | Catch it with `try/except` and return 404 |

**Remember:**
- `@api_view()` with no list allows only GET.
- DRF `Response` needs a renderer, and only a DRF view (`@api_view` or `APIView`) sets one. The renderer picks JSON or the browsable HTML page.

---

## 10. HTTP methods and status codes

| Method | Action | Success code |
|--------|--------|--------------|
| GET | Read | `200 OK` |
| POST | Create | `201 Created` |
| PUT | Replace / update | `200 OK` |
| DELETE | Delete | `204 No Content` |

| Code | Meaning |
|------|---------|
| `400 Bad Request` | Invalid data sent by the client (validation failed) |
| `404 Not Found` | The object does not exist |
| `500 Internal Server Error` | An unhandled error in the server code |

Use the names from `rest_framework.status`, for example `status.HTTP_201_CREATED`, instead of bare numbers.

---

## 11. Class-based API views (`APIView`)

**Key idea:** each HTTP method is a method on the class. No `if request.method == ...` checks.

```python
from rest_framework.views import APIView

class MovieListAV(APIView):

    def get(self, request):
        movies = Movie.objects.all()
        serializer = MovieSerializer(movies, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MovieSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MovieDetailAV(APIView):

    def get(self, request, pk): ...
    def put(self, request, pk): ...
    def delete(self, request, pk): ...
```

```python
# urls.py
path('list/', MovieListAV.as_view(), name='movie_list'),
path('<int:pk>/', MovieDetailAV.as_view(), name='movie_details'),
```

**Remember:**
- In `urls.py`, a class view needs `.as_view()`.
- Common naming: `...AV` for an APIView. One class for the list (GET all, POST) and one for the detail (GET one, PUT, DELETE).
- A method that is not defined, for example `patch`, returns `405 Method Not Allowed` on its own.

---

## 12. Validation

There are three levels. All of them run during `serializer.is_valid()`. A failure returns `400` with the error message.

### 12.1 Field-level validation

A method named `validate_<field_name>` checks one field.

```python
def validate_name(self, value):
    if len(value) < 2:
        raise serializers.ValidationError("Name is too short")
    return value
```

Error response: `{"name": ["Name is too short"]}`

### 12.2 Object-level validation

The `validate` method checks several fields together.

```python
def validate(self, data):
    if data['name'] == data['description']:
        raise serializers.ValidationError("Name and description should not be the same")
    return data
```

Error response: `{"non_field_errors": ["Name and description should not be the same"]}`

### 12.3 Validators

A reusable function, passed with `validators=[...]`.

```python
def name_length(value):
    if len(value) < 2:
        raise serializers.ValidationError("Name is too short")
    return value

class MovieSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=50, validators=[name_length])
```

**Remember:**
- Always `return value` or `return data` at the end. Without it, the field becomes `None`.
- `max_length` on a serializer field gives a validation error before the database sees the data.
- A partial update does not always send every field. Read missing fields from the instance:
  ```python
  name = data.get('name', getattr(self.instance, 'name', None))
  ```

### Test data

| Test | JSON | Expected |
|------|------|----------|
| Valid | `{"name": "The Dark Knight", "description": "Batman faces the Joker...", "active": true}` | `201` |
| Field level | `{"name": "A", "description": "Testing", "active": true}` | `400`, `"name"` error |
| Object level | `{"name": "Avatar", "description": "Avatar", "active": true}` | `400`, `"non_field_errors"` |

---

## 13. ModelSerializer

**Key idea:** `ModelSerializer` reads the model and builds the fields, `create()` and `update()` on its own.

```python
class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = "__all__"
        # fields = ['id', 'name', 'description']   # only these fields
        # exclude = ['active']                      # all fields except these
```

**Remember:**
- Use only one of `fields` or `exclude`.
- `id` is read-only on its own.
- Field-level and object-level validation methods work the same way as in `Serializer`.
- Model rules such as `max_length` become serializer validation on their own.

---

## 14. Custom serializer fields (`SerializerMethodField`)

**Key idea:** add a computed field that is not in the model. It is read-only.

```python
class MovieSerializer(serializers.ModelSerializer):
    len_name = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = "__all__"

    def get_len_name(self, object):
        return len(object.name)
```

**Remember:**
- The method name must be `get_<field_name>`.
- The value is in the GET response only. It is never saved to the database.

---

## 15. Model relationships (`ForeignKey`)

**Key idea:** the `Movie` model was replaced by two related models. One `StreamPlatform` has many `WatchList` items (one-to-many).

```python
class StreamPlatform(models.Model):
    name = models.CharField(max_length=30)
    about = models.CharField(max_length=150)
    website = models.URLField(max_length=100)

    def __str__(self):
        return self.name


class WatchList(models.Model):
    title = models.CharField(max_length=50)
    storyline = models.CharField(max_length=200)
    platform = models.ForeignKey(StreamPlatform, on_delete=models.CASCADE, related_name='watchlist')
    active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
```

**Remember:**
- `ForeignKey` stores the related object's id. In the database the column is `platform_id`.
- `on_delete=models.CASCADE`: deleting a platform also deletes all its watchlist items.
- `related_name='watchlist'`: the name for the reverse side. `platform.watchlist.all()` gives all items of that platform. Without it, the default name is `watchlist_set`.
- `URLField` checks that the value is a valid URL.
- `auto_now_add=True` sets the time once, when the object is created.
- With a `ModelSerializer` and `fields = "__all__"`, a `ForeignKey` shows as the platform's id. When creating a `WatchList`, send `"platform": 1`.
- Deleting a model and adding new ones needs `makemigrations` and `migrate` again. Register the new models in `admin.py`.

---

## 16. Views and URLs for two models

Each model gets a list view and a detail view.

```python
# watchmate/urls.py
path('api/', include('watchlist_app.api.urls')),
```

```python
# watchlist_app/api/urls.py
urlpatterns = [
    path('watchlist/', WatchListAV.as_view(), name='watchlist-list'),
    path('watchlist/<int:pk>/', WatchListDetailAV.as_view(), name='watchlist-detail'),
    path('platforms/', StreamPlatformAV.as_view(), name='stream-list'),
    path('platforms/<int:pk>/', StreamPlatformDetailAV.as_view(), name='stream-detail'),
    path('watchlist/<int:pk>/review-create/', ReviewCreate.as_view(), name='review-create'),
    path('watchlist/<int:pk>/reviews/', ReviewList.as_view(), name='review-list'),
    path('watchlist/<int:watchlist_pk>/reviews/<int:pk>/', ReviewDetail.as_view(), name='review-detail'),
]
```

| URL | View | Methods |
|-----|------|---------|
| `/api/watchlist/` | `WatchListAV` | GET, POST |
| `/api/watchlist/<id>/` | `WatchListDetailAV` | GET, PUT, DELETE |
| `/api/platforms/` | `StreamPlatformAV` | GET, POST |
| `/api/platforms/<id>/` | `StreamPlatformDetailAV` | GET, PUT, DELETE |
| `/api/watchlist/<id>/review-create/` | `ReviewCreate` | POST |
| `/api/watchlist/<id>/reviews/` | `ReviewList` | GET |
| `/api/watchlist/<watchlist_id>/reviews/<id>/` | `ReviewDetail` | GET, PUT, PATCH, DELETE |

**Remember:**
- `name=` in each `path` must be unique, and using a consistent style (such as `resource-action` with hyphens) keeps URL names predictable.
- Use resource nouns (`watchlist/`, `platforms/`) instead of generic words like `list/`, so every endpoint clearly states what resource it returns.

---

## 17. Testing the API by hand

- **Browsable API:** open the URL in a browser. Use the **Content** box at the bottom of the page to send POST and PUT requests.
- **curl:**
  ```bash
  curl http://127.0.0.1:8000/watch/list/
  ```
- **Postman or Thunder Client:** good for POST, PUT and DELETE.
- **Smoke test:** a quick first check. Call each main endpoint once and confirm the status code and response shape. It finds big breaks, not small details.

---

## 18. Git workflow used in this project

```bash
git init -b main
git remote add origin git@github.com:kouser-ahamed/watchmate-drf-api.git
git add .
git commit -m "message"
git push -u origin main
```

- Work happens on the `dev` branch. Changes reach `main` through a pull request.
- `.gitignore` keeps out `venv/`, `__pycache__/`, `db.sqlite3`, `.env` and editor folders.
- Never commit the virtual environment. Each person makes their own from the install steps in `README.md`.
- `-u` on the first push sets tracking. After that, `git push` is enough.

---

## 19. Nested serializers

**Key idea:** a nested serializer puts one serializer inside another, so related objects appear directly in the JSON response instead of only their IDs.

```python
class WatchListSerializer(serializers.ModelSerializer):

    class Meta:
        model = WatchList
        fields = "__all__"


class StreamPlatformSerializer(serializers.ModelSerializer):
    watchlist = WatchListSerializer(many=True, read_only=True)

    class Meta:
        model = StreamPlatform
        fields = "__all__"
```

**Remember:**
- The field name (`watchlist`) must match the `related_name` on the `ForeignKey` in `WatchList`.
- `many=True` is required because one `StreamPlatform` has many `WatchList` items.
- `read_only=True` includes the nested list in GET responses without requiring it when creating or updating a platform via POST or PUT.
- Define `WatchListSerializer` above `StreamPlatformSerializer` in `serializers.py` so Python can reference it.

---

## 20. Serializer relations

**Key idea:** instead of nesting the entire related object, DRF relation fields let you show only a string, an ID, or a link for each related item.

```python
class StreamPlatformSerializer(serializers.ModelSerializer):
    watchlist = WatchListSerializer(many=True, read_only=True)
    # watchlist = serializers.StringRelatedField(many=True)
    # watchlist = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    # watchlist = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='watchlist_details')
```

| Field | Output for each item | Extra requirement |
|-------|----------------------|-------------------|
| `StringRelatedField` | `__str__` text (e.g. `"Dark"`) | Read-only |
| `PrimaryKeyRelatedField` | Primary key ID (e.g. `1`) | `read_only=True` or `queryset=...` |
| `HyperlinkedRelatedField` | Full detail URL (e.g. `http://.../watch/list/1/`) | `view_name` + `context={'request': request}` in the view |

**Common errors:**

| Error | Cause | Fix |
|-------|-------|-----|
| `ImproperlyConfigured: Could not resolve URL for hyperlinked relationship` | Wrong `view_name` (for example `'movie-detail'`) | Match the `name=` in `urls.py` (`'watchlist_details'`) |
| `AssertionError: HyperlinkedRelatedField requires the request in the serializer context` | Missing `context={'request': request}` in the view | Pass `context={'request': request}` to the serializer |

**Remember:**
- Pass `many=True` when the relation is one-to-many.
- `HyperlinkedRelatedField` needs `context={'request': request}` in every view that serializes it, so DRF can build the full URL.

---

## 21. Review model and field validators

**Key idea:** a `Review` model connects to `WatchList` with a `ForeignKey`, enforces a 1–5 rating with Django's built-in validators, and nests inside `WatchListSerializer`.

```python
from django.core.validators import MinValueValidator, MaxValueValidator

class Review(models.Model):
    rating = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    watchlist = models.ForeignKey(WatchList, on_delete=models.CASCADE, related_name='reviews')
    description = models.CharField(max_length=200, null=True)
    active = models.BooleanField(default=True)
    created = models.DateField(auto_now_add=True)
    updated = models.DateField(auto_now=True)

    def __str__(self):
        return str(self.rating) + " | " + self.watchlist.title
```

**Common errors:**

| Error | Cause | Fix |
|-------|-------|-----|
| `TypeError: Field.__init__() got an unexpected keyword argument 'Auto_now_add'` | Capital `A` in `Auto_now_add` | Use lowercase `auto_now_add=True` |
| `TypeError: __str__ returned non-string (type int)` | Returning `self.rating` directly | Convert to string with `str(self.rating)` |

**Remember:**
- `MinValueValidator(1)` and `MaxValueValidator(5)` restrict the rating to 1–5.
- `auto_now_add=True` sets the date once on creation; `auto_now=True` updates it on every `.save()`.
- `null=True` lets `description` be `NULL` in the database.
- A 1-item tuple in Python needs a trailing comma: `exclude = ('watchlist',)`.

---

## 22. Generic views and mixins

**Key idea:** `GenericAPIView` + mixins replace manual `objects.all()` and `serializer.is_valid()` boilerplate with reusable `self.list(...)` and `self.create(...)` methods.

```python
from rest_framework import generics, mixins

class ReviewList(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)


class ReviewDetail(mixins.RetrieveModelMixin, generics.GenericAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)
```

For nested URLs like `list/<int:pk>/reviews/`, override `get_queryset()` and `perform_create()` instead of using a static `queryset`:

```python
class ReviewList(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    serializer_class = ReviewSerializer

    def get_queryset(self):
        pk = self.kwargs['pk']
        return Review.objects.filter(watchlist=pk)

    def perform_create(self, serializer):
        pk = self.kwargs.get('pk')
        watchlist = WatchList.objects.get(pk=pk)
        serializer.save(watchlist=watchlist)
```

Concrete generic views combine `GenericAPIView` and the mixins into a single class, so you don't even have to write `get()`, `post()`, `put()`, or `delete()`:

```python
class ReviewList(generics.ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

class ReviewDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
```

You can also split `ListCreateAPIView` into `CreateAPIView` and `ListAPIView`, and scope `ReviewDetail` to a parent `WatchList` using a second URL parameter name (`watchlist_pk`):

```python
# urls.py
path('list/<int:pk>/reviews-create/', ReviewCreate.as_view(), name='review-create'),
path('list/<int:pk>/reviews/', ReviewList.as_view(), name='reviews-list'),
path('list/<int:watchlist_pk>/reviews/<int:pk>/', ReviewDetail.as_view(), name='review-detail'),
```

**Common errors:**

| Error | Cause | Fix |
|-------|-------|-----|
| `PatternError: redefinition of group name 'pk'` | Using `<int:pk>` twice in one URL pattern (e.g. `list/<int:pk>/reviews/<int:pk>/`) | Rename the parent parameter to `<int:watchlist_pk>` |
| `AttributeError: module 'rest_framework.generics' has no attribute 'RetrieveModelMixin'` | Imported/referenced `RetrieveModelMixin` from `generics` | Use `mixins.RetrieveModelMixin` |
| `IntegrityError: NOT NULL constraint failed: watchlist_app_review.watchlist_id` | `exclude = ('watchlist',)` in `ReviewSerializer` drops `watchlist` from `validated_data` | Either use `fields = "__all__"` or attach `watchlist` in `perform_create()` |
| `404 Not Found` on `/watch/review` | Missing `s` and trailing `/` | Use `/watch/list/<pk>/reviews/` or `/watch/reviews/<pk>/` |

**Remember:**
- `ListModelMixin` gives `self.list()`, `CreateModelMixin` gives `self.create()`, and `RetrieveModelMixin` gives `self.retrieve()` (including automatic `404` when `pk` does not exist).
- `get_queryset(self)` filters dynamically per request using `self.kwargs['pk']`.
- `perform_create(self, serializer)` lets you pass extra fields (like `watchlist=watchlist`) to `serializer.save()`.
- `GenericAPIView` reads `queryset` (or `get_queryset()`) and `serializer_class`.
- Put `GenericAPIView` after the mixins in the base class list.

---

## Next topics in the course

- ViewSets and routers
- Authentication: Basic, Token, JWT
- Permissions
- Throttling
- Filtering, searching and ordering
- Pagination
- Automated testing with `APITestCase`
