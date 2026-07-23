import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name(self):
        return self.__name_items

    @name.setter
    def name(self, name):
        self.__name_items = name

    @property
    def number_items(self):
        return self.__number_items

    @number_items.setter
    def number_items(self, number_items):
        self.__number_items = number_items


    def add_item_to_cheque(self, name):
        if not name or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
    
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
    
        self.__name_items.append(name)
        self.__number_items += 1

    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')

        self.__name_items.remove(name)
        self.__number_items -= 1
            
    def check_amount(self):
        total = []
        total_sum = 0

        for name in self.__name_items:
            price = self.__item_price[name]
            total.append(price)
            total_sum += price

        if len(self.__name_items) > 10:
            total_sum *= 0.9
        return total_sum

    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []

        discount = len(self.__name_items) > 10

        for name in self.__name_items:
            price = self.__item_price[name]
            tax_rate = self.__tax_rate[name]
            if discount:
                price = price * 0.9

            if tax_rate == 20:
                vat = price * 0.2
                twenty_percent_tax.append(vat)
                total.append(price)
        vat_sum_20 = sum(twenty_percent_tax)

        return round(vat_sum_20, 2)

    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        
        discount = len(self.__name_items) > 10
        
        for name in self.__name_items:
            price = self.__item_price[name]
            tax_rate = self.__tax_rate[name]

            if discount:
                price = price * 0.9
        
            if tax_rate == 10:
                vat = price * 0.1
                ten_percent_tax.append(vat)
                total.append(price)

        vat_sum_10 = sum(ten_percent_tax)
        return round(vat_sum_10, 2)

    def total_tax(self):
        vat_20 = self.ten_percent_tax_calculation()
        vat_10 = self.twenty_percent_tax_calculation()
        total_vat_sum = vat_20 + vat_10
        return total_vat_sum

    @staticmethod
    def get_telephone_number(telephone_number: int):
        
        if not isinstance(telephone_number, int):
            raise ValueError('Необходимо ввести цифры')

        number_str = str(telephone_number)

        if len(number_str) != 10:
            raise 'Необходимо ввести 10 цифр после "+7"'
        
        return f'+7{telephone_number}'

shopping = OnlineSalesRegisterCollector()
shopping.add_item_to_cheque('чипсы')
#shopping.add_item_to_cheque('сметана')
shopping.add_item_to_cheque('кола')
shopping.add_item_to_cheque('молоко')

for _ in range(9):
    shopping.add_item_to_cheque('печенье')

print(f'В твоем чеке есть следующие товары: {shopping.name}')
print(f'Всего товаров в чеке {shopping.number_items}')

print('Сумма всех товаров в чеке:', shopping.check_amount())
print('НДС 20%: ', shopping.twenty_percent_tax_calculation())
print('НДС 10%: ', shopping.ten_percent_tax_calculation())
print('Общий НДС:', shopping.total_tax())

shopping.get_telephone_number(9182111211)
#shopping.get_telephone_number(91821112112)
#shopping.get_telephone_number(918211121)
