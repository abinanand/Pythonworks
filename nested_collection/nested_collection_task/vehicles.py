vehicles = [
    {"name": "Swift", "brand": "Maruti Suzuki", "price": 650000, "model": 2021, "color": "White", "fuel_type": "Petrol"},
    {"name": "Baleno", "brand": "Maruti Suzuki", "price": 820000, "model": 2022, "color": "Blue", "fuel_type": "Petrol"},
    {"name": "Creta", "brand": "Hyundai", "price": 1500000, "model": 2023, "color": "Black", "fuel_type": "Diesel"},
    {"name": "i20", "brand": "Hyundai", "price": 950000, "model": 2021, "color": "Red", "fuel_type": "Petrol"},
    {"name": "Seltos", "brand": "Kia", "price": 1600000, "model": 2023, "color": "Silver", "fuel_type": "Diesel"},
    {"name": "Sonet", "brand": "Kia", "price": 1200000, "model": 2022, "color": "Grey", "fuel_type": "Petrol"},
    {"name": "Harrier", "brand": "Tata", "price": 1900000, "model": 2023, "color": "White", "fuel_type": "Diesel"},
    {"name": "Nexon", "brand": "Tata", "price": 1200000, "model": 2022, "color": "Blue", "fuel_type": "Petrol"},
    {"name": "Punch", "brand": "Tata", "price": 800000, "model": 2023, "color": "Green", "fuel_type": "Petrol"},
    {"name": "XUV700", "brand": "Mahindra", "price": 2200000, "model": 2023, "color": "Black", "fuel_type": "Diesel"},
    {"name": "Thar", "brand": "Mahindra", "price": 1700000, "model": 2022, "color": "Red", "fuel_type": "Petrol"},
    {"name": "Scorpio N", "brand": "Mahindra", "price": 2000000, "model": 2023, "color": "White", "fuel_type": "Diesel"},
    {"name": "City", "brand": "Honda", "price": 1500000, "model": 2021, "color": "Silver", "fuel_type": "Petrol"},
    {"name": "Amaze", "brand": "Honda", "price": 900000, "model": 2022, "color": "Grey", "fuel_type": "Petrol"},
    {"name": "Kiger", "brand": "Renault", "price": 800000, "model": 2021, "color": "Blue", "fuel_type": "Petrol"},
    {"name": "Duster", "brand": "Renault", "price": 1300000, "model": 2020, "color": "Brown", "fuel_type": "Diesel"},
    {"name": "EcoSport", "brand": "Ford", "price": 1100000, "model": 2021, "color": "White", "fuel_type": "Petrol"},
    {"name": "Endeavour", "brand": "Ford", "price": 3600000, "model": 2020, "color": "Black", "fuel_type": "Diesel"},
    {"name": "Altroz", "brand": "Tata", "price": 950000, "model": 2022, "color": "Golden", "fuel_type": "Petrol"},
    {"name": "Venue", "brand": "Hyundai", "price": 1300000, "model": 2023, "color": "Red", "fuel_type": "Petrol"}
]

# display vehcle names whose color = red

red_vehicles = [v["name"] for v in vehicles if v["color"].lower() == "red"]
print(red_vehicles)

# display vehicles names  whose model 2022

model_2022 = [v["name"] for v in vehicles if v["model"]==2022]
print(model_2022)

# display diesel vehile names

fuel_type_diesel = [v["name"] for v in vehicles if v["fuel_type"].lower()=="diesel"]
print(fuel_type_diesel)

# display all vehicle price

vehicle_price = [v["price"] for v in vehicles]
print(vehicle_price)

# display vehicle names whose price > 10lac

price_below_10l = [v["name"] for v in vehicles if v["price"]>1000000]
print(price_below_10l)

# display tata vehicle names

tata_vehicles = [v["name"] for v in vehicles if v["brand"].lower()=="tata"]
print(tata_vehicles)

# display tata vecle whose model 2022

tata_vehicles_2022 = [v["name"] for v in vehicles if v["brand"].lower()=="tata" and v["model"]==2022]
print(tata_vehicles_2022)

# display vehcle availabe at lowest price

lowest_price_vehicle = min(vehicles, key=lambda v: v["price"])["name"]
print(lowest_price_vehicle)

# dsipaly prices of maruthi suzuki vehicles

maruti = [v["price"] for v in vehicles if v["brand"].lower()=="maruti suzuki"]
print(maruti)

# display hundayi vehicle names avaiale at > 5lac

hyundai_below_5l = [v["name"] for v in vehicles if v["brand"].lower()=="hyundai" and v["price"]>500000]
print(hyundai_below_5l)

# display vehicle names whose model in range of 2022 - 2024

within_range = [v["name"] for v in vehicles if v["model"]>=2022 and v["model"]<=2024 ]
print(within_range)

# which brand have most number of vehicle

# costly vehicle availabe in mahindra and tata

mt = [v for v in vehicles if v["brand"] in ("Mahindra", "Tata")]
costliest_mt = max(mt, key=lambda v: v["price"])["name"]
print(costliest_mt)

# which model has most number of vehicles