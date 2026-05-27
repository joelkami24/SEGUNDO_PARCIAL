from datetime import datetime
from app import db

# Creamos la tabla: Cliente
class Cliente(db.Model):
    __tablename__ = 'clientes'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20), nullable=True)
    
    # Relacion: Un Cliente puede tener muchos Pedidos
    pedidos = db.relationship('Pedido', back_populates='cliente', cascade='all, delete-orphan')

    def __repr__(self):
        return f"<Cliente {self.nombre}>"

# Creamos la tabla: Producto
class Producto(db.Model):
    __tablename__ = 'productos'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False, default=0)
    
    # Relacion: Un Producto puede estar en muchos Pedidos
    pedidos = db.relationship('Pedido', back_populates='producto', cascade='all, delete-orphan')

    def __repr__(self):
        return f"<Producto {self.nombre}>"

# Creamos la tabla: Pdido
class Pedido(db.Model):
    __tablename__ = 'pedidos'
    
    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    monto = db.Column(db.Float, nullable=False)
    
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id', ondelete='CASCADE'), nullable=False)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id', ondelete='CASCADE'), nullable=False)
    
    # Relaciones: Cada pedido pertenece a un Cliente y a un Producto
    cliente = db.relationship('Cliente', back_populates='pedidos')
    producto = db.relationship('Producto', back_populates='pedidos')

    def __repr__(self):
        return f"<Pedido ID {self.id} - Monto {self.monto}>"
