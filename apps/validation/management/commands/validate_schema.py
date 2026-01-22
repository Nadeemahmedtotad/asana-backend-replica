from django.core.management.base import BaseCommand, CommandError

from apps.validation.schema.openapi_model_mapper import OpenAPIModelMapper
from apps.validation.schema.django_model_inspector import DjangoModelInspector
from apps.validation.schema.schema_matcher import SchemaMatcher, SchemaMismatch


class Command(BaseCommand):
    help = (
        "Validate Django persistence models against persistable schemas "
        "and relationships derived from the Asana OpenAPI specification."
    )

    def handle(self, *args, **options):
        try:
            self.stdout.write("🔍 Loading OpenAPI persistable schemas...")
            openapi_mapper = OpenAPIModelMapper()
            openapi_models = openapi_mapper.extract_models()
            openapi_relations = openapi_mapper.extract_relations()

            self.stdout.write("🔍 Inspecting Django models...")
            django_inspector = DjangoModelInspector()
            django_models = django_inspector.extract_models()
            django_relations = django_inspector.extract_relations()

            self.stdout.write("🔎 Comparing schemas and relationships...")

            SchemaMatcher().compare(
                openapi_models=openapi_models,
                django_models=django_models,
                openapi_relations=openapi_relations,
                django_relations=django_relations,
            )

        except SchemaMismatch as e:
            self.stderr.write(self.style.ERROR("❌ Schema validation failed"))
            self.stderr.write(str(e))
            raise CommandError("Schema validation failed")

        self.stdout.write(
            self.style.SUCCESS(
                "✅ OpenAPI persistable schemas and relationships "
                "are supported by Django models"
            )
        )
