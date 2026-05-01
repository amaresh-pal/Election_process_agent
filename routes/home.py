from flask import Blueprint, render_template
from utils.file_handler import read_schedule

home_bp = Blueprint('home', __name__)

@home_bp.route('/')
def index():
    schedule = read_schedule()
    return render_template('index.html', schedule=schedule)
