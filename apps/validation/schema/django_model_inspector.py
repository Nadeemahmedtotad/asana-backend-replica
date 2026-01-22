from django.apps import apps
from django.db import models

from apps.validation.schema.relations import Relation


class DjangoModelInspector:
    """
    Inspects Django ORM models to extract:
    - Field definitions
    - Nullability
    - ForeignKey relations
    - ManyToMany relations
    """

    def __init__(self):
        # Load all concrete Django models once
        self.models = self._load_models()

    def _load_models(self):
        """
        Returns all concrete Django models
        defined in INSTALLED_APPS.
        """
        all_models = []

        for model in apps.get_models():
            # Skip auto-created M2M through tables
            if model._meta.auto_created:
                continue

            all_models.append(model)

        return all_models

    def extract_models(self):
        """
        Returns:
        {
          ModelName: {
            field_name: {
              nullable: bool,
              type: str
            }
          }
        }
        """
        result = {}

        for model in self.models:
            fields = {}

            for field in model._meta.fields:
                fields[field.name] = {
                    "nullable": field.null,
                    "type": field.__class__.__name__,
                }

            result[model.__name__] = fields

        return result

    def extract_relations(self):
        """
        Extract FK and M2M relations from Django models.
        """
        relations = set()

        for model in self.models:
            source = model.__name__

            for field in model._meta.get_fields():
                # ForeignKey
                if isinstance(field, models.ForeignKey):
                    relations.add(
                        Relation(
                            source=source,
                            target=field.related_model.__name__,
                            kind="fk",
                        )
                    )

                # ManyToMany
                if isinstance(field, models.ManyToManyField):
                    relations.add(
                        Relation(
                            source=source,
                            target=field.related_model.__name__,
                            kind="m2m",
                        )
                    )

        return relations
