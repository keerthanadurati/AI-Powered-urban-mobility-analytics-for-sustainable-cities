from wtforms import Form, BooleanField, StringField, PasswordField, validators, TextAreaField, IntegerField, SelectField, FileField
from wtforms.validators import DataRequired, Regexp, EqualTo, Email, Length


# 🔐 Login Form
class LoginForm(Form):
    email = StringField("Email", validators=[
        Length(min=7, max=50),
        DataRequired(message="Please Fill This Field")
    ])

    password = PasswordField("Password", validators=[
        DataRequired(message="Please Fill This Field")
    ])


# 📝 Register Form (UPDATED PASSWORD RULE)
class RegisterForm(Form):
    
    name = StringField("ID", validators=[
        Length(min=3, max=25),
        DataRequired(message="Please Fill This Field")
    ])
    
    username = StringField("Username", validators=[
        Length(min=3, max=25),
        DataRequired(message="Please Fill This Field")
    ])
    
    email = StringField("Email", validators=[
        Email(message="Please enter a valid email address"),
        DataRequired(message="Please Fill This Field")
    ])
    
    password = PasswordField("Password", validators=[
        DataRequired(message="Please Fill This Field"),

        # 🔥 STRONG PASSWORD VALIDATION
        Regexp(
            r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$',
            message="Password must be 8+ chars with uppercase, lowercase, number & special character"
        ),

        EqualTo('confirm', message="Your Passwords Do Not Match")
    ])
    
    confirm = PasswordField("Confirm Password", validators=[
        DataRequired(message="Please Fill This Field")
    ])


# 👨‍💼 Admin Login
class AdminLoginForm(Form):
    username = StringField("UserName", validators=[
        Length(min=3, max=50),
        DataRequired(message="Please Fill This Field")
    ])

    password = PasswordField("Password", validators=[
        DataRequired(message="Please Fill This Field")
    ])


# 📱 Add Brand Form
class AddBrandForm(Form):
    myChoices = [
        ("Apple", "Apple"),
        ("OnePlus", "OnePlus"),
        ("Samsung", "Samsung"),
        ("Motorola", "Motorola"),
        ("Realme", "Realme"),
        ("Redmi", "Redmi")
    ]

    mobile_brand = SelectField('Brand', choices=myChoices,
        validators=[DataRequired(message="Please Choose this Field")])
    
    model_name = StringField("Model Name", validators=[
        Length(min=3, max=25),
        DataRequired(message="Please Fill This Field")
    ])

    front_c = StringField("Front Camera", validators=[
        Length(min=2, max=25),
        DataRequired(message="Please Fill This Field")
    ])

    rear_c = StringField("Rear Camera", validators=[
        Length(min=2, max=25),
        DataRequired(message="Please Fill This Field")
    ])

    hdd_choices = [
        ("16 GB","16 GB"), ("32 GB","32 GB"), ("64 GB","64 GB"),
        ("128 GB","128 GB"), ("512 GB","512 GB"), ("1 TB","1 TB")
    ]
    hdd = SelectField('HDD', choices=hdd_choices,
        validators=[DataRequired(message="Please Choose from this Field")])

    ram_choices = [
        ("2 GB","2 GB"), ("3 GB","3 GB"), ("4 GB","4 GB"),
        ("6 GB","6 GB"), ("8 GB","8 GB"), ("16 GB","16 GB"),
        ("32 GB","32 GB"), ("64 GB","64 GB")
    ]
    ram = SelectField('RAM', choices=ram_choices,
        validators=[DataRequired(message="Please Choose from this Field")])

    processor_choices = [
        ("A15 Bionic | Apple","A15 Bionic | Apple"),
        ("Dimensity 9000 | MediaTek","Dimensity 9000 | MediaTek"),
        ("Snapdragon 8 Gen 1 | Qualcomm","Snapdragon 8 Gen 1 | Qualcomm")
    ]
    processor = SelectField('Processor', choices=processor_choices,
        validators=[DataRequired(message="Please Choose from this Field")])

    front_image = FileField('Image1')
    rear_image = FileField('Image2')


# 🔑 Forgot Password Form (ADDED)
class ForgotPasswordForm(Form):
    email = StringField("Email", validators=[
        Email(message="Please enter a valid email"),
        DataRequired(message="Please Fill This Field")
    ])


# 🔒 Reset Password Form (ADDED)
class ResetPasswordForm(Form):
    password = PasswordField("New Password", validators=[
        DataRequired(message="Please Fill This Field"),

        Regexp(
            r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$',
            message="Password must be 8+ chars with uppercase, lowercase, number & special character"
        ),

        EqualTo('confirm', message="Passwords do not match")
    ])

    confirm = PasswordField("Confirm Password", validators=[
        DataRequired(message="Please Fill This Field")
    ])