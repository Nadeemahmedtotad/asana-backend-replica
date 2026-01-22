from apps.tags.models import Tag


def tag_to_dict(tag: Tag) -> dict:
    return {
        "gid": str(tag.gid),
        "name": tag.name,
        "resource_type": "tag",
    }
