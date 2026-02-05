# test_functions.py
# Импортируем функцию, которую хотим протестировать
import pytest
from function import add
# Объявляем тестовую функцию
@pytest.mark.math
def test_add(): 
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(10, -5) == 5


from function import add
def test_add():
    assert add(2, 3) == 5
    assert add(2, 2) == 4 # <-- Вот здесь мы намеренно ошиблись
    assert add(10, -5) == 5



# test_functions.py
import pytest
from function import add, get_user_full_name
# ... тест для add ...
# ШАГ 1: Создаем фикстуру
@pytest.fixture
def sample_user_data():
        """Фикстура, которая возвращает словарь с данными пользователя."""
        return {
        "first_name": "Jane",
        "last_name": "Doe",
        "email": "jane.doe@example.com"
        }
# ШАГ 2: Используем фикстуру в тестах


@pytest.mark.user_profile
def test_get_user_full_name_with_fixture(sample_user_data):
        # Pytest автоматически вызовет фикстуру и передаст ее результат
        # в аргумент sample_user_data
        assert get_user_full_name(sample_user_data) == "Jane Doe"

@pytest.mark.user_profile
def test_user_has_email_with_fixture(sample_user_data):
     assert "email" in sample_user_data



# test_functions.py
import pytest
from function import add, get_user_full_name
# ... предыдущие тесты и фикстура ...
# Создаем список тестовых сценариев
# Каждый кортеж - это один набор данных: (аргумент_1, аргумент_2, ожидаемый_результат)
test_cases = [
                (1, 2, 3), # Обычное сложение
                (-1, -1, -2), # Сложение отрицательных чисел
                (5, 0, 5), # Сложение с нулем
                (-1, 1, 0), # Противоположные числа
                (3.5, 2.5, 6.0) # Сложение чисел с плавающей точкой
                ]


@pytest.mark.parametrize("a, b, expected", test_cases)
def test_add_parametrized(a, b, expected):
        """Проверяем функцию add() с разными наборами данных."""
        assert add(a, b) == expected



from function import divide
def test_divide_by_zero_raises_error():
        """Проверяем, что деление на ноль вызывает ValueError."""
        with pytest.raises(ValueError): 
               divide(10, 0)




@pytest.mark.skip(reason="Эта функция еще в разработке")
def test_new_feature():
    # Код теста для новой, еще не готовой функции
    assert False




@pytest.mark.xfail(reason="Известный баг с точностью float, тикет #123")
def test_float_precision_bug():
    assert (0.1 + 0.2) == 0.3 # Этот тест упадет из-за особенностей float






#Самостоятельное задание

#Задача 1
from function import is_valid_password

assert is_valid_password("aaaaaaaaaa") == True
 
assert is_valid_password("aaaaa") == False

assert is_valid_password("aaaaaaaa") == True

#Задача 2

from function import get_age_group

test_cases = [
      (12, "ребенок"),
      (13, "подросток"),
      (17, "подросток"),
      (18, "взрослый") ]
@pytest.mark.parametrize("age,expected",test_cases)
def test_parametrized(age,expected):
      assert get_age_group(age) == expected

#Задача 3

import pytest
from function import calculate_cart_total

@pytest.fixture
def cart_items():
      return [
            {"name": "Товар 1", "price": 500.0, "quantity": 1},
            {"name": "Товар 2", "price": 1000.0, "quantity": 1},
            {"name": "Товар 3", "price": 1500.0, "quantity": 1}
      ]


def test_calculate_cart(cart_items):
      expected = (500.0 * 1 + 1000.0 * 1 + 1500.0 * 1)
      price = calculate_cart_total(cart_items)
      assert price == expected

def test_cart(cart_items):
      item_names = [item["name"] for item in cart_items]
      assert "Товар 1" in item_names



#Задача 4
from function import get_value_from_dict
def test_get_value():
      dict = {"name": "Товар 4", "quantity": 1}
      assert get_value_from_dict(dict, "name") == "Товар 4"
      assert get_value_from_dict(dict, "quantity") == 1

def test_get_value_raises_error():
      dict = {"name": "Товар 4", "quantity": 1}
      with pytest.raises(KeyError):
            get_value_from_dict(dict,"none")


            
            

 #Задача 5
import pytest
from function import Wallet, InsufficientFundsError

@pytest.fixture
def wallet():
      return Wallet(initial_balance=20.0)

def test_deposit(wallet):
      wallet.deposit(30.0)
      assert wallet.balance == 50.0

def test_withdraw(wallet):
      wallet.withdraw(10.0)
      assert wallet.balance == 10.0

def test_withdraw_InsufficientFundsError(wallet):
       with pytest.raises(InsufficientFundsError):
             wallet.withdraw(100.0)

wallet_test_cases = [
      (" __init__", -10.0),
      ("deposit", 0.0),
      ("withdraw", -5.0)
]


@pytest.mark.parametrize ("method, amount", wallet_test_cases)

def test_value_error(method, amount):
      if method == "__init__":
            with pytest.raises(ValueError):
                  Wallet(initial_balance=amount)
      else: 
            wallet = Wallet(initial_balance=20.0)
            if method == "deposit":
                  with pytest.raises(ValueError):
                        wallet.deposit(amount)
            elif method == "withdraw":
                  with pytest.raises(ValueError):
                        wallet.withdraw(amount)

