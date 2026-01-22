from apps.stories.models import Story


def story_to_dict(story: Story) -> dict:
    return {
        "gid": str(story.gid),
        "text": story.text,
        "resource_type": "story",
        "created_at": story.created_at.isoformat(),
        "created_by": {
            "gid": str(story.created_by.gid),
            "name": story.created_by.name,
            "resource_type": "user",
        },
    }
