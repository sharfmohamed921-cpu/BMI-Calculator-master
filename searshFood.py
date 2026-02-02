import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

class FoodSearchApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Search Food App")
        self.root.geometry("500x600")
        self.root.configure(bg="#A9A9A9")

        # تحميل صورة الخلفية
        original_image = Image.open("back-_2_.gif")
        self.bg_image = ImageTk.PhotoImage(original_image.resize((self.root.winfo_screenwidth(), self.root.winfo_screenwidth())))
        self.bg_label = tk.Label(root, image=self.bg_image)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # إنشاء حقل إدخال للبحث
        self.search_label = tk.Label(root, text="Enter the food you want to search for? 😇", fg="#292C34", font=("Helvetica", 20, "bold italic"))
        self.search_label.pack(pady=(211, 5))
        self.search_entry = tk.Entry(root, width=79)
        self.search_entry.pack(pady=(100, 0))

        # إنشاء زر للبحث
        self.search_button = tk.Button(root, bg="burlywood", text="Search", font=("Arial", 20, "bold"), command=self.search_food)
        self.search_button.pack(pady=(0, 0))

        # إنشاء منطقة لعرض النتائج
        self.results_text = tk.Text(root, height=10, width=50)
        self.root.geometry("600x400")
        self.results_text.pack(pady=(0, 0))

    def search_food(self):
        food_name = self.search_entry.get()
        results = search_food(food_name)

        if results:
            self.results_text.delete(1.0, tk.END)
            for result in results:
                self.results_text.insert(tk.END, result + "\n")
        else:
            messagebox.showinfo("No Results", "No results found for the search")

def search_food(food_name):
    food_table = """
     [
        {"English": "Chicken Breast", "Arabic": "صدر دجاج", "Calories": 101, "Protein": 18, "Carbs": 0},
        {"English": "Salmon", "Arabic": "سلمون", "Calories": 175, "Protein": 18.8, "Carbs": 0},
        {"English": "Almond Milk", "Arabic": "حليب اللوز", "Calories": 30, "Protein": 0.5, "Carbs": 4},
        {"English": "Egg", "Arabic": "بيضة", "Calories": 75, "Protein": 6, "Carbs": 0.4},
        {"English": "Greek Yogurt", "Arabic": "زبادي يوناني", "Calories": 130, "Protein": 17, "Carbs": 7},
    ]
اسم الطعام, Food, Portion Size, Calories, Protein (grams), Carbs (grams)
بيض, Egg, 1 large, 75, 6, 0.4
جبنة موزاريلا, Mozzarella Cheese, 1 slice, 80, 6, 1
لبن, Milk, 1 cup, 103, 8, 12
زبادي, Yogurt, 1 cup, 59, 5.1, 7
دجاج مشوي, Grilled Chicken, 100g, 165, 31, 0
لحم بقري, Beef, 100g, 250, 26, 0
تفاح, Apple, 1 medium, 95, 0.5, 25
موز, Banana, 1 medium, 105, 1.3, 27
بطاطس مسلوقة, Boiled Potato, 1 medium, 130, 3, 30
رز أبيض, White Rice, 1 cup, 206, 4, 45
رز بني, Brown Rice, 1 cup, 216, 5, 44
عدس, Lentils, 1 cup cooked, 230, 18, 40
فاصوليا حمراء, Red Beans, 1 cup cooked, 225, 15, 40
سمك السلمون, Salmon, 100g, 208, 20, 0
تونة معلبة, Canned Tuna, 1 can, 200, 42, 0
دجاج مقلي, Fried Chicken, 1 piece, 300, 25, 10
بيتزا جبنة, Cheese Pizza, 1 slice, 285, 12, 36
خبز أسمر, Whole Wheat Bread, 1 slice, 80, 4, 14
خبز أبيض, White Bread, 1 slice, 79, 2, 14
بطاطس مقلية, French Fries, 100g, 312, 3.4, 41
برجر لحم, Beef Burger, 1 sandwich, 354, 19, 29
برجر دجاج, Chicken Burger, 1 sandwich, 310, 17, 35
شوربة دجاج, Chicken Soup, 1 cup, 75, 6, 7
شوربة عدس, Lentil Soup, 1 cup, 159, 10, 22
كباب, Kebab, 1 skewer, 200, 17, 1
حمص, Hummus, 2 tbsp, 70, 2, 4
طحينة, Tahini, 1 tbsp, 89, 3, 3
فطيرة سبانخ, Spinach Pie, 1 slice, 250, 7, 30
دونات, Donut, 1 piece, 260, 4, 31
كروسون بالزبدة, Butter Croissant, 1 piece, 231, 4, 26
كعكة شوكولاتة, Chocolate Cake, 1 slice, 352, 4, 50
آيس كريم, Ice Cream, 1 scoop, 137, 2, 16
بطيخ, Watermelon, 1 cup diced, 46, 0.9, 12
برتقال, Orange, 1 medium, 62, 1.2, 15
مانجو, Mango, 1 medium, 201, 2, 50
فراولة, Strawberry, 1 cup, 49, 1, 12
شوكولاتة داكنة, Dark Chocolate, 1 bar, 600, 7.8, 45
شاي بدون سكر, Unsweetened Tea, 1 cup, 0, 0, 0
قهوة, Coffee, 1 cup, 2, 0.1, 0
عسل, Honey, 1 tbsp, 64, 0.1, 17
بسكويت, Biscuit, 1 piece, 52, 1, 8
تمر, Dates, 1 piece, 20, 0.2, 5
فول مدمس, Fava Beans, 1 cup, 187, 13, 33
معكرونة, Pasta, 1 cup cooked, 220, 8, 43
بيتزا لحم, Meat Pizza, 1 slice, 300, 14, 34
مكرونة بالبشاميل, Béchamel Pasta, 1 serving, 400, 15, 50
كيك فانيليا, Vanilla Cake, 1 slice, 240, 4, 40
حليب بالشوكولاتة, Chocolate Milk, 1 cup, 180, 8, 26
شوربة كريمة المشروم, Creamy Mushroom Soup, 1 cup, 200, 4, 15
    Food,Portion Size,Calories,Protein (grams),Carbs
Whole,1/2 cup,73,3.9,6.4
1%,1/2 cup,52,8.5,6
2%,1/2 cup,60,4,4
Skim,1/2 cup,45,4,4
Half and Half,1 tablespoon,19,0.4,0.6
Half and Half, fat free,1 tablespoon,9,0.4,1.3
Heavy Whipping Cream,1 tablespoon,52,0.3,0.4
Coffee Creamer, Powder,1 tablespoon,10,0,1
Coffee Creamer, liquid,1 tablespoon,20,0,2
Soymilk, light,1/2 cup,30,3,2.5
Almond milk,1/2 cup,30,0.5,4
Greek, 2% low-fat plain,6 oz,130,17,7
Greek, non-fat or fat-free,6 oz,120,15,13
Plain, low-fat,1/2 cup,77,6.5,8.5
Plain, non-fat,1/2 cup,68,7.9
Plain, whole-fat,1/2 cup,75,4.2,5.5
Sour Cream, cultured,1 tablespoon,26,0.4,0.5
Sour Cream, fat free,1 tablespoon,9,0.4,1.9
Sour Cream, light,1 tablespoon,16,0.4,0.9
w/fruit, fat free,1/2 cup,10.7,5.5,24
w/fruit, low fat,1/2 cup,11.2,5.5,24
w/fruit, whole fat,1/2 cup,12,6.8
egg,1 large,75,6,0.4
egg white,1 large,16,3.6,0.2
egg substitute,1/4 cup,30,6,1
egg substitute white,1/4 cup,25,5,1
American Pasteurized,1 slice/0.7 oz,79,4.7,0.3
Blue Cheese, crumbled,1/4 cup,119,7,0.8
Butter, regular, salted,1 pat, 1" x 1.3" thick,36,0,0
Butter, regular, unsalted,1 pat, 1" x 1.3" thick,36,0,0
Cheddar or Colby, low fat,1 slice/ 1oz,48,6.8,0.5
Cottage Cheese, 2% fat,1 oz,26,4,1
Cottage Cheese, low fat,1 oz,20,3.5,0.8
Cream Cheese,1 tablespoon,51,1.1,0.4mmmm
Cream Cheese, fat free,1 tablespoon,17,2.6,1
Cream Cheese, low fat,1 tablespoon,23,1.1,0.7
Feta, crumbled,1/4 cup,99,1.5
Firm/Hard, fat-free,1 oz (1 slice),31,4.7,2.8
Firm/Hard, low fat,1 oz (1 slice),48,6.8,0.5
Firm/Hard, regular,1 oz (1 slice),113,7,0.4
Atlantic Salmon, baked,4 oz,175,18.8
Beef 80% lean ground, broiled,3 oz,230,21.9
Beef Lean (round), cooked,3 oz,138,24.9
Beef Lean (sirloin), cooked,3 oz,111,18.6
Catfish, baked,3 oz,89,15.7
Chicken Breast, skinless, cooked,3 oz,101,18
Chicken Deli,1 oz (1 slice),20,5
Chicken Drumstick,skinless,cooked,1 leg 1.7 oz,75,12
Chicken Thigh, skinless, cooked,1 thigh 2 oz,110,14
Chicken Wing, w/skin, cooked,1 wing /1.3 oz,80,10.1
Cod, baked/broiled,3 oz,89,19.4
Deli Roast beef,1 oz (1 slice),29,4.9
Ham, extra lean, cooked,3 oz,123,18.1
Pork loin, cooked,3 oz,178,24.0,24.0,24.0,24.0,24.0,24.
{"English": "Avocado", "Arabic": "أفوكادو", "Calories": 160, "Protein": 2, "Carbs": 9},
{"English": "Broccoli", "Arabic": "بروكلي", "Calories": 55, "Protein": 4, "Carbs": 11},
{"English": "Carrot", "Arabic": "جزر", "Calories": 41, "Protein": 1, "Carbs": 10},
{"English": "Cucumber", "Arabic": "خيار", "Calories": 16, "Protein": 1, "Carbs": 4},
{"English": "Tomato", "Arabic": "طماطم", "Calories": 18, "Protein": 1, "Carbs": 4},
{"English": "Spinach", "Arabic": "سبانخ", "Calories": 23, "Protein": 3, "Carbs": 4},
{"English": "Sweet Potato", "Arabic": "بطاطا حلوة", "Calories": 90, "Protein": 2, "Carbs": 21},
{"English": "Quinoa", "Arabic": "كينوا", "Calories": 120, "Protein": 4, "Carbs": 21},
{"English": "Oats", "Arabic": "شوفان", "Calories": 68, "Protein": 2, "Carbs": 12},
{"English": "Peanut Butter", "Arabic": "زبدة الفول السوداني", "Calories": 190, "Protein": 7, "Carbs": 7},
{"English": "Almonds", "Arabic": "لوز", "Calories": 164, "Protein": 6, "Carbs": 6},
{"English": "Walnuts", "Arabic": "جوز", "Calories": 185, "Protein": 4, "Carbs": 4},
{"English": "Pistachios", "Arabic": "فستق", "Calories": 159, "Protein": 6, "Carbs": 8},
{"English": "Cashews", "Arabic": "كاجو", "Calories": 157, "Protein": 5, "Carbs": 9},
{"English": "Pumpkin Seeds", "Arabic": "بذور اليقطين", "Calories": 125, "Protein": 5, "Carbs": 15},
{"English": "Sunflower Seeds", "Arabic": "بذور دوار الشمس", "Calories": 164, "Protein": 6, "Carbs": 6},
{"English": "Chickpeas", "Arabic": "حمص", "Calories": 164, "Protein": 9, "Carbs": 27},
{"English": "Black Beans", "Arabic": "فاصوليا سوداء", "Calories": 114, "Protein": 8, "Carbs": 20},
{"English": "Tofu", "Arabic": "توفو", "Calories": 76, "Protein": 8, "Carbs": 2},
{"English": "Tempeh", "Arabic": "تمبه", "Calories": 193, "Protein": 19, "Carbs": 9},
{"English": "Edamame", "Arabic": "إدامامي", "Calories": 121, "Protein": 11, "Carbs": 10},
{"English": "Green Beans", "Arabic": "فاصوليا خضراء", "Calories": 31, "Protein": 2, "Carbs": 7},
{"English": "Zucchini", "Arabic": "كوسة", "Calories": 17, "Protein": 1, "Carbs": 3},
{"English": "Eggplant", "Arabic": "باذنجان", "Calories": 25, "Protein": 1, "Carbs": 6},
{"English": "Bell Pepper", "Arabic": "فلفل رومي", "Calories": 20, "Protein": 1, "Carbs": 5},
{"English": "Cauliflower", "Arabic": "قرنبيط", "Calories": 25, "Protein": 2, "Carbs": 5},
{"English": "Cabbage", "Arabic": "ملفوف", "Calories": 22, "Protein": 1, "Carbs": 5},
{"English": "Kale", "Arabic": "كالي", "Calories": 33, "Protein": 3, "Carbs": 6},
{"English": "Pineapple", "Arabic": "أناناس", "Calories": 50, "Protein": 1, "Carbs": 13},
{"English": "Grapes", "Arabic": "عنب", "Calories": 69, "Protein": 1, "Carbs": 18},
{"English": "Pomegranate", "Arabic": "رمان", "Calories": 83, "Protein": 2, "Carbs": 19},
{"English": "Kiwi", "Arabic": "كيوي", "Calories": 61, "Protein": 1, "Carbs": 15},
{"English": "Peach", "Arabic": "خوخ", "Calories": 59, "Protein": 1, "Carbs": 14},
{"English": "Pear", "Arabic": "كمثرى", "Calories": 57, "Protein": 0, "Carbs": 15},
{"English": "Plum", "Arabic": "برقوق", "Calories": 46, "Protein": 1, "Carbs": 11},
{"English": "Cherry", "Arabic": "كرز", "Calories": 50, "Protein": 1, "Carbs": 12},
{"English": "Blueberries", "Arabic": "توت أزرق", "Calories": 57, "Protein": 1, "Carbs": 14},
{"English": "Raspberries", "Arabic": "توت العليق", "Calories": 52, "Protein": 1, "Carbs": 12},
{"English": "Blackberries", "Arabic": "توت أسود", "Calories": 43, "Protein": 1, "Carbs": 10},
{"English": "Coconut", "Arabic": "جوز الهند", "Calories": 354, "Protein": 3, "Carbs": 15},
{"English": "Pumpkin", "Arabic": "قرع", "Calories": 26, "Protein": 1, "Carbs": 7},
{"English": "Butternut Squash", "Arabic": "قرع بلدي", "Calories": 45, "Protein": 1, "Carbs": 12},
{"English": "Beetroot", "Arabic": "شمندر", "Calories": 43, "Protein": 2, "Carbs": 10},
{"English": "Artichoke", "Arabic": "خرشوف", "Calories": 60, "Protein": 4, "Carbs": 13},
{"English": "Asparagus", "Arabic": "هليون", "Calories": 20, "Protein": 2, "Carbs": 4},
{"English": "Brussels Sprouts", "Arabic": "كرنب بروكسل", "Calories": 38, "Protein": 3, "Carbs": 8},
{"English": "Radish", "Arabic": "فجل", "Calories": 16, "Protein": 1, "Carbs": 3},
{"English": "Turnip", "Arabic": "لفت", "Calories": 28, "Protein": 1, "Carbs": 6},
{"English": "Leek", "Arabic": "كراث", "Calories": 61, "Protein": 1, "Carbs": 14},
{"English": "Garlic", "Arabic": "ثوم", "Calories": 149, "Protein": 6, "Carbs": 33},
{"English": "Ginger", "Arabic": "زنجبيل", "Calories": 80, "Protein": 2, "Carbs": 18},
{"English": "Turmeric", "Arabic": "كركم", "Calories": 24, "Protein": 1, "Carbs": 5},
{"English": "Cinnamon", "Arabic": "قرفة", "Calories": 19, "Protein": 0, "Carbs": 6},
{"English": "Honeydew Melon", "Arabic": "شمام", "Calories": 36, "Protein": 1, "Carbs": 9},
{"English": "Cantaloupe", "Arabic": "كانتالوب", "Calories": 34, "Protein": 1, "Carbs": 8},
{"English": "Papaya", "Arabic": "بابايا", "Calories": 43, "Protein": 1, "Carbs": 11},
{"English": "Guava", "Arabic": "جوافة", "Calories": 68, "Protein": 3, "Carbs": 14},
{"English": "Dragon Fruit", "Arabic": "فاكهة التنين", "Calories": 60, "Protein": 1, "Carbs": 13},
{"English": "Passion Fruit", "Arabic": "فاكهة العاطفة", "Calories": 97, "Protein": 2, "Carbs": 23},
{"English": "Lychee", "Arabic": "ليتشي", "Calories": 66, "Protein": 1, "Carbs": 16},
{"English": "Persimmon", "Arabic": "كاكي", "Calories": 118, "Protein": 1, "Carbs": 31},
{"English": "Fig", "Arabic": "تين", "Calories": 74, "Protein": 1, "Carbs": 19},
{"English": "Apricot", "Arabic": "مشمش", "Calories": 48, "Protein": 1, "Carbs": 11},
{"English": "Goji Berries", "Arabic": "توت غوجي", "Calories": 98, "Protein": 4, "Carbs": 21},
{"English": "Cranberries", "Arabic": "توت بري", "Calories": 46, "Protein": 0, "Carbs": 12},
{"English": "Currants", "Arabic": "كشمش", "Calories": 56, "Protein": 1, "Carbs": 14},
{"English": "Dates", "Arabic": "تمر", "Calories": 282, "Protein": 2, "Carbs": 75},
{"English": "Prunes", "Arabic": "برقوق مجفف", "Calories": 240, "Protein": 2, "Carbs": 64},
{"English": "Raisins", "Arabic": "زبيب", "Calories": 299, "Protein": 3, "Carbs": 79},
{"English": "Sultanas", "Arabic": "سلطانة", "Calories": 299, "Protein": 3, "Carbs": 79},
{"English": "Mulberries", "Arabic": "توت أبيض", "Calories": 43, "Protein": 1, "Carbs": 10},
{"English": "Elderberries", "Arabic": "توت العليق الأسود", "Calories": 73, "Protein": 1, "Carbs": 18},
{"English": "Starfruit", "Arabic": "فاكهة النجمة", "Calories": 31, "Protein": 1, "Carbs": 7},
{"English": "Jackfruit", "Arabic": "جاك فروت", "Calories": 95, "Protein": 2, "Carbs": 23},
{"English": "Breadfruit", "Arabic": "فاكهة الخبز", "Calories": 103, "Protein": 1, "Carbs": 27},
{"English": "Plantain", "Arabic": "موز الجنة", "Calories": 122, "Protein": 1, "Carbs": 32},
{"English": "Cactus Pear", "Arabic": "تين شوكي", "Calories": 41, "Protein": 1, "Carbs": 10},
{"English": "Soursop", "Arabic": "جرافيولا", "Calories": 66, "Protein": 1, "Carbs": 16},
{"English": "Durian", "Arabic": "دوريان", "Calories": 147, "Protein": 2, "Carbs": 27},
{"English": "Rambutan", "Arabic": "رامبوتان", "Calories": 68, "Protein": 1, "Carbs": 16},
{"English": "Longan", "Arabic": "لونجان", "Calories": 60, "Protein": 1, "Carbs": 15},
{"English": "Mangosteen", "Arabic": "مانجوستين", "Calories": 63, "Protein": 1, "Carbs": 15},
{"English": "Pomelo", "Arabic": "بوملي", "Calories": 38, "Protein": 1, "Carbs": 10},
{"English": "Kiwano", "Arabic": "كيوانو", "Calories": 44, "Protein": 2, "Carbs": 10},
{"English": "Feijoa", "Arabic": "فيجوا", "Calories": 55, "Protein": 1, "Carbs": 13},
{"English": "Salak", "Arabic": "سالاك", "Calories": 82, "Protein": 1, "Carbs": 21},
{"English": "Sapodilla", "Arabic": "سابوديلا", "Calories": 83, "Protein": 1, "Carbs": 20},
{"English": "Tamarind", "Arabic": "تمر هندي", "Calories": 239, "Protein": 3, "Carbs": 63},
{"English": "Carambola", "Arabic": "كارامبولا", "Calories": 31, "Protein": 1, "Carbs": 7},
{"English": "Bael", "Arabic": "بيل", "Calories": 137, "Protein": 2, "Carbs": 34},
{"English": "Jujube", "Arabic": "عناب", "Calories": 79, "Protein": 1, "Carbs": 20},
{"English": "Cempedak", "Arabic": "سيمبيداك", "Calories": 117, "Protein": 2, "Carbs": 29},
{"English": "Santol", "Arabic": "سانتول", "Calories": 43, "Protein": 1, "Carbs": 11},
{"English": "Langsat", "Arabic": "لانغسات", "Calories": 57, "Protein": 1, "Carbs": 14},
{"English": "Bignay", "Arabic": "بيغناي", "Calories": 43, "Protein": 1, "Carbs": 11},
{"English": "Atemoya", "Arabic": "أتيمويا", "Calories": 94, "Protein": 2, "Carbs": 24},
{"English": "Cherimoya", "Arabic": "شيريمويا", "Calories": 75, "Protein": 2, "Carbs": 18},
{"English": "Custard Apple", "Arabic": "تفاح الكسترد", "Calories": 101, "Protein": 2, "Carbs": 25},
{"English": "Sugar Apple", "Arabic": "تفاح السكر", "Calories": 94, "Protein": 2, "Carbs": 23},
{"English": "Sapote", "Arabic": "سابوتي", "Calories": 124, "Protein": 2, "Carbs": 31},
{"English": "Canistel", "Arabic": "كانيستيل", "Calories": 138, "Protein": 2, "Carbs": 34},
{"English": "Mamey Sapote", "Arabic": "مامي سابوتي", "Calories": 217, "Protein": 2, "Carbs": 54},
{"English": "White Sapote", "Arabic": "سابوتي أبيض", "Calories": 124, "Protein": 2, "Carbs": 31},
{"English": "Black Sapote", "Arabic": "سابوتي أسود", "Calories": 124, "Protein": 2, "Carbs": 31},
{"English": "Yellow Passion Fruit", "Arabic": "فاكهة العاطفة الصفراء", "Calories": 97, "Protein": 2, "Carbs": 23},
{"English": "Purple Passion Fruit", "Arabic": "فاكهة العاطفة البنفسجية", "Calories": 97, "Protein": 2, "Carbs": 23},
{"English": "Banana Passion Fruit", "Arabic": "فاكهة العاطفة الموزية", "Calories": 97, "Protein": 2, "Carbs": 23},
{"English": "Granadilla", "Arabic": "غراناديلا", "Calories": 97, "Protein": 2, "Carbs": 23},
{"English": "Sweet Granadilla", "Arabic": "غراناديلا حلوة", "Calories": 97, "Protein": 2, "Carbs": 23},
{"English": "Giant Granadilla", "Arabic": "غراناديلا عملاقة", "Calories": 97, "Protein": 2, "Carbs":23},
{"English": "Pine Nuts", "Arabic": "صنوبر", "Calories": 673, "Protein": 14, "Carbs": 13},
{"English": "Hazelnuts", "Arabic": "بندق", "Calories": 628, "Protein": 15, "Carbs": 17},
{"English": "Macadamia Nuts", "Arabic": "مكاديميا", "Calories": 718, "Protein": 8, "Carbs": 14},
{"English": "Brazil Nuts", "Arabic": "جوز البرازيل", "Calories": 656, "Protein": 14, "Carbs": 12},
{"English": "Pecans", "Arabic": "بيكان", "Calories": 691, "Protein": 9, "Carbs": 14},
{"English": "Chia Seeds", "Arabic": "بذور الشيا", "Calories": 486, "Protein": 17, "Carbs": 42},
{"English": "Flaxseeds", "Arabic": "بذور الكتان", "Calories": 534, "Protein": 18, "Carbs": 29},
{"English": "Hemp Seeds", "Arabic": "بذور القنب", "Calories": 553, "Protein": 31, "Carbs": 9},
{"English": "Sesame Seeds", "Arabic": "بذور السمسم", "Calories": 573, "Protein": 18, "Carbs": 23},
{"English": "Poppy Seeds", "Arabic": "بذور الخشخاش", "Calories": 525, "Protein": 18, "Carbs": 28},
{"English": "Sunflower Oil", "Arabic": "زيت دوار الشمس", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Olive Oil", "Arabic": "زيت زيتون", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Coconut Oil", "Arabic": "زيت جوز الهند", "Calories": 862, "Protein": 0, "Carbs": 0},
{"English": "Avocado Oil", "Arabic": "زيت الأفوكادو", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Canola Oil", "Arabic": "زيت الكانولا", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Peanut Oil", "Arabic": "زيت الفول السوداني", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Soybean Oil", "Arabic": "زيت فول الصويا", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Corn Oil", "Arabic": "زيت الذرة", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Grapeseed Oil", "Arabic": "زيت بذور العنب", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Safflower Oil", "Arabic": "زيت العصفر", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Walnut Oil", "Arabic": "زيت الجوز", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Almond Oil", "Arabic": "زيت اللوز", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Rice Bran Oil", "Arabic": "زيت نخالة الأرز", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Palm Oil", "Arabic": "زيت النخيل", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Palm Kernel Oil", "Arabic": "زيت نواة النخيل", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Cottonseed Oil", "Arabic": "زيت بذور القطن", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Mustard Oil", "Arabic": "زيت الخردل", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Flaxseed Oil", "Arabic": "زيت بذور الكتان", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Hemp Oil", "Arabic": "زيت القنب", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Argan Oil", "Arabic": "زيت الأركان", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Evening Primrose Oil", "Arabic": "زيت زهرة الربيع المسائية", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Borage Oil", "Arabic": "زيت البوريج", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Rosehip Oil", "Arabic": "زيت الورد", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Jojoba Oil", "Arabic": "زيت الجوجوبا", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Shea Butter", "Arabic": "زبدة الشيا", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Cocoa Butter", "Arabic": "زبدة الكاكاو", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Mango Butter", "Arabic": "زبدة المانجو", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Cupuacu Butter", "Arabic": "زبدة الكوبواسو", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Illipe Butter", "Arabic": "زبدة الإيليبي", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Kokum Butter", "Arabic": "زبدة الكوكوم", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Sal Butter", "Arabic": "زبدة السال", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Tucuma Butter", "Arabic": "زبدة التوكوما", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Murumuru Butter", "Arabic": "زبدة المورومورو", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Bacuri Butter", "Arabic": "زبدة الباكوري", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Ucuuba Butter", "Arabic": "زبدة الأكويوبا", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Andiroba Butter", "Arabic": "زبدة الأنديروبا", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Pracaxi Butter", "Arabic": "زبدة البراكاكسي", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Buriti Butter", "Arabic": "زبدة البوريتي", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Babassu Butter", "Arabic": "زبدة الباباسو", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Tamanu Butter", "Arabic": "زبدة التامانو", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Mowrah Butter", "Arabic": "زبدة الموراه", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Phulwara Butter", "Arabic": "زبدة الفولوارا", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Dhupa Butter", "Arabic": "زبدة الدوبا", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Kusum Butter", "Arabic": "زبدة الكوسوم", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Kokum Butter", "Arabic": "زبدة الكوكوم", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Sal Butter", "Arabic": "زبدة السال", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Tucuma Butter", "Arabic": "زبدة التوكوما", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Murumuru Butter", "Arabic": "زبدة المورومورو", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Bacuri Butter", "Arabic": "زبدة الباكوري", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Ucuuba Butter", "Arabic": "زبدة الأكويوبا", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Andiroba Butter", "Arabic": "زبدة الأنديروبا", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Pracaxi Butter", "Arabic": "زبدة البراكاكسي", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Buriti Butter", "Arabic": "زبدة البوريتي", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Babassu Butter", "Arabic": "زبدة الباباسو", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Tamanu Butter", "Arabic": "زبدة التامانو", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Mowrah Butter", "Arabic": "زبدة الموراه", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Phulwara Butter", "Arabic": "زبدة الفولوارا", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Dhupa Butter", "Arabic": "زبدة الدوبا", "Calories": 884, "Protein": 0, "Carbs": 0},
{"English": "Kusum Butter", "Arabic": "زبدة الكوسوم", "Calories": 884, "Protein": 0, "Carbs": 0},
"""

    lines = food_table.split("\n")
    results = []
    for line in lines:
        if food_name.lower() in line.lower():
            results.append(line)
    return results

if __name__ == "__main__":
    root = tk.Tk()
    app = FoodSearchApp(root)
    root.mainloop()