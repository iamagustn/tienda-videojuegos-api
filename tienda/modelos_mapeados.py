from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import create_engine, String, CheckConstraint, Text, ForeignKey
from tienda.configuracion import db_user, db_password, db_port, db_host, db_name

# Creamos el engine que contendrá nuestra conexión a PostgreSQL
engine = create_engine(f"postgresql+psycopg://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}", echo=False)

class Base(DeclarativeBase):
    pass

class Producto(Base):
    __tablename__ = "productos"
    __table_args__= (CheckConstraint("precio_centavos > 0"), CheckConstraint("stock >= 0"))
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(Text, unique=True)
    precio_centavos: Mapped[int]
    categoria: Mapped[str | None] = mapped_column(Text)
    stock: Mapped[int] = mapped_column(server_default="0")

    def __repr__(self):
        return f"Producto {self.id}: {self.nombre}, {self.precio_centavos / 100.0} Pesos"

class Usuario(Base):
    __tablename__ = "usuarios"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str]
    apellidos: Mapped[str]
    correo: Mapped[str] = mapped_column(unique=True)
    contrasena_hashed: Mapped[str] = mapped_column(String(255))

class Venta(Base):
    __tablename__ = "ventas"
    __table_args__= (CheckConstraint("cantidad > 0"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    producto_id: Mapped[int] = mapped_column(ForeignKey("productos.id"))
    cantidad: Mapped[int]
