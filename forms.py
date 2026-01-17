from flask_wtf import FlaskForm
from wtforms.fields import StringField
from wtforms.fields.simple import StringField, SubmitField, PasswordField
from wtforms.validators import DataRequired, length, equal_to


class PostForm(FlaskForm):
    title = StringField("Write title", validators=[DataRequired(), length(max=100)])
    text_input = StringField("Write post", validators=[DataRequired(), length(max=30000)])
    post_btn = SubmitField("Post")


class RegisterForm(FlaskForm):
    username_input = StringField("Write username", validators=[DataRequired(), length(min=1, max=20)])
    password_input = PasswordField("create password", validators=[DataRequired(), length(min=8, max=20)])
    register_btn = SubmitField("register")

class LoginForm(FlaskForm):
    username = StringField("Write username", validators=[DataRequired(), length(min=1, max=20)])
    password = PasswordField("enter password", validators=[DataRequired(), length(min=8, max=20)])
    login_btn = SubmitField("Login")

class CommentForm(FlaskForm):
    comment = StringField("comment", validators=[DataRequired(), length(max=30000)])
    post_btn = SubmitField("Comment")
