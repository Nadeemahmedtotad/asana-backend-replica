class SchemaMismatch(Exception):
    """Raised when Django models do not satisfy OpenAPI schema requirements."""
    pass


class SchemaMatcher:
    """
    Compares OpenAPI-derived persistable schemas with Django models.

    Validates:
    - Model existence
    - Field presence
    - Required vs optional fields
    - ForeignKey relations
    - Many-to-Many relations
    """

    def compare(
        self,
        openapi_models,
        django_models,
        openapi_relations=None,
        django_relations=None,
    ):
        errors = []

        # -------------------------------------------------
        # 1. Model existence validation
        # -------------------------------------------------
        for model_name in openapi_models:
            if model_name not in django_models:
                errors.append(f"Missing Django model: {model_name}")

        # -------------------------------------------------
        # 2. Field-level validation
        # -------------------------------------------------
        for model_name, openapi_fields in openapi_models.items():
            django_fields = django_models.get(model_name)
            if not django_fields:
                continue

            for field_name, field_meta in openapi_fields.items():
                if field_name not in django_fields:
                    errors.append(
                        f"{model_name}: missing field '{field_name}'"
                    )
                    continue

                # Required field check
                is_required = field_meta.get("required", False)
                django_nullable = django_fields[field_name]["nullable"]

                if is_required and django_nullable:
                    errors.append(
                        f"{model_name}.{field_name} should be required (null=False)"
                    )

        # -------------------------------------------------
        # 3. Relationship validation (FK + M2M)
        # -------------------------------------------------
        if openapi_relations is not None and django_relations is not None:
            errors.extend(
                self.compare_relations(openapi_relations, django_relations)
            )

        # -------------------------------------------------
        # Final decision
        # -------------------------------------------------
        if errors:
            raise SchemaMismatch("\n".join(errors))

        return True

    def compare_relations(self, openapi_relations, django_relations):
        """
        Validate FK and M2M relations inferred from OpenAPI
        against Django ORM relations.
        """
        errors = []

        for relation in openapi_relations:
            if relation not in django_relations:
                errors.append(
                    f"Missing {relation.kind.upper()} relation: "
                    f"{relation.source} → {relation.target}"
                )

        return errors
