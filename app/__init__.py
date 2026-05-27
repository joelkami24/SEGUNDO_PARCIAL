import os
from flask import Flask, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    
    # Configuracion de la base de datos SQLite en la carpeta: instance
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///techbol.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'techbol_secret_key_12345'
    
    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)
    
    # Importamos Blueprints implementados
    from app.clientes.routes import bp_clientes
    from app.productos.routes import bp_productos
    from app.pedidos.routes import bp_pedidos
    
    # Registramos Blueprints en sus rutas
    app.register_blueprint(bp_clientes, url_prefix='/clientes')
    app.register_blueprint(bp_productos, url_prefix='/productos')
    app.register_blueprint(bp_pedidos, url_prefix='/pedidos')
    
    # Ruta principal para el Dashboard
    @app.route('/')
    def index():
        from app.models import Cliente, Producto, Pedido
        # Datos para el dashboard de TechBol
        try:
            total_clientes = Cliente.query.count()
            total_productos = Producto.query.count()
            total_pedidos = Pedido.query.count()
            ingresos_totales = sum(pedido.monto for pedido in Pedido.query.all())
        except Exception:
            total_clientes = 0
            total_productos = 0
            total_pedidos = 0
            ingresos_totales = 0.0
            
        return render_template('index.html', 
                               total_clientes=total_clientes, 
                               total_productos=total_productos, 
                               total_pedidos=total_pedidos,
                               ingresos_totales=ingresos_totales)
        
    return app
