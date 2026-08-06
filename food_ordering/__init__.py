from .infrastructure.database import db
from .interfaces.routes import register_routes

__all__ = ["db", "register_routes"]
