from flask import Response, request

from models.user_model import *
from api_views.users import error_message_helper, token_validator
from app import vuln

def populate_db():
    # A fresh database has no users to authenticate against, so allow the
    # documented bootstrap initialization only while no users exist. Once
    # populated, only an authenticated admin may reset the database.
    db.create_all()
    if User.query.first() is not None:
        resp = token_validator(request.headers.get('Authorization'))
        if "error" in resp:
            return Response(error_message_helper(resp), 401, mimetype='application/json')
        user = User.query.filter_by(username=resp.get('sub')).first()
        if not user:
            return Response(error_message_helper("Invalid token. Please log in again."), 401,
                            mimetype='application/json')
        if not user.admin:
            return Response(error_message_helper("Only Admins may populate the database!"), 401,
                            mimetype='application/json')
    db.drop_all()
    db.create_all()
    User.init_db_users()
    response_text = '{ "message": "Database populated." }'
    response = Response(response_text, 200, mimetype='application/json')
    return response

def basic():
    response_text = '{ "message": "VAmPI the Vulnerable API", "help": "VAmPI is a vulnerable on purpose API. It was ' \
                    'created in order to evaluate the efficiency of third party tools in identifying vulnerabilities ' \
                    'in APIs but it can also be used in learning/teaching purposes.", "vulnerable":' + "{}".format(vuln) + "}"
    response = Response(response_text, 200, mimetype='application/json')
    return response
