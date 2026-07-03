from datetime import datetime, date
from ...persistence.enums.Frequency import Frequency
from ...persistence.enums.Urgency import Urgency
from ...business.interfaces.IClientInputRepository import IClientInputRepository
from ..interfaces.ITicketProcessor import ITicketProcessor
from http.server import BaseHTTPRequestHandler
import json


def validate_client(client):

    required_attr = {
        "client_input_id": int,
        "name": str,
        "description": str,
        "error_msg": str,
        "scope": str,
        "start": date,
        "frequency": Frequency,
        "most_recent": date,
        "urgency": Urgency,
        "is_active": bool,
    }

    for attribute, expected_type in required_attr.items():

        if not hasattr(client, attribute):
            return False

        value = getattr(client, attribute)

        if not isinstance(value, expected_type):
            return False

    return True


class AddUserController(BaseHTTPRequestHandler):

    def __init__(
        self,
        processor: ITicketProcessor,
        repository: IClientInputRepository,
        *args,
        **kwargs
    ):
        self.processor = processor
        self.repository = repository

        super().__init__(*args, **kwargs)

    def do_POST(self):
        if self.path == "/add-user":

            content_length = int(self.headers.get("Content-Length", 0))
            request_body = self.rfile.read(content_length)

            client = json.loads(request_body)

            is_valid = validate_client(client)

            if is_valid:

                response_data = {"message": "client recieved", "client": client}

                response_body = json.dumps(response_data).encode("utf-8")

                self.send_response(201)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(response_body)))
                self.end_headers()

                self.wfile.write(response_body)

            else:
                self.send_json_response(400, {"error": "Invalid client data"})
                return

    def do_GET(self):
        if self.path == "/query-users":

            response_text = self.repository.query()

            response_body = json.dumps(
                response_text,
                default=lambda obj: (
                    obj.isoformat() if isinstance(obj, (date, datetime)) else TypeError
                ),
            ).encode("utf-8")

            self.send_response(200)

            self.send_header("Content-Type", "application/json")
            self.end_headers()

            self.wfile.write(response_body)
