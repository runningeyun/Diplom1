import pytest
from practicum.burger import Burger
from practicum.ingredient_types import INGREDIENT_TYPE_FILLING
from data import BurgerData


class TestBurger:

    def test_set_buns(self, create_burger, buns_mock):
        create_burger.set_buns(buns_mock)
        assert create_burger.bun == buns_mock

    def test_add_ingredient(self, create_burger, ingredients_mock_1):
        create_burger.add_ingredient(ingredients_mock_1)
        assert create_burger.ingredients == [ingredients_mock_1]

    def test_remove_ingredient(self, burger_with_ingredients, ingredients_mock_2):
        burger_with_ingredients.remove_ingredient(0)
        assert burger_with_ingredients.ingredients == [ingredients_mock_2]

    @pytest.mark.parametrize('index,new_index', [[0, 1], [-1, 0]])
    def test_move_ingredient(self, burger_with_ingredients, index, new_index):
        ingredient_name = burger_with_ingredients.ingredients[index].get_name()
        burger_with_ingredients.move_ingredient(index, new_index)
        assert burger_with_ingredients.ingredients[new_index].get_name() == ingredient_name

    @pytest.mark.parametrize('has_fillings', [True, False])
    def test_get_price(self, burger_with_ingredients, buns_mock, has_fillings):
        if has_fillings is True:
            expected_price = (buns_mock.get_price() * 2 + sum(ing.get_price() for ing in burger_with_ingredients.ingredients))
            total_price = burger_with_ingredients.get_price()
        else:
            burger = Burger()
            burger.set_buns(buns_mock)
            expected_price = buns_mock.get_price() * 2
            total_price = burger.get_price()

        assert total_price == expected_price

    def test_get_receipt(self, burger_with_ingredients):
        receipt = burger_with_ingredients.get_receipt()

        expected_receipt = [
            f'(==== {BurgerData.BUNS[0]} ====)',
            f'= {INGREDIENT_TYPE_FILLING.lower()} {BurgerData.INGREDIENTS[0]} =',
            f'= {INGREDIENT_TYPE_FILLING.lower()} {BurgerData.INGREDIENTS[1]} =',
            f'(==== {BurgerData.BUNS[0]} ====)\n',
            f'Price: {BurgerData.PRICES[0] * 2 + BurgerData.PRICES[0] + BurgerData.PRICES[1]}'
        ]
        expected_receipt = '\n'.join(expected_receipt)

        assert receipt == expected_receipt
