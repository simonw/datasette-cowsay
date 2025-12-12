import pytest
from datasette.app import Datasette


@pytest.mark.asyncio
async def test_cowsay_route_works_without_dependency():
    datasette = Datasette(memory=True)
    response = await datasette.client.get("/-/cowsay?text=hello")
    assert response.status_code == 200
    assert "<pre>" in response.text
