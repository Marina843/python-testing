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
import pytest
from function import get_age_group

test_cases = [
      (12, "ребенок"),
      (13, "подросток"),
      (17, "подросток"),
      (18, "взрослый") ]
@pytest.mark.parametrize("age,expected")
def test_parametrized(age,expected):
      assert get_age_group(age) == expected

#Задача 3
import pytest
from function import calculate_cart_total

@pytest.fixture
def sample_cart():
      return {
            "name": "Товар 1", "price": 500.0, "quantity": 1,
            "name": "Товар 2", "price": 1000.0, "quantity": 1,
            "name": "Товар 3", "price": 1500.0, "quantity": 1,
      }
def test_calculate_cart(sample_cart):
      expected = 3000.0
      assert calculate_cart_total(sample_cart) == expected

def test_cart_item(sample_cart):
      product_name = [item["name"] for item in sample_cart]
      assert "Товар 3" in product_name



#Задача 4
from function import get_value_from_dict
#def test_return_data(get_value_from_dict):
      