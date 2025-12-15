import pytest
from pages.sirius_test_registration import SiriusRegistrationPage
from settings import BASE_URL

SURNAME = "Данашевский"
NAME = "Николай"
PATRONYMIC = "Валерьевич"
BIRTH_DATE = "25.11.1987"
VOSH_LOGIN = "v00.000.000"
EMAIL = "danashevskiy@gmail.com"
WRONG_EMAIL = "danashevskiy"
PHONE = "+79216362048"
SNILS = "12345678964"
COUNTRY_CODE = "RU"
PROFESSION = "Программист"
CITY = "Санкт-Петербург"
ORGANIZATION = "ООО Велогород"
SCHOOL = "№653"
CLASS_NUMBER = "11А"
CONTROL_MSG = f'Мы отправили письмо с персональной ссылкой для выполнения заданий на почту {EMAIL}'
WRONG_EMAIL_MSG = "Неверный email"


class TestRegistration:
    @pytest.mark.parametrize(
        "test_user",
        [
            {
                "surname": SURNAME,
                "name": NAME,
                "patronymic": PATRONYMIC,
                "birth_date": BIRTH_DATE,
                "vosh_login": VOSH_LOGIN,
                "email": EMAIL,
                "phone": PHONE,
                "snils": SNILS,
                "country_code": COUNTRY_CODE,
                "profession": PROFESSION,
                "city": CITY,
                "organization": ORGANIZATION,
                "school": SCHOOL,
                "class_number": CLASS_NUMBER,
                "control_msg": CONTROL_MSG,
                "send_form": True
            },
            {
                "surname": SURNAME,
                "name": NAME,
                "patronymic": PATRONYMIC,
                "birth_date": BIRTH_DATE,
                "vosh_login": VOSH_LOGIN,
                "email": WRONG_EMAIL,
                "phone": PHONE,
                "snils": SNILS,
                "country_code": COUNTRY_CODE,
                "profession": PROFESSION,
                "city": CITY,
                "organization": ORGANIZATION,
                "school": SCHOOL,
                "class_number": CLASS_NUMBER,
                "control_msg": WRONG_EMAIL_MSG,
                "send_form": False #флаг для проверки негативных сценариев
            }
        ],
        ids=["Полная регистрация тестового пользователя",
             "Неправильно введеный email"
            ]
    )
    def test_registration_complete(
        self,
        sirius_test_reg: SiriusRegistrationPage,
        test_user: dict
    ):
        sirius_test_reg.visit(BASE_URL)
        
        sirius_test_reg.reg_form.surname_input.fill(test_user["surname"])
        sirius_test_reg.reg_form.name_input.fill(test_user["name"])
        sirius_test_reg.reg_form.patronymic_input.fill(test_user["patronymic"])
        sirius_test_reg.reg_form.birth_input.fill(test_user["birth_date"])
        
        sirius_test_reg.reg_form.vosh_login_input.fill(test_user["vosh_login"])
        sirius_test_reg.reg_form.email_input.fill(test_user["email"])
        sirius_test_reg.reg_form.phone_input.fill(test_user["phone"])
        sirius_test_reg.reg_form.snils_input.fill(test_user["snils"])
        
        sirius_test_reg.reg_form.choose_country_by_index(test_user["country_code"])
        
        sirius_test_reg.reg_form.profession_input.fill(test_user["profession"])
        sirius_test_reg.reg_form.city_input.fill(test_user["city"])
        sirius_test_reg.reg_form.organization_input.fill(test_user["organization"])
        
        sirius_test_reg.reg_form.school_input.fill(test_user["school"])
        sirius_test_reg.reg_form.class_input.fill(test_user["class_number"])
        
        sirius_test_reg.reg_form.accuracy_checkbox.check()
        sirius_test_reg.reg_form.agreement_checkbox.check()
        sirius_test_reg.reg_form.rules_checkbox.check()
        
        if test_user['send_form']:
            sirius_test_reg.reg_form.start_testing_button.click()
        else:
            sirius_test_reg.reg_form.start_testing_button.should_be_disabled()
        
        sirius_test_reg.reg_form.page_title.should_contain_text(test_user["control_msg"])
        
