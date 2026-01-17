from flask import render_template, request, redirect, flash
from forms import PostForm, RegisterForm, LoginForm, CommentForm
from ext import app, db
from models import User, Post, Comment
from flask_login import login_user, logout_user, login_required, current_user


@app.route("/")
def home():
    return render_template("about.html")


@app.route("/homefeed")
def homefeed():
    posts = Post.query.all()
    if current_user.is_authenticated == False:
        role = None
    elif current_user.is_authenticated == True:
        role = current_user.role
    return render_template("homefeed.html", posts=posts, role=role)

@app.route("/comment_post/<int:post_id>", methods=["GET", "POST"])
def comment(post_id):
    post = Post.query.get(post_id)
    form = CommentForm()
    comments = Comment.query.all()
    if request.method == "POST":
        if current_user.is_authenticated == False:
            flash("you have to login to comment")
        else:
            new_comment = Comment(
                comment=form.comment.data,
            )
            db.session.add(new_comment)
            db.session.commit()
            flash("successfully commented!")
    return render_template("post.html", post=post, form=form, comments=comments)


@app.route("/delete_post/<int:post_id>")
def delete_post(post_id):
    post = Post.query.get(post_id)
    db.session.delete(post)
    db.session.commit()
    return redirect("/homefeed")


@app.route("/add_post", methods=["GET", "POST"])
def add_post():
    form = PostForm()
    if request.method == "POST":
        if current_user.is_authenticated == False:
            flash("you have to login to post")
        else:
            new_post = Post(
                title=form.title.data,
                text=form.text_input.data
            )
            db.session.add(new_post)
            db.session.commit()
            flash("successfully posted!")
            return redirect("/homefeed")
    return render_template("add_post.html", form=form)


@app.route("/livechat")
@login_required
def livechat():
    return render_template("livechat.html")


@app.route("/profile/<int:profile_id>")
def profile(profile_id):
    user = User.query.get(profile_id)
    return render_template("profile.html", user=user)


@app.route("/logout")
def logout():
    logout_user()
    return redirect("/")


@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if request.method == "POST":
        new_user = User(
            username_input=form.username_input.data,
            password_input=form.password_input.data
        )
        db.session.add(new_user)
        db.session.commit()
        flash("successfully registered. don't forget to login.")
    return render_template("register.html", form=form)


@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if request.method == "POST":
        user = User.query.filter(User.username == form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            flash("successfully logged in")
            return redirect("/homefeed")
    return render_template("login.html", form=form)
