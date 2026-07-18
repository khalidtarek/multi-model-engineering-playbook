"""Layered serializer/API/UI fixture kept in one module for portability."""

import csv
import io


def serialize(rows):
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=["name", "status"])
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def authorized_export(user, rows):
    if not user.get("can_export"):
        raise PermissionError("export denied")
    return serialize(rows)


def export_action(user, rows):
    return {"content_type": "text/csv", "body": authorized_export(user, rows)}
