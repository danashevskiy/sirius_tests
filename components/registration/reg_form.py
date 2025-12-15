from playwright.sync_api import Page
from page_factory.input import Input
from page_factory.list_item import ListItem
from page_factory.button import Button
from page_factory.title import Title


class RegistrationForm:
    def __init__(self, page: Page) -> None:
        self.page = page
        
        self.surname_input = Input(
            page, locator="label:has-text('Фамилия')", name='Поле Фамилия'
        )
        
        # 1. Поле Имя
        self.name_input = Input(
            page, locator="label:has-text('Имя')", name='Поле Имя'
        )

        # 2. Поле Отчество  
        self.patronymic_input = Input(
            page, locator="label:has-text('Отчество')", name='Поле Отчество'
        )
        
        # 3. Поле Дата рождения  
        self.birth_input = Input(
            page, locator="label:has-text('Дата рождения')", name='Поле Дата рождения'
        )

        # 4. Поле Электронная почта
        self.email_input = Input(
            page, locator="label:has-text('Электронная почта')", name='Поле Электронная почта'
        )

        # 5. Поле ВОШ-логин
        self.vosh_login_input = Input(
            page, locator="label:has-text('ВОШ-логин')", name='Поле ВОШ-логин'
        )

        # 6. Поле Телефон
        self.phone_input = Input(
            page, locator="label:has-text('Телефон')", name='Поле Телефон'
        )

        # 7. Поле СНИЛС
        self.snils_input = Input(
            page, locator="label:has-text('СНИЛС')", name='Поле СНИЛС'
        )

        # 8. Поле Профессия
        self.profession_input = Input(
            page, locator="label:has-text('Профессия')", name='Поле Профессия'
        )
        
        # 9. Поле Страна
        self.country_input = ListItem(
            page, locator="label:has-text('Страна')", name='Поле Страна'
        )

        # 10. Поле Город
        self.city_input = Input(
            #page, locator="label:has-text('Город')", name='Поле Город'
            page, locator="label:has-text('Город') input", name='Поле Город'
        )

        # 11. Поле Название организации
        self.organization_input = Input(
            page, locator="label:has-text('Название организации')", name='Поле Название организации'
        )
        
        # 12. Поле Школа
        self.school_input = Input(
            page, locator="label:has-text('Школа')", name='Поле Школа'
        )
        
        # 13. Поле Класс
        self.class_input = Input(
            page, locator="label:has-text('Класс')", name='Поле Класс'
        )
        
        # 14. Флаг правильность данных
        self.accuracy_checkbox = Button(
            page, locator="xpath=//div[contains(@class, 'ui-schema-auth-form__meta-deep-1') and contains(., 'Я подтверждаю правильность указанных данных')]//input[@type='checkbox']", name='Флаг Правильность данных'
        )
        
        # 15. Флаг согласие на обработку
        self.agreement_checkbox = Button(
            page, locator="xpath=//div[contains(@class, 'ui-schema-auth-form__meta-deep-1') and contains(., 'Даю согласие на')]//input[@type='checkbox']", name='Флаг Согласие на обработку'
        )
        
        # 16. Флаг Прочитал(а) правила
        self.rules_checkbox = Button(
            page, locator="xpath=//div[contains(@class, 'ui-schema-auth-form__meta-deep-1') and contains(., 'Я прочитал')]//input[@type='checkbox']", name='Флаг Я прочитал правила'
        )
        
        # 17. Кнопка Перейти к тестированию
        self.start_testing_button = Button(
            page, locator="button:has-text('Перейти к тестированию')", name='Кнопка перейти к тестированию'
        )
        
        # 17. Вся страница
        self.page_title = Title(
            page, locator='body', name='Page title'
        )
        
    def choose_country_by_index(self, text: str):
        self.country_input.click()
        self.country_input.choose(text)
        
        
