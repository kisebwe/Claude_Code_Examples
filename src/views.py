from flask import abort, render_template

from models import contact_info, courses


def index():
    return render_template('index.html', courses=courses)


def course(course_id):
    try:
        index = int(course_id) - 1
    except ValueError:
        abort(404)
    if index < 0 or index >= len(courses):
        abort(404)
    return render_template('course.html', course=courses[index], course_id=course_id)


def contact():
    return render_template('contact.html', contact=contact_info)
