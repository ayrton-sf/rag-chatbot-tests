import pytest
from src.tests.conftest import assert_response_success
from aim.data_sources import DataSource


@pytest.mark.asyncio
@pytest.mark.conversation
async def test_property_refinement_conversation(
    chatbot_service, metrics, retriever_factory
):
    """Test refining property search through follow-up questions."""

    retriever = retriever_factory()

    query1 = "Show me properties in Boston"
    response1 = chatbot_service.ask_chatbot(params={"q": query1})
    assert_response_success(response1)

    metrics.similarity_score(
        assertion_id="conversation_boston_initial", candidate=response1.data["response"]
    )

    metrics.criteria_check(
        content=response1.data["response"],
        criteria=[
            "The response mentions Boston properties",
            "The response provides property information",
        ],
    )

    query2 = "I need a 3 bedroom in central Boston"
    response2 = chatbot_service.ask_chatbot(params={"q": query2})
    assert_response_success(response2)

    metrics.similarity_score(
        assertion_id="conversation_boston_refined", candidate=response2.data["response"]
    )

    metrics.criteria_check(
        content=response2.data["response"],
        criteria=[
            "The response should indicate no 3 bedroom apartments are available on central Boston",
        ],
    )

    await metrics.claim_check(
        content=response2.data["response"],
        retriever_request=retriever,
        data_source=DataSource.RETRIEVER,
        query=f"{query1} {query2}",
    )
