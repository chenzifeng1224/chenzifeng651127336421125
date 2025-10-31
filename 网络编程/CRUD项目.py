from flask import Flask, request
from flask_restful import Api,Resource,reqparse

app = Flask(__name__)
api = Api(app)

todos = []

class TodoList(Resource):
    def get(self):
        return {'todos': todos}
    
    def post(self):
        parser = reqparse.RequestParser()