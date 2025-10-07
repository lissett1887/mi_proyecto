from flask import Blueprint, render_template, request, redirect, session, flash, url_for, g
from base.models.asesoria import Asesoria
from base.models.usuario import Usuario

bp = Blueprint('asesorias', __name__, url_prefix='/asesorias')


@bp.route('/')
def index():
    # Mostrar solo asesorías vigentes
    asesorias = Asesoria.obtener_todos_vigentes()
    return render_template('asesorias/index.html', asesorias=asesorias)


@bp.route('/nueva')
def nueva():
    if 'usuario_id' not in session:
        return redirect('/')
    # obtener tutores posibles (todos excepto el usuario en sesión)
    tutores = Asesoria.obtener_tutores_posibles(session['usuario_id'])
    return render_template('asesorias/nueva.html', tutores=tutores)


@bp.route('/crear', methods=['POST'])
def crear():
    if 'usuario_id' not in session:
        return redirect('/')
    form = request.form.to_dict()
    form['creador_id'] = session['usuario_id']
    if not Asesoria.validar(form):
        return redirect(url_for('asesorias.nueva'))
    Asesoria.guardar(form)
    flash('Asesoría creada', 'success')
    return redirect(url_for('asesorias.index'))


@bp.route('/<int:id>')
def ver(id):
    asesoria = Asesoria.obtener_por_id(id)
    if not asesoria:
        flash('Asesoría no encontrada', 'warning')
        return redirect(url_for('asesorias.index'))
    # listar tutores posibles para cambiar (excepto creador)
    tutores = Asesoria.obtener_tutores_posibles(asesoria.creador_id)
    return render_template('asesorias/ver.html', asesoria=asesoria, tutores=tutores)


@bp.route('/<int:id>/editar')
def editar(id):
    if 'usuario_id' not in session:
        return redirect('/')
    asesoria = Asesoria.obtener_por_id(id)
    if not asesoria:
        flash('Asesoría no encontrada', 'warning')
        return redirect(url_for('asesorias.index'))
    # solo el creador puede editar
    if asesoria.creador_id != session['usuario_id']:
        flash('No tienes permisos para editar esta asesoría', 'warning')
        return redirect(url_for('asesorias.index'))
    tutores = Asesoria.obtener_tutores_posibles(session['usuario_id'])
    return render_template('asesorias/editar.html', asesoria=asesoria, tutores=tutores)


@bp.route('/<int:id>/actualizar', methods=['POST'])
def actualizar(id):
    if 'usuario_id' not in session:
        return redirect('/')
    asesoria = Asesoria.obtener_por_id(id)
    if not asesoria:
        flash('Asesoría no encontrada', 'warning')
        return redirect(url_for('asesorias.index'))
    if asesoria.creador_id != session['usuario_id']:
        flash('No tienes permisos para editar esta asesoría', 'warning')
        return redirect(url_for('asesorias.index'))
    form = request.form.to_dict()
    form['id'] = id
    if not Asesoria.validar(form):
        return redirect(url_for('asesorias.editar', id=id))
    Asesoria.actualizar(form)
    flash('Asesoría actualizada', 'success')
    return redirect(url_for('asesorias.ver', id=id))


@bp.route('/<int:id>/borrar')
def borrar(id):
    if 'usuario_id' not in session:
        return redirect('/')
    asesoria = Asesoria.obtener_por_id(id)
    if not asesoria:
        flash('Asesoría no encontrada', 'warning')
        return redirect(url_for('asesorias.index'))
    if asesoria.creador_id != session['usuario_id']:
        flash('No tienes permisos para borrar esta asesoría', 'warning')
        return redirect(url_for('asesorias.index'))
    Asesoria.borrar({'id': id})
    flash('Asesoría eliminada', 'success')
    return redirect(url_for('asesorias.index'))


@bp.route('/<int:id>/cambiar_tutor', methods=['POST'])
def cambiar_tutor(id):
    if 'usuario_id' not in session:
        return redirect('/')
    asesoria = Asesoria.obtener_por_id(id)
    if not asesoria:
        flash('Asesoría no encontrada', 'warning')
        return redirect(url_for('asesorias.index'))
    # cualquier usuario puede cambiar el tutor cuando está en la página de ver
    tutor_id = request.form.get('tutor_id')
    if tutor_id:
        Asesoria.cambiar_tutor({'id': id, 'tutor_id': tutor_id})
        flash('Tutor actualizado', 'success')
    return redirect(url_for('asesorias.ver', id=id))
