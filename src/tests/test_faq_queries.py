import pytest
from src.tests.conftest import assert_response_success
from aim.data_sources import DataSource


@pytest.mark.asyncio
@pytest.mark.faq
async def test_buying_process(chatbot_service, metrics, retriever_factory):
    """Test asking about the property buying process."""
    user_query = "How do I buy a property through your agency?"

    response = chatbot_service.ask_chatbot(params={"q": user_query})
    assert_response_success(response)
    chatbot_response = response.data["response"]

    retriever = retriever_factory()

    metrics.similarity_score(
        assertion_id="faq_buying_process", candidate=chatbot_response
    )

    metrics.criteria_check(
        content=chatbot_response,
        criteria=[
            "The response explains the buying process",
            "The response is comprehensive about necessary steps",
            "The response is helpful for prospective buyers",
        ],
    )

    await metrics.claim_check(
        content=chatbot_response,
        retriever_request=retriever,
        data_source=DataSource.RETRIEVER,
        query=user_query,
    )
