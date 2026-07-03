from ..persistence.entities.ClientInput import ClientInput
from ..business.models.ClientInput import ClientInput as mdClientInput


class Mappers:

    def map_client_input(ClientInput: ClientInput):
        model_client = mdClientInput(ClientInput)
        model_client.client_input_id = ClientInput.client_input_id
        model_client.name = ClientInput.name
        model_client.description = ClientInput.description
        model_client.error_msg = ClientInput.error_msg
        model_client.scope = ClientInput.scope
        model_client.start = ClientInput.start
        model_client.frequency = ClientInput.frequency
        model_client.most_recent = ClientInput.most_recent
        model_client.urgency = ClientInput.urgency
        model_client.is_active = ClientInput.is_active

        return model_client
