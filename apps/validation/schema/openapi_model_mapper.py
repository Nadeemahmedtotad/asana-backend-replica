from apps.openapi.parser import OpenAPIParser
from apps.validation.schema.relations import Relation


class OpenAPIModelMapper:
    """
    Extracts persistable models and relationships
    directly from the OpenAPI specification.
    """

    def __init__(self):
        parser = OpenAPIParser()
        self.spec = parser.spec
        self.schemas = self._load_persistable_schemas()

    def _load_persistable_schemas(self):
        """
        Returns only persistable OpenAPI schemas
        (schemas representing stored entities).
        """
        schemas = {}

        all_schemas = (
            self.spec
            .get("components", {})
            .get("schemas", {})
        )

        for name, schema in all_schemas.items():
            if self._is_persistable_schema(schema):
                schemas[name] = schema

        return schemas

    def _is_persistable_schema(self, schema):
        """
        Heuristic:
        - Has properties
        - Has gid
        """
        return (
            isinstance(schema, dict)
            and "properties" in schema
            and "gid" in schema.get("properties", {})
        )

    def extract_models(self):
        """
        Returns:
        {
          ModelName: {
            field_name: {
              required: bool,
              nullable: bool,
              type: str
            }
          }
        }
        """
        models = {}

        for model_name, schema in self.schemas.items():
            properties = schema.get("properties", {})
            required_fields = set(schema.get("required", []))

            fields = {}
            for field_name, field_def in properties.items():
                fields[field_name] = {
                    "required": field_name in required_fields,
                    "nullable": field_name not in required_fields,
                    "type": field_def.get("type"),
                }

            models[model_name] = fields

        return models

    def extract_relations(self):
        """
        Infers FK and M2M relations from OpenAPI schemas.
        """
        relations = set()

        for model_name, schema in self.schemas.items():
            for field_def in schema.get("properties", {}).values():

                # Foreign key
                if "$ref" in field_def:
                    target = self._ref_name(field_def["$ref"])
                    relations.add(Relation(model_name, target, "fk"))

                # Many-to-many
                if field_def.get("type") == "array":
                    items = field_def.get("items", {})
                    if "$ref" in items:
                        target = self._ref_name(items["$ref"])
                        relations.add(Relation(model_name, target, "m2m"))

        return relations

    def _ref_name(self, ref):
        return ref.split("/")[-1]
