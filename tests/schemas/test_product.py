from uuid import UUID

from pydantic import ValidationError
import pytest
from store.schemas.product import ProductIn


def test_schemas_return_success():
    data = {'name' : "Iphone 14 pro max", "quantity": 10, "price": 8.500, "status" : True}
    product = ProductIn.model_validate(data)

    assert product.name == "Iphone 14 pro max"
    assert isinstance(product.id, UUID)
    

def test_schemas_return_raise():
    data = {'name' : "Iphone 14 pro max", "quantity": 10, "price": 8.500}
    product = ProductIn.model_validate(data)

    with pytest.raises(ValidationError) as erro:
        ProductIn.model_validate(data)

    breakpoint()
        