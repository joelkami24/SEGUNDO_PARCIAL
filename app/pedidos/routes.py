from flask import Blueprint, render_template, redirect, url_for, request, flash
from app import db
from app.models import Pedido, Cliente, Producto
from datetime import datetime

bp_pedidos = Blueprint('pedidos', __name__)

# Funcion INDEX
@bp_pedidos.route('/')
def index():
    pedidos = Pedido.query.all()
    return render_template('pedidos/index.html', pedidos=pedidos)

# CRUD: CREAR
@bp_pedidos.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    clientes = Cliente.query.all()
    productos = Producto.query.all()
    
    if request.method == 'POST':
        cliente_id = request.form.get('cliente_id')
        producto_id = request.form.get('producto_id')
        monto_str = request.form.get('monto')
        fecha_str = request.form.get('fecha')
        
        if not cliente_id or not producto_id or not monto_str:
            flash('Todos los campos obligatorios deben llenarse.', 'danger')
            return redirect(url_for('pedidos.nuevo'))
            
        try:
            monto = float(monto_str)
        except ValueError:
            flash('El monto debe ser un valor numérico.', 'danger')
            return redirect(url_for('pedidos.nuevo'))
            
        # Validar stock del producto
        producto = Producto.query.get(producto_id)
        if not producto:
            flash('Producto no encontrado.', 'danger')
            return redirect(url_for('pedidos.nuevo'))
            
        if producto.stock <= 0:
            flash(f'El producto {producto.nombre} no tiene stock disponible.', 'warning')
            
        # Parse fecha
        fecha = datetime.utcnow()
        if fecha_str:
            try:
                fecha = datetime.strptime(fecha_str, '%Y-%m-%dT%H:%M')
            except ValueError:
                fecha = datetime.utcnow()
                
        nuevo_pedido = Pedido(
            cliente_id=cliente_id,
            producto_id=producto_id,
            monto=monto,
            fecha=fecha
        )
        
        # Descontar stock 
        if producto.stock > 0:
            producto.stock -= 1
            
        db.session.add(nuevo_pedido)
        db.session.commit()
        flash('Pedido registrado exitosamente.', 'success')
        return redirect(url_for('pedidos.index'))
        
    return render_template('pedidos/form.html', pedido=None, clientes=clientes, productos=productos, datetime_now=datetime.now().strftime('%Y-%m-%dT%H:%M'))

# CRUD: EDITAR
@bp_pedidos.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    pedido = Pedido.query.get_or_404(id)
    clientes = Cliente.query.all()
    productos = Producto.query.all()
    
    if request.method == 'POST':
        cliente_id = request.form.get('cliente_id')
        producto_id = request.form.get('producto_id')
        monto_str = request.form.get('monto')
        fecha_str = request.form.get('fecha')
        
        if not cliente_id or not producto_id or not monto_str:
            flash('Todos los campos obligatorios deben llenarse.', 'danger')
            return redirect(url_for('pedidos.editar', id=id))
            
        try:
            monto = float(monto_str)
        except ValueError:
            flash('El monto debe ser un valor numerico.', 'danger')
            return redirect(url_for('pedidos.editar', id=id))
            
        # Manejar cambio de producto y stock si es necesario
        old_producto = Producto.query.get(pedido.producto_id)
        new_producto = Producto.query.get(producto_id)
        if old_producto and new_producto and old_producto.id != new_producto.id:
            # Devolver stock a antiguo
            old_producto.stock += 1
            # Descontar de nuevo
            if new_producto.stock > 0:
                new_producto.stock -= 1
                
        pedido.cliente_id = cliente_id
        pedido.producto_id = producto_id
        pedido.monto = monto
        
        if fecha_str:
            try:
                pedido.fecha = datetime.strptime(fecha_str, '%Y-%m-%dT%H:%M')
            except ValueError:
                pass
                
        db.session.commit()
        flash('Pedido actualizado exitosamente.', 'success')
        return redirect(url_for('pedidos.index'))
        
    fecha_formatted = pedido.fecha.strftime('%Y-%m-%dT%H:%M')
    return render_template('pedidos/form.html', pedido=pedido, clientes=clientes, productos=productos, datetime_now=fecha_formatted)

# CRUD. ELIMINAR
@bp_pedidos.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    pedido = Pedido.query.get_or_404(id)
    # Devolver stock
    producto = Producto.query.get(pedido.producto_id)
    if producto:
        producto.stock += 1
        
    db.session.delete(pedido)
    db.session.commit()
    flash('Pedido eliminado exitosamente.', 'success')
    return redirect(url_for('pedidos.index'))
