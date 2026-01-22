from apps.sections.models import Section


def section_to_dict(section: Section) -> dict:
    return {
        "gid": str(section.gid),
        "name": section.name,
        "resource_type": "section",
    }
