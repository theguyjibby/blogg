from flask import Flask
from extensions import db, login_manager

app = Flask(__name__)

db.init_app(app)

login_manager.init_app(app)


from blueprints.auth import auth_bp
from blueprints.blog import blog
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(blog, url_prefix='/blog')




app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bloggg.db'
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False








