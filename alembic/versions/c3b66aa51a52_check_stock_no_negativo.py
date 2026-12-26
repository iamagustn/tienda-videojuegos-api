"""check stock no negativo

Revision ID: c3b66aa51a52
Revises: c7790a296ead
Create Date: 2026-12-26 13:40:08.622268

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c3b66aa51a52'
down_revision: Union[str, Sequence[str], None] = 'c7790a296ead'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_check_constraint("productos_stock_check", "productos", "stock >= 0")


def downgrade() -> None:
    op.drop_constraint("productos_stock_check", "productos", type_="check")
