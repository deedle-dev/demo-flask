"""The form a reader writes a comment in, and the forms for writing
posts, ordering prints, finding posts and signing up, with the checks
each runs on what it is sent."""
from flask_wtf import FlaskForm
from wtforms import DecimalField, IntegerField, PasswordField, SelectField, StringField, TextAreaField
from wtforms.validators import DataRequired, Email, EqualTo, InputRequired, Length, NumberRange, ValidationError

#: Words a title may not have, as they read as spam.
BANNED = {"casino", "viagra", "crypto giveaway"}


class CommentForm(FlaskForm):
    name = StringField("Name", validators=[Length(max=80)])
    body = TextAreaField("Comment", validators=[DataRequired(), Length(max=2000)])


class PostForm(FlaskForm):
    """A post's title, text, price and category, each checked on its
    own, and against the writer's other posts."""

    title = StringField("Title", validators=[InputRequired(), Length(min=5, max=200)])
    body = TextAreaField("Body", validators=[Length(max=20000)])
    price = DecimalField("Price", places=2, validators=[InputRequired(), NumberRange(min=0)])
    category = SelectField("Category", choices=[(1, "News"), (2, "Guides"), (3, "For sale")], coerce=int)

    def __init__(self, *args, author=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.author = author

    def validate_title(self, field):
        title = " ".join(field.data.split())
        if any(word in title.lower() for word in BANNED):
            raise ValidationError("That title reads as spam.")
        from blog.models import Post

        if self.author is not None and Post.query.filter_by(author_id=self.author.id, title=title).first():
            raise ValidationError("You already have a post with that title.")
        field.data = title

    def validate_price(self, field):
        if field.data and self.category.data != 3:
            raise ValidationError("Only a post for sale has a price.")


class OrderForm(FlaskForm):


    quantity = IntegerField("Extra copies", validators=[DataRequired(), NumberRange(min=0, max=50)])


class ExtraCopiesForm(FlaskForm):
    quantity = IntegerField("Extra copies", validators=[InputRequired(), NumberRange(min=0, max=50)])


class FilterForm(FlaskForm):


    # `author`'s choices are set in `writing.py`.
    category = SelectField("Category", choices=[(1, "News"), (2, "Guides"), (3, "For sale")])
    author = SelectField("Author")


class BrowseForm(FlaskForm):
    category = SelectField("Category", choices=[(1, "News"), (2, "Guides"), (3, "For sale")], coerce=int)
    author = SelectField("Author", coerce=int)


class SignupForm(FlaskForm):


    username = StringField("Name", validators=[InputRequired(), Length(min=3, max=40)])
    email = StringField("Email", validators=[InputRequired(), Email()])
    password = PasswordField("Password", validators=[InputRequired(), Length(min=12)])
    password_again = PasswordField("Again", validators=[EqualTo("password", message="The passwords are not the same.")])

    def validate_user_name(self, field):
        from blog.models import User

        if User.query.filter(User.name.ilike(field.data.strip())).first():
            raise ValidationError("That name is taken.")


class MemberSignupForm(SignupForm):
    def validate_username(self, field):
        from blog.models import User

        if User.query.filter(User.name.ilike(field.data.strip())).first():
            raise ValidationError("That name is taken.")
