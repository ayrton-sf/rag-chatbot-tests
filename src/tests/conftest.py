"""Shared test fixtures and utilities for the real estate chatbot test suite."""

import pytest
import os
from src.models.services.ChatbotService import ChatbotService
from src.models.services.DBService import DBService
from aim.metrics import Metrics
from aim.data_sources import DataSource


@pytest.fixture
def chatbot_service():
    """Provides a ChatbotService instance for making chatbot queries."""
    return ChatbotService()


@pytest.fixture
def db_service():
    """Provides a DBService instance for direct vector database searches."""
    return DBService()


@pytest.fixture
def metrics():
    """Provides a Metrics instance configured with environment variables."""
    return Metrics(
        reference_id="real_estate_chatbot",
        llm_model=os.getenv("LLM_MODEL"),
        llm_api_key=os.getenv("ANTHROPIC_API_KEY"),
        embed_api_key=os.getenv("VOYAGE_AI_API_KEY"),
        embed_model=os.getenv("EMBEDDINGS_MODEL"),
    )


@pytest.fixture
def retriever_factory(db_service):
    """
    Factory fixture that creates a retriever function for claim checking.

    Returns a function that creates async retrievers with the db_service instance.
    This allows tests to create their own retriever when needed.
    """

    def create_retriever():
        async def retriever(query: str) -> list[str]:
            response = db_service.search(query=query)

            if response.status != 200:
                raise Exception(f"Database search failed with status {response.status}")

            results = response.data["results"]
            return [doc["document"] for doc in results]

        return retriever

    return create_retriever


def assert_response_success(response):
    """Assert that a service response was successful."""
    assert response.status == 200, f"Expected status 200, got {response.status}"
    assert response.data is not None, "Response data should not be None"


def assert_response_contains_keywords(
    response_text: str, keywords: list[str], all_required: bool = False
):
    """
    Assert that response text contains specified keywords.

    Args:
        response_text: The text to check
        keywords: List of keywords to search for
        all_required: If True, all keywords must be present. If False, at least one must be present.
    """
    response_lower = response_text.lower()

    if all_required:
        missing = [kw for kw in keywords if kw.lower() not in response_lower]
        assert not missing, f"Response missing required keywords: {missing}"
    else:
        found = any(kw.lower() in response_lower for kw in keywords)
        assert found, f"Response should contain at least one of: {keywords}"


def assert_fast_response(response, max_ms: int = 5000):
    """Assert that response time is within acceptable limits."""
    assert (
        response.response_time <= max_ms
    ), f"Response took {response.response_time}ms, expected <= {max_ms}ms"
