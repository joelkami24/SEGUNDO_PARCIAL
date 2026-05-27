from flask import Blueprint, render_template, redirect, url_for, request, flash
from app import db
from app.models import Producto

bp_productos = Blueprint('productos', __name__)

# Funcion: INDEX
@bp_productos.route('/')
def index():
    productos = Producto.query.all()
    return render_template('productos/index.html', productos=productos)

# CRUD: CREAR
@bp_productos.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        precio_str = request.form.get('precio')
        stock_str = request.form.get('stock')
        
        if not nombre or not precio_str or not stock_str:
            flash('Todos los campos son obligatorios.', 'danger')
            return redirect(url_for('productos.nuevo'))
            
        try:
            precio = float(precio_str)
            stock = int(stock_str)
        except ValueError:
            flash('Precio debe ser número y stock debe ser entero.', 'danger')
            return redirect(url_for('productos.nuevo'))
            
        nuevo_producto = Producto(nombre=nombre, precio=precio, stock=stock)
        db.session.add(nuevo_producto)
        db.session.commit()
        flash('Producto registrado exitosamente.', 'success')
        return redirect(url_for('productos.index'))
        
    return render_template('productos/form.html', producto=None)

# CRUD: EDITAR
@bp_productos.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    producto = Producto.query.get_or_404(id)
    
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        precio_str = request.form.get('precio')
        stock_str = request.form.get('stock')
        
        if not nombre or not precio_str or not stock_str:
            flash('Todos los campos son obligatorios.', 'danger')
            return redirect(url_for('productos.editar', id=id))
            
        try:
            precio = float(precio_str)
            stock = int(stock_str)
        except ValueError:
            flash('Precio debe ser numero y stock debe ser entero.', 'danger')
            return redirect(url_for('productos.editar', id=id))
            
        producto.nombre = nombre
        producto.precio = precio
        producto.stock = stock
        db.session.commit()
        flash('Producto actualizado exitosamente.', 'success')
        return redirect(url_for('productos.index'))
        
    return render_template('productos/form.html', producto=producto)

# CRUD: ELIMINAR
@bp_productos.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    flash('Producto eliminado exitosamente.', 'success')
    return redirect(url_for('productos.index'))
