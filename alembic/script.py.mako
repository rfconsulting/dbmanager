"""Alembic configuration file."""

import os
from datetime import datetime

# Revision identifiers
revision = "${rev}"
down_revision = ${down_rev}
branch_labels = ${branch_labels}
depends_on = ${depends_on}


def upgrade() -> None:
    """Upgrade to this migration."""
    pass


def downgrade() -> None:
    """Downgrade from this migration."""
    pass
