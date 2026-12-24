"""add table account

Revision ID: 10c65eda3fd3
Revises: 7615b7f960c2
Create Date: 2026-12-24 11:45:04.869151

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# Revision identifiers
revision: str = "10c65eda3fd3"
down_revision: Union[str, Sequence[str], None] = "7615b7f960c2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


# Apply migration
def upgrade() -> None:

    op.create_table(
        "account",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("Email", sa.String(30))
    )


# Reverse migration
def downgrade() -> None:

    op.drop_table("account")