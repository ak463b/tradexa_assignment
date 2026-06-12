"""
Database router that sends the `accounts` app (User, Post models) to the
"default" database, and the `products` app (Product model) to the
"products_db" database.

Because each app's models live in physically separate databases, Django
cannot create a real database-level foreign key constraint between Post
and User even if we wanted it to for cross-app relations. In this project
the Post -> User relationship is within the SAME database (both in
`accounts`), but it is still declared with db_constraint=False as required
by the assignment ("Foreign key relationship exists between User and Post
on Model level not on Database level") -- i.e. Django/ORM enforces and
understands the relationship, but no FK constraint is created in the
database schema itself.
"""


class DatabaseRouter:
    """
    A router that controls which database each app's models use.
    """

    # Maps app_label -> database alias
    route_app_labels = {
        'accounts': 'default',
        'products': 'products_db',
    }

    def db_for_read(self, model, **hints):
        return self.route_app_labels.get(model._meta.app_label)

    def db_for_write(self, model, **hints):
        return self.route_app_labels.get(model._meta.app_label)

    def allow_relation(self, obj1, obj2, **hints):
        db1 = self.route_app_labels.get(obj1._meta.app_label)
        db2 = self.route_app_labels.get(obj2._meta.app_label)
        if db1 and db2:
            return db1 == db2
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        Make sure the `accounts` app's models only appear in the
        'default' database, and the `products` app's models only appear
        in the 'products_db' database. All other (built-in Django) apps
        such as auth, admin, sessions, etc. are migrated to 'default'.
        """
        if app_label in self.route_app_labels:
            return db == self.route_app_labels[app_label]
        return db == 'default'
