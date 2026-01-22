def list_objects(model, query_params):
    qs = model.objects.all()

    # Basic pagination support
    limit = query_params.get("limit")
    offset = query_params.get("offset")

    if offset:
        qs = qs[int(offset):]

    if limit:
        qs = qs[: int(limit)]

    return qs


def get_object_by_gid(model, gid):
    return model.objects.get(gid=gid)
