from __future__ import annotations
from datetime import date
from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    BooleanField,
    FloatField,
    TextAreaField,
    DateField,
    SelectField,
    SubmitField,
)
from wtforms.validators import DataRequired, Email, Optional, Length
from flask_wtf.file import FileAllowed, FileRequired, MultipleFileField


class LoginForm(FlaskForm):
    username_or_email = StringField("Usuario o Email", validators=[DataRequired(), Length(max=120)])
    password = PasswordField("Contraseña", validators=[DataRequired()])
    remember = BooleanField("Recordarme")
    submit = SubmitField("Ingresar")


class PersonForm(FlaskForm):
    first_name = StringField("Nombres", validators=[DataRequired(), Length(max=100)])
    last_name = StringField("Apellidos", validators=[DataRequired(), Length(max=100)])
    national_id = StringField("Cédula", validators=[DataRequired(), Length(max=50)])
    phone = StringField("Número Telefónico", validators=[Optional(), Length(max=50)])

    height_cm = FloatField("Estatura (cm)", validators=[Optional()])
    weight_kg = FloatField("Peso (kg)", validators=[Optional()])
    blood_type = StringField("Tipo de sangre", validators=[Optional(), Length(max=10)])
    allergies = TextAreaField("Alergias", validators=[Optional()])
    medical_condition = TextAreaField("Condición médica", validators=[Optional()])

    guardian_full_name = StringField("Nombre y apellido del representante", validators=[Optional(), Length(max=200)])
    guardian_phone = StringField("Número telefónico del representante", validators=[Optional(), Length(max=50)])

    join_date = DateField("Día en que ingresó a los scouts", validators=[Optional()])
    progress = TextAreaField("Adelanto", validators=[Optional()])

    submit = SubmitField("Guardar")


class EventForm(FlaskForm):
    category = SelectField(
        "Tipo de evento",
        choices=[
            ("campamento", "Campamento"),
            ("salida", "Salida"),
            ("insignia", "Insignia"),
            ("otro", "Otro"),
        ],
        validators=[DataRequired()],
    )
    title = StringField("Título", validators=[DataRequired(), Length(max=200)])
    date = DateField("Fecha", validators=[DataRequired()])
    description = TextAreaField("Descripción", validators=[Optional()])
    submit = SubmitField("Guardar evento")


class MediaUploadForm(FlaskForm):
    files = MultipleFileField(
        "Archivos",
        validators=[
            FileRequired(),
            FileAllowed(["jpg", "jpeg", "png", "gif", "mp4", "mov", "avi", "webm"], "Imágenes o videos válidos"),
        ],
    )
    submit = SubmitField("Subir archivos")


class UserCreateForm(FlaskForm):
    username = StringField("Usuario", validators=[DataRequired(), Length(max=80)])
    email = StringField("Email", validators=[Optional(), Email(), Length(max=120)])
    password = PasswordField("Contraseña", validators=[DataRequired()])
    is_admin = BooleanField("Es administrador")
    submit = SubmitField("Crear usuario")
