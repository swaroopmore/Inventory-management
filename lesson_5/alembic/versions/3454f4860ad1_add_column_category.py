"""add column category

Revision ID: 3454f4860ad1
Revises: 
Create Date: 2026-12-24 11:16:52.691887

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3454f4860ad1'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("products",sa.Column('category',sa.String(30)))
   


def downgrade() -> None:
    """Downgrade schema."""
    pass
