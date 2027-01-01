# WatchMate: Lessons

This project explained commit by commit, from the first commit to the latest. Each lesson shows the code of one commit and explains it line by line. Read the lessons in order.

For short notes by topic, see [agent.md](../agent.md). To set up the project on a computer, see the main [README](../README.md).

## Lessons

| No. | Lesson | Commit | Date |
|-----|--------|--------|------|
| 01 | [Project setup and the Movie model](lessons/01-project-setup-and-movie-model.md) | `7144a34` | 2026-12-13 |
| 02 | [README and setup guide](lessons/02-readme-setup-guide.md) | `6340cdf` | 2026-12-13 |
| 03 | [Movie list endpoint in plain Django](lessons/03-movie-list-json-endpoint.md) | `7316357` | 2026-12-13 |
| 04 | [Movie detail endpoint in plain Django](lessons/04-movie-detail-json-endpoint.md) | `d6781aa` | 2026-12-13 |
| 05 | [Install Django REST Framework](lessons/05-install-django-rest-framework.md) | `6894ffc` | 2026-12-13 |
| 06 | [First serializer and DRF views](lessons/06-first-drf-serializer-and-views.md) | `ea12afe` | 2026-12-13 |
| 07 | [Create movies with POST](lessons/07-create-movies-with-post.md) | `bed62ef` | 2026-12-17 |
| 08 | [Update movies with PUT](lessons/08-update-movies-with-put.md) | `4252af5` | 2026-12-17 |
| 09 | [Delete movies with DELETE](lessons/09-delete-movies.md) | `23e7976` | 2026-12-17 |
| 10 | [Return 404 for a missing movie](lessons/10-handle-missing-movie-with-404.md) | `a8c6595` | 2026-12-17 |
| 11 | [Class-based views with APIView](lessons/11-class-based-views-with-apiview.md) | `544dff7` | 2026-12-18 |
| 12 | [Field-level and object-level validation](lessons/12-field-and-object-validation.md) | `04f7827` | 2026-12-19 |
| 13 | [Validator functions and max_length](lessons/13-validators-and-max-length.md) | `07a761b` | 2026-12-19 |
| 14 | [ModelSerializer](lessons/14-model-serializer.md) | `5c014d8` | 2026-12-21 |
| 15 | [Choose fields with fields and exclude](lessons/15-meta-fields-and-exclude.md) | `db1eee2` | 2026-12-21 |
| 16 | [Computed fields with SerializerMethodField](lessons/16-serializer-method-field.md) | `eb254dd` | 2026-12-22 |
| 17 | [Two related models with ForeignKey](lessons/17-stream-platform-and-watchlist-models.md) | `0665e43` | 2026-12-22 |
| 18 | [StreamPlatform API and the new migration](lessons/18-stream-platform-api-and-migration.md) | `e617acc` | 2026-12-22 |
| 19 | [StreamPlatform detail view](lessons/19-stream-platform-detail-view.md) | `8a01182` | 2026-12-22 |
| 20 | [Change the URL prefix to watch/](lessons/20-change-url-prefix-to-watch.md) | `1b2d03f` | 2026-12-23 |
| 21 | [Reverse access with related_name](lessons/21-related-name-on-foreign-key.md) | `9edcf5d` | 2026-12-23 |
| 22 | [Revision notes and rules for AI agents](lessons/22-revision-notes-and-agent-rules.md) | `4fed4c2` | 2026-12-23 |
| 23 | [Nested serializers and watchlist detail URL](lessons/23-nested-serializers.md) | `7a21d40` | 2027-01-01 |
| 24 | [Serializer relations](lessons/24-serializer-relations.md) | `b4436f7` | 2027-01-01 |
| 25 | [Review model, migration, and nested ReviewSerializer](lessons/25-review-model-and-serializer.md) | `34d9009` | 2027-01-01 |
| 26 | [Review list and create with mixins and GenericAPIView](lessons/26-review-list-with-generics-and-mixins.md) | `2bec492` | 2027-01-01 |
| 27 | [Review detail with RetrieveModelMixin](lessons/27-review-detail-with-retrieve-mixin.md) | `eeeab01` | 2027-01-01 |
| 28 | [Nested WatchList reviews with get_queryset and perform_create](lessons/28-nested-watchlist-reviews.md) | `e34a380` | 2027-01-01 |
| 29 | [Concrete generic views (ListCreateAPIView and RetrieveUpdateDestroyAPIView)](lessons/29-concrete-generic-views.md) | `cf5eeff` | 2027-01-01 |
| 30 | [Separate ReviewCreate, ReviewList, and nested ReviewDetail](lessons/30-separate-review-create-list-and-nested-detail.md) | `aeb60cb` | 2027-01-01 |
| 31 | [Resource-based API URLs under api/](lessons/31-resource-based-api-urls.md) | see git log | 2027-01-02 |

Merge commits (pull requests) have no lesson, because they only bring finished work from `dev` into `main`.

## What was installed, and when

| Lesson | Package | Version | Command | Why |
|--------|---------|---------|---------|-----|
| 01 | Django | 6.1.4 | `pip install Django==6.1.4` | The web framework: models, admin, URLs, migrations |
| 01 | asgiref | 3.13.0 | Installed with Django | Django needs it for async support |
| 01 | sqlparse | 0.6.1 | Installed with Django | Django needs it to format SQL |
| 05 | djangorestframework | 3.18.3 | `pip install djangorestframework==3.18.3` | Serializers, API views and the browsable API |

SQLite, the database, comes with Python. To see what is installed now, run `pip list` with the virtual environment active.

## See the code of any commit

```bash
git show 7316357                             # the changes in one commit
git show 7316357:watchlist_app/views.py      # one file as it was in that commit
```
