import pytest
from src.tests.conftest import assert_response_success
from aim.data_sources import DataSource


@pytest.mark.asyncio
@pytest.mark.agency
async def test_find_agency_by_city(chatbot_service, metrics, retriever_factory):
    """Test finding agency information by city."""
    user_query = "Is there an agency location in Michigan?"

    response = chatbot_service.ask_chatbot(params={"q": user_query})
    assert_response_success(response)
    chatbot_response = response.data["response"]

    retriever = retriever_factory()

    metrics.similarity_score(assertion_id="agency_new_york", candidate=chatbot_response)

    metrics.criteria_check(
        content=chatbot_response,
        criteria=[
            "The response addresses agency presence in Michigan",
            "The response mentions agency information",
        ],
    )

    await metrics.claim_check(
        content=chatbot_response,
        retriever_request=retriever,
        data_source=DataSource.RETRIEVER,
        query=user_query,
    )
