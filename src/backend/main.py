import functools
from http.server import HTTPServer
from .presentation.controllers.AddUserController import AddUserController
from .persistence.repositories.ClientInputRepository import ClientInputRepository
from .business.services.TicketProcessor import TicketProcessor
import json

cir = ClientInputRepository()
tp = TicketProcessor(cir)

auc = functools.partial(AddUserController, tp, cir)
server = HTTPServer(("127.0.0.1", 8000), auc)

print("Server running at http://127.0.0.1:8000")
server.serve_forever()
