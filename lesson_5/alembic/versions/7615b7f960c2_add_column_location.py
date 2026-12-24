"""add column location

Revision ID: 7615b7f960c2
Revises: 3454f4860ad1
Create Date: 2026-12-24 11:39:37.038012

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7615b7f960c2'
down_revision: Union[str, Sequence[str], None] = '3454f4860ad1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
     op.add_column("products",sa.Column('location',sa.String(30)))
       
    


def downgrade() -> None:
     op.drop_column('products','location')
    
