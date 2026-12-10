"""Backwards-compatible alias for :mod:`codeocean.models.components`.

This module used to be a verbatim copy of ``codeocean.models.components``, which
gave every class here a second, unrelated identity. Objects returned by the
client (built from ``codeocean.models.components``) then failed type checks and
pydantic validation against the classes imported from here. Re-exporting keeps
``from codeocean.components import X`` working while guaranteeing it is the same
class the client uses.
"""

from codeocean.models.components import (  # noqa: F401
    EveryoneRole,
    GroupPermissions,
    GroupRole,
    Ownership,
    Permissions,
    SearchFilter,
    SearchFilterRange,
    SortOrder,
    UserPermissions,
    UserRole,
)
