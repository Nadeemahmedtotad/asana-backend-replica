# def normalize(obj):
#     """
#     Normalize response for comparison:
#     - sort lists
#     - remove timestamps if needed
#     - ignore ordering
#     """
#     if isinstance(obj, dict):
#         return {k: normalize(v) for k, v in obj.items()}
#     if isinstance(obj, list):
#         return sorted(
#             [normalize(v) for v in obj],
#             key=lambda x: str(x),
#         )
#     return obj


# def compare_structures(local_resp, asana_resp):
#     local_norm = normalize(local_resp)
#     asana_norm = normalize(asana_resp)

#     if local_norm.keys() != asana_norm.keys():
#         raise AssertionError(
#             f"Key mismatch: {local_norm.keys()} vs {asana_norm.keys()}"
#         )


def normalize(obj):
    """
    Normalize API responses to compare structure, not values.
    """
    if isinstance(obj, dict):
        return {k: normalize(v) for k, v in obj.items() if k != "next_page"}

    if isinstance(obj, list):
        return sorted(
            [normalize(v) for v in obj],
            key=lambda x: sorted(x.keys()) if isinstance(x, dict) else str(x),
        )

    return obj


def compare_structures(local, asana):
    if type(local) != type(asana):
        raise AssertionError(
            f"Type mismatch: {type(local)} != {type(asana)}"
        )

    if isinstance(local, dict):
        local_keys = set(local.keys())
        asana_keys = set(asana.keys())

        if not local_keys.issubset(asana_keys):
            raise AssertionError(
                f"Local has extra keys: {local_keys - asana_keys}"
            )

        for key in local_keys:
            compare_structures(local[key], asana[key])

    elif isinstance(local, list):
        if not local:
            return
        compare_structures(local[0], asana[0])
