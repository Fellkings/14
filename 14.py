class Phone:
    
    def __init__(self, brand: str, model: str, price: float, color: str, 
                 storage_gb: int, is_in_stock: bool) -> None:

        self.brand = brand
        self.model = model
        self.price = price
        self.color = color
        self.storage_gb = storage_gb
        self.is_in_stock = is_in_stock
    
    def get_full_name(self) -> str:

        return f"{self.brand} {self.model}"
    
    def apply_discount(self, discount_percent: float) -> None:

        if discount_percent < 0 or discount_percent > 100:
            print("Процент скидки должен быть от 0 до 100")
            return
        
        discount_amount = self.price * (discount_percent / 100)
        self.price = round(self.price - discount_amount, 2)
        print(f"Скидка {discount_percent}% применена. Новая цена: {self.price} руб.")
    
    def check_availability(self) -> str:

        return "В наличии" if self.is_in_stock else "Нет в наличии"
    
    def __str__(self) -> str:

        return (f"Телефон: {self.get_full_name()}\n"
                f"Цвет: {self.color}\n"
                f"Память: {self.storage_gb} ГБ\n"
                f"Цена: {self.price} руб.\n"
                f"Статус: {self.check_availability()}")

print("=" * 50)
print("Создание и демонстрация работы с телефонами")
print("=" * 50)

iphone_14 = Phone("Apple", "iPhone 14", 79990.0, "Черный", 128, True)
print("\nТелефон 1:")
print(iphone_14)
print(f"Полное название: {iphone_14.get_full_name()}")
iphone_14.apply_discount(15)
print(f"После скидки: {iphone_14.price} руб.")
print(f"Наличие: {iphone_14.check_availability()}")

samsung_galaxy = Phone("Samsung", "Galaxy S23", 69990.0, "Синий", 256, True)
print("\n" + "=" * 50)
print("\nТелефон 2:")
print(samsung_galaxy)
print(f"Полное название: {samsung_galaxy.get_full_name()}")
samsung_galaxy.apply_discount(10)
print(f"Наличие: {samsung_galaxy.check_availability()}")

xiaomi_phone = Phone("Xiaomi", "Redmi Note 12", 24990.0, "Белый", 64, False)
print("\n" + "=" * 50)
print("\nТелефон 3:")
print(xiaomi_phone)
print(f"Полное название: {xiaomi_phone.get_full_name()}")
print(f"Наличие: {xiaomi_phone.check_availability()}")

google_pixel = Phone("Google", "Pixel 7", 54990.0, "Серый", 128, True)
print("\n" + "=" * 50)
print("\nТелефон 4:")
print(google_pixel)
print(f"Полное название: {google_pixel.get_full_name()}")
google_pixel.apply_discount(25)
print(f"Наличие: {google_pixel.check_availability()}")

print("\n" + "=" * 50)
print("\nПопытка применить некорректную скидку:")
test_phone = Phone("Test", "Model", 10000.0, "Черный", 64, True)
print(f"Начальная цена: {test_phone.price} руб.")
test_phone.apply_discount(-10)  
test_phone.apply_discount(150) 
print(f"Конечная цена: {test_phone.price} руб.")