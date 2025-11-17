"""Tests for property search functionality."""

import pytest
from src.tests.conftest import assert_response_success
from aim.data_sources import DataSource


@pytest.mark.asyncio
@pytest.mark.property
async def test_search_apartments_by_city(
    chatbot_service, db_service, metrics, retriever_factory
):
    """Test searching for apartments in a specific city (Seattle)."""
    user_query = "Show me apartments in Seattle"

    response = chatbot_service.ask_chatbot(params={"q": user_query})
    assert_response_success(response)
    chatbot_response = response.data["response"]

    retriever = retriever_factory()

    metrics.similarity_score(
        assertion_id="apartments_seattle", candidate=chatbot_response
    )

    metrics.criteria_check(
        content=chatbot_response,
        criteria=[
            "The response mentions Seattle or addresses in Seattle",
            "The response only includes apartments, not houses or townhouses",
        ],
    )

    await metrics.claim_check(
        content=chatbot_response,
        retriever_request=retriever,
        data_source=DataSource.RETRIEVER,
        query=user_query,
    )
