from base.config.mysqlconection import connectToMySQL
from flask import flash
from datetime import datetime

class Asesoria:
    def __init__(self, data):
        self.id = data.get('id')
        self.titulo = data.get('titulo')
        self.descripcion = data.get('descripcion')
        self.duracion = data.get('duracion')
        self.fecha = data.get('fecha')
        self.notas = data.get('notas')
        self.tutor_id = data.get('tutor_id')
        self.creador_id = data.get('creador_id')
        self.created_at = data.get('created_at')
        self.updated_at = data.get('updated_at')

    @classmethod
    def guardar(cls, form):
        query = ("INSERT INTO asesorias (titulo, descripcion, duracion, fecha, notas, tutor_id, creador_id, created_at, updated_at) "
                 "VALUES (%(titulo)s, %(descripcion)s, %(duracion)s, %(fecha)s, %(notas)s, %(tutor_id)s, %(creador_id)s, NOW(), NOW());")
        return connectToMySQL('esquema_t').query_db(query, form)

    @staticmethod
    def validar(form):
        is_valid = True
        # Campos no vacíos
        if not form.get('titulo') or not form.get('descripcion'):
            flash('Todos los campos deben ser completados', 'asesoria')
            is_valid = False

        # duracion entre 1 y 8
        try:
            dur = int(form.get('duracion'))
            if dur < 1 or dur > 8:
                flash('Duración debe ser un número entre 1 y 8', 'asesoria')
                is_valid = False
        except (TypeError, ValueError):
            flash('Duración inválida', 'asesoria')
            is_valid = False

        # notas max 50 chars
        notas = form.get('notas') or ''
        if len(notas) > 50:
            flash('Notas no puede tener más de 50 caracteres', 'asesoria')
            is_valid = False

        # fecha no en el pasado
        fecha_str = form.get('fecha')
        if fecha_str:
            try:
                fecha = datetime.strptime(fecha_str, '%Y-%m-%d')
                hoy = datetime.now()
                if fecha.date() < hoy.date():
                    flash('La fecha no puede estar en el pasado', 'asesoria')
                    is_valid = False
            except ValueError:
                flash('Formato de fecha inválido', 'asesoria')
                is_valid = False

        return is_valid

    @classmethod
    def obtener_todos_vigentes(cls):
        # No mostrar asesorías con fecha pasada
        query = "SELECT * FROM asesorias WHERE fecha >= CURDATE() ORDER BY fecha ASC;"
        results = connectToMySQL('esquema_t').query_db(query)
        asesorias = []
        if results:
            for r in results:
                asesorias.append(cls(r))
        return asesorias

    @classmethod
    def obtener_por_id(cls, id):
        query = "SELECT * FROM asesorias WHERE id = %(id)s"
        data = {'id': id['id'] if isinstance(id, dict) else id}
        results = connectToMySQL('esquema_t').query_db(query, data)
        if results:
            return cls(results[0])
        return None

    @classmethod
    def actualizar(cls, form):
        query = ("UPDATE asesorias SET titulo=%(titulo)s, descripcion=%(descripcion)s, duracion=%(duracion)s, "
                 "fecha=%(fecha)s, notas=%(notas)s, tutor_id=%(tutor_id)s, updated_at=NOW() WHERE id=%(id)s")
        return connectToMySQL('esquema_t').query_db(query, form)

    @classmethod
    def borrar(cls, data):
        query = "DELETE FROM asesorias WHERE id = %(id)s"
        return connectToMySQL('esquema_t').query_db(query, data)

    @classmethod
    def obtener_tutores_posibles(cls, usuario_actual_id):
        # Devuelve todos los usuarios excepto el usuario actual
        query = "SELECT id, nombre, apellido, email FROM usuarios WHERE id != %(id)s;"
        results = connectToMySQL('esquema_t').query_db(query, {'id': usuario_actual_id})
        return results or []

    @classmethod
    def cambiar_tutor(cls, data):
        query = "UPDATE asesorias SET tutor_id = %(tutor_id)s, updated_at = NOW() WHERE id = %(id)s"
        return connectToMySQL('esquema_t').query_db(query, data)
