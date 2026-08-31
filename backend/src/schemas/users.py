from sqlalchemy.orm import Mapped, mapped_column

from backend.src.database import Base


class Users(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(unique=True, index=True, nullable=False)
    password: Mapped[str]
    username: Mapped[str] = mapped_column(index=True, nullable=False)