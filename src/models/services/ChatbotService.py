from src.base.ServiceBase import ServiceBase
from src.models.responses.Chatbot import ChatbotResponse
from src.models.responses.Response import Response


class ChatbotService(ServiceBase):
    def __init__(self):
        super().__init__("api/v1/query")

    def ask_chatbot(
        self, params: dict = None, config: dict = None
    ) -> Response[ChatbotResponse]:
        config = config or self.default_config
        if params:
            config["params"] = params

        return self.get(self.url, config)
