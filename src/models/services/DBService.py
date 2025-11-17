from src.base.ServiceBase import ServiceBase
from src.models.responses.Response import Response
from src.models.responses.DB import DBResult


class DBService(ServiceBase):
    def __init__(self):
        super().__init__("api/v1/search")

    def search(
        self, query: str, params: dict = None, config: dict = None
    ) -> Response[DBResult]:
        """Search the vector database and return documents."""
        config = config or self.default_config
        search_params = {"q": query}
        if params:
            search_params.update(params)
        config["params"] = search_params
        return self.get(self.url, config)
