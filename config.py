import os

class Config:
    SECRET_KEY = "DATABASE_URL"

    SQLALCHEMY_DATABASE_URI = "postgresql://notesdb_ma4e_user:NP0h1sSTR3qP01ylQZivhE6SzxAmumya@dpg-d7r69of7f7vs73cp33pg-a/notesdb_ma4e"
    SQLALCHEMY_TRACK_MODIFICATIONS = False