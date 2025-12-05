import pytest
from unittest.mock import Mock
from data import BurgerData
from practicum.burger import Burger
from practicum.bun import Bun
from practicum.ingredient import Ingredient
from practicum.ingredient_types import INGREDIENT_TYPE_FILLING


@pytest.fixture(scope='function')
def create_burger():
    burger = Burger()
    return burger


@pytest.fixture(scope='function')
def buns_mock():
    bun_mock = Mock(spec=Bun)
    bun_mock.get_name.return_value = BurgerData.BUNS[0]
    bun_mock.get_price.return_value = BurgerData.PRICES[0]
    return bun_mock


@pytest.fixture(scope='function')
def ingredients_mock_1():
    ingredient = Mock(spec=Ingredient)
    ingredient.get_name.return_value = BurgerData.INGREDIENTS[0]
    ingredient.get_price.return_value = BurgerData.PRICES[0]
    ingredient.get_type.return_value = INGREDIENT_TYPE_FILLING
    return ingredient


@pytest.fixture(scope='function')
def ingredients_mock_2():
    ingredient = Mock(spec=Ingredient)
    ingredient.get_name.return_value = BurgerData.INGREDIENTS[1]
    ingredient.get_price.return_value = BurgerData.PRICES[1]
    ingredient.get_type.return_value = INGREDIENT_TYPE_FILLING
    return ingredient


@pytest.fixture(scope='function')
def burger_with_ingredients(create_burger, buns_mock, ingredients_mock_1, ingredients_mock_2):
    create_burger.set_buns(buns_mock)
    create_burger.add_ingredient(ingredients_mock_1)
    create_burger.add_ingredient(ingredients_mock_2)
    return create_burger
