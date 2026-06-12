# Tradexa Technologies — Python Development Intern Assignment

A Django project with two apps, each backed by its own database:

1. **`accounts`** — `User` (custom user model) and `Post` models.
2. **`products`** — `Product` model.

## Requirements covered

- [x] Custom `User` model with `first_name`, `last_name`, `email`, `password`, `username`.
- [x] `Post` model with `user`, `text`, `created_at`, `updated_at`.
- [x] `Post.user` is a `ForeignKey` to `User` defined with `db_constraint=False`
  — the relationship is fully understood and enforced by Django at the
  **model/ORM level**, but **no foreign key constraint is created in the
  database** itself.
- [x] `Product` model with `name`, `weight`, `price`, `created_at`, `updated_at`.
- [x] `accounts` and `products` apps use **two separate databases**
  (`db_users.sqlite3` and `db_products.sqlite3`), wired up via a custom
  `DATABASE_ROUTERS` (`core/db_routers.py`).
- [x] A form (`PostForm`) lets an **authenticated** user create a `Post`
  (view: `post_create_view`, template: `accounts/post_form.html`).
- [x] All models (`User`, `Post`, `Product`) are registered on the Django
  admin dashboard.

## Project structure

```
tradexa_assignment/
├── manage.py
├── requirements.txt
├── core/
│   ├── settings.py        # two DATABASES + DATABASE_ROUTERS + AUTH_USER_MODEL
│   ├── urls.py
│   └── db_routers.py       # routes accounts -> default db, products -> products_db
├── accounts/
│   ├── models.py          # User(AbstractUser), Post (FK with db_constraint=False)
│   ├── admin.py            # registers User & Post
│   ├── forms.py            # PostForm, SignUpForm
│   ├── views.py            # post_list_view, post_create_view, signup_view
│   ├── urls.py
│   └── templates/
└── products/
    ├── models.py            # Product
    ├── admin.py             # registers Product
    └── migrations/
```

## Setup & Run locally

1. **Clone the repo and install dependencies** (Python 3.10+ recommended):

   ```bash
   git clone <your-repo-url>
   cd tradexa_assignment
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Run migrations** (this creates `db_users.sqlite3` for the `accounts`
   app and `db_products.sqlite3` for the `products` app):

   ```bash
   python manage.py migrate
   python manage.py migrate --database=products_db
   ```

3. **Create a superuser** (for the admin dashboard):

   ```bash
   python manage.py createsuperuser
   ```

4. **Run the development server:**

   ```bash
   python manage.py runserver
   ```

5. **Visit the app:**

   - `http://127.0.0.1:8000/` — list of posts (login required)
   - `http://127.0.0.1:8000/signup/` — register a new user
   - `http://127.0.0.1:8000/login/` — login
   - `http://127.0.0.1:8000/posts/new/` — create a new post (authenticated users only)
   - `http://127.0.0.1:8000/admin/` — admin dashboard (User, Post, Product all registered)

## How the two-database setup works

`core/settings.py` defines two database aliases:

- `default` → `db_users.sqlite3` (used by `accounts` app)
- `products_db` → `db_products.sqlite3` (used by `products` app)

`core/db_routers.py` defines `DatabaseRouter`, which:

- Sends all reads/writes for `accounts` models (`User`, `Post`) to `default`.
- Sends all reads/writes for `products` models (`Product`) to `products_db`.
- Ensures migrations for each app only apply to their respective database.

## How the model-level (not DB-level) FK works

In `accounts/models.py`:

```python
class Post(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='posts',
        db_constraint=False,   # <-- no FK constraint in the database schema
    )
    ...
```

Django still treats `user` as a normal relational field — `post.user`,
`user.posts.all()`, cascading behaviour on `on_delete`, form validation,
etc. all work as expected. The only difference is that `db_constraint=False`
prevents Django from adding a `FOREIGN KEY ... REFERENCES` constraint to the
underlying database table, satisfying the assignment's requirement of a
model-level-only relationship.
