from flask import Blueprint, render_template, redirect, url_for, request, flash
from app import db
from app.models import Cliente

bp_clientes = Blueprint('clientes', __name__)

# Funcion INDEX
@bp_clientes.route('/')
def index():
    clientes = Cliente.query.all()
    return render_template('clientes/index.html', clientes=clientes)

# CRUD: CREAR
@bp_clientes.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        telefono = request.form.get('telefono')
        
        if not nombre:
            flash('El nombre del cliente es obligatorio.', 'danger')
            return redirect(url_for('clientes.nuevo'))
            
        nuevo_cliente = Cliente(nombre=nombre, telefono=telefono)
        db.session.add(nuevo_cliente)
        db.session.commit()
        flash('Cliente registrado exitosamente.', 'success')
        return redirect(url_for('clientes.index'))
        
    return render_template('clientes/form.html', cliente=None)

# CRUD: EDITAR
@bp_clientes.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    cliente = Cliente.query.get_or_404(id)
    
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        telefono = request.form.get('telefono')
        
        if not nombre:
            flash('El nombre del cliente es obligatorio.', 'danger')
            return redirect(url_for('clientes.editar', id=id))
            
        cliente.nombre = nombre
        cliente.telefono = telefono
        db.session.commit()
        flash('Cliente actualizado exitosamente.', 'success')
        return redirect(url_for('clientes.index'))
        
    return render_template('clientes/form.html', cliente=cliente)

# CRUD: ELIMINAR
@bp_clientes.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    cliente = Cliente.query.get_or_404(id)
    db.session.delete(cliente)
    db.session.commit()
    flash('Cliente eliminado exitosamente.', 'success')
    return redirect(url_for('clientes.index'))
