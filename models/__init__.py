from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin


db = SQLAlchemy()

from .user import User
from .category import Category
from .clothing import Clothing
from .outfit import Outfit, OutfitItem
from .favorites import Favorite
