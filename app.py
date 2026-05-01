from flask import Flask
from config import Config
from routes.home import home_bp
from routes.voter import voter_bp
from routes.admin import admin_bp
from routes.chatbot import chatbot_bp
from routes.transparency import transparency_bp

app = Flask(__name__)
app.config.from_object(Config)

app.register_blueprint(home_bp)
app.register_blueprint(voter_bp, url_prefix='/voter')
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(chatbot_bp, url_prefix='/chatbot')
app.register_blueprint(transparency_bp, url_prefix='/transparency')

if __name__ == '__main__':
    app.run(debug=True)
