import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

def get_connection():
    return pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        charset="utf8mb4"
    )

def show_expenses():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
           SELECT expenses.id, expenses.amount, expenses.description,
           expenses.date, categories.name
           FROM expenses
           JOIN categories
           ON expenses.category_id = categories.id
    """)
        results = cursor.fetchall()

        for row in results:
            print("شناسه:", row[0])
            print("مبلغ:", row[1])
            print("توضیحات:", row[2])
            print("تاریخ:", row[3])
            print(" دسته‌بندی:", row[4])
            print("--------------------")
    except Exception as error:
        print("خطا در نمایش هزینه‌ها:", error)

    finally:
    
        if cursor is not None:
           cursor.close()

        if connection is not None:
           connection.close()


def show_categories():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT id, name FROM categories")
        categories = cursor.fetchall()

        for category in categories:
            print("شناسه:", category[0])
            print("نام دسته‌بندی:", category[1])
            print("--------------------")

    except Exception as error:
        print("خطا در نمایش دسته‌بندی‌ها:", error)

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


def category_menu():
    print("========== مدیریت دسته‌بندی‌ها ==========")
    print("1. نمایش دسته‌بندی‌ها")
    print("2. افزودن دسته‌بندی")
    print("3. تغییر نام دسته‌بندی")
    print("4. بازگشت به منوی اصلی")

def add_category():
    connection = None
    cursor = None

    try:
        name = input("نام دسته‌بندی جدید را وارد کنید: ").strip()

        if not name:
            print("نام دسته‌بندی نمی‌تواند خالی باشد.")
            return

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO categories (name) VALUES (%s)",
            (name,)
        )

        connection.commit()
        print("دسته‌بندی با موفقیت اضافه شد.")

    except Exception as error:
        print("خطا در افزودن دسته‌بندی:", error)

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()

def edit_category():
    connection = None
    cursor = None

    try:
        show_categories()

        category_id = int(input("شناسه دسته‌بندی موردنظر را وارد کنید: "))

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id FROM categories WHERE id = %s",
            (category_id,)
        )

        category = cursor.fetchone()

        if category is None:
            print("دسته‌بندی موردنظر پیدا نشد.")
            return

        new_name = input("نام جدید دسته‌بندی را وارد کنید: ").strip()

        if not new_name:
            print("نام دسته‌بندی نمی‌تواند خالی باشد.")
            return

        cursor.execute(
            "UPDATE categories SET name = %s WHERE id = %s",
            (new_name, category_id)
        )

        connection.commit()
        print("نام دسته‌بندی با موفقیت تغییر کرد.")

    except ValueError:
        print("لطفاً شناسه را به‌صورت عدد وارد کنید.")

    except Exception as error:
        print("خطا در تغییر نام دسته‌بندی:", error)

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()

def manage_categories():
    while True:
        category_menu()
        choice = input("انتخاب شما: ")

        if choice == "1":
            show_categories()

        elif choice == "2":
            add_category()

        elif choice == "3":
            edit_category()

        elif choice == "4":
            break

        else:
            print("انتخاب نامعتبر است.") 

def filter_by_category():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        show_categories()

        category_id = int(input("شناسه دسته‌بندی را وارد کنید: "))

        cursor.execute(
            """
            SELECT expenses.id, expenses.amount, expenses.description,
                   expenses.date, categories.name
            FROM expenses
            JOIN categories
            ON expenses.category_id = categories.id
            WHERE expenses.category_id = %s
            """,
            (category_id,)
        )

        results = cursor.fetchall()

        if not results:
            print("هزینه‌ای در این دسته‌بندی پیدا نشد.")

        for row in results:
            print("شناسه:", row[0])
            print("مبلغ:", row[1])
            print("توضیحات:", row[2])
            print("تاریخ:", row[3])
            print("دسته‌بندی:", row[4])
            print("--------------------")

    except ValueError:
        print("لطفاً شناسه را به‌صورت عدد وارد کنید.")

    except Exception as error:
        print("خطا در فیلتر هزینه‌ها:", error)

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()    

def filter_by_date():
    connection = None
    cursor = None

    try:
        start_date = input("تاریخ شروع را وارد کنید (YYYY-MM-DD): ")
        end_date = input("تاریخ پایان را وارد کنید (YYYY-MM-DD): ")

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT expenses.id, expenses.amount, expenses.description,
                   expenses.date, categories.name
            FROM expenses
            JOIN categories
            ON expenses.category_id = categories.id
            WHERE expenses.date BETWEEN %s AND %s
            """,
            (start_date, end_date)
        )

        results = cursor.fetchall()

        if not results:
            print("هزینه‌ای در این بازه زمانی پیدا نشد.")

        for row in results:
            print("شناسه:", row[0])
            print("مبلغ:", row[1])
            print("توضیحات:", row[2])
            print("تاریخ:", row[3])
            print("دسته‌بندی:", row[4])
            print("--------------------")

    except Exception as error:
        print("خطا در فیلتر هزینه‌ها:", error)

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()  

def show_reports():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("SELECT SUM(amount) FROM expenses")
        total = cursor.fetchone()
        cursor.execute("""
        SELECT categories.name, SUM(expenses.amount)
        FROM expenses
        JOIN categories
        ON expenses.category_id = categories.id
        GROUP BY categories.id, categories.name
        """)

        results = cursor.fetchall()
        
        print("\nمجموع هزینه‌ها به تفکیک دسته‌بندی:")

        for row in results:
            print(row[0], ":", row[1])
        print("مجموع کل هزینه‌ها:", total[0])

        cursor.execute("SELECT AVG(amount) FROM expenses")
        average = cursor.fetchone()
        print("میانگین هزینه‌ها:", average[0])

        cursor.execute("SELECT MAX(amount) FROM expenses")
        maximum = cursor.fetchone()
        print("بیشترین هزینه:", maximum[0])

        cursor.execute("""
            SELECT categories.name, SUM(expenses.amount)
            FROM expenses
            JOIN categories ON expenses.category_id = categories.id
            GROUP BY categories.id, categories.name
            ORDER BY SUM(expenses.amount) DESC
            LIMIT 1
        """)
        top_category = cursor.fetchone()
        print("پرخرج‌ترین دسته‌بندی:", top_category[0], "-", top_category[1])

    except Exception as error:
         print("خطا در تهیه گزارش:", error)

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()    

def show_menu():
    print("========== مدیریت هزینه‌ها ==========")
    print("1. نمایش هزینه‌ها")
    print("2. ثبت هزینه جدید")
    print("3. ویرایش هزینه")
    print("4. حذف هزینه")
    print("5. مدیریت دسته‌بندی‌ها")
    print("6. فیلتر هزینه‌ها بر اساس دسته‌بندی")
    print("7.فیلتر هزینه‌ها بر اساس بازه زمانی")
    print("8. گزارش‌گیری")
    print("9. خروج")

def add_expense():

    connection = None
    cursor = None
    try:

        while True:
            try:
                amount =int(input("مبلغ هزینه را وارد کنید: "))
                if amount > 0:
                    break
                else:
                    print("مبلغ باید بیشتر از صفر باشد.")
            except ValueError:
                    print("لطفاً مبلغ را به‌صورت عدد وارد کنید.")

        description = input("توضیحات هزینه را وارد کنید: ")

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT id FROM categories")
        categories = cursor.fetchall()
        valid_categories = [category[0] for category in categories]
        print("شناسه‌های معتبر:", valid_categories)


        while True:

             try:
                category_id =int(input("شناسه دسته‌بندی را وارد کنید: "))
                if category_id in valid_categories:
                    break
                else:
                    print("شناسه دسته بندی معتبر نیست")
             except ValueError:
                    print("لطفا شناسه را به صورت عدد وارد کنید")        
    
        cursor.execute(
            "INSERT INTO expenses (amount, description, category_id) VALUES (%s, %s, %s)",
            (amount, description, category_id)
        )
        connection.commit()
        print("هزینه با موفقیت ثبت شد.")

    except Exception as error:
        print("خطا در ثبت هزینه:", error)     

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()

def edit_expense():
    connection = None
    cursor = None

    while True:
        try:
            expense_id = int(input("شناسه هزینه‌ای که می‌خواهید ویرایش کنید: "))
            break
        except ValueError:
            print("لطفاً شناسه را به‌صورت عدد وارد کنید.")
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
        "SELECT * FROM expenses WHERE id = %s",
        (expense_id,)
)
        expense = cursor.fetchone()
        if expense is None:
            print("هزینه‌ای با این شناسه پیدا نشد.")
        else:
            print("مبلغ فعلی:", expense[1])
            print("توضیحات فعلی:", expense[2])
            print("تاریخ:", expense[3])
            print("شناسه دسته‌بندی:", expense[4])

            cursor.execute("SELECT id, name FROM categories")
            categories = cursor.fetchall()

            for category in categories:
                print(category[0], "-", category[1])
            valid_categories = [category[0] for category in categories]
            while True:
                try:
                    new_category_id = int(input("شناسه دسته‌بندی جدید را وارد کنید: "))
                    if new_category_id in valid_categories:
                        break
                    else:
                        print("شناسه دسته‌بندی معتبر نیست.")
                except ValueError:
                    print("لطفاً شناسه را به‌صورت عدد وارد کنید.")



            while True:
                try:
                    new_amount = int(input("مبلغ جدید را وارد کنید: "))
                    if new_amount > 0:
                        break
                    else:
                        print("مبلغ باید بیشتر از صفر باشد.")
                except ValueError:
                        print("لطفاً مبلغ را به‌صورت عدد وارد کنید.")

            new_description = input("توضیحات جدید را وارد کنید: ")
            cursor.execute(
                "UPDATE expenses SET amount = %s, description = %s, category_id = %s WHERE id = %s",
                (new_amount, new_description,new_category_id, expense_id)
            )
            connection.commit()
            print("هزینه با موفقیت ویرایش شد.")

    except Exception as error:
        print("خطا در ویرایش هزینه:", error)

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


def delete_expense():
    connection = None
    cursor = None

    while True:
        try:
            expense_id = int(input("شناسه هزینه‌ای که می‌خواهید حذف کنید: "))
            break
        except ValueError:
            print("لطفاً شناسه را به‌صورت عدد وارد کنید.")
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM expenses WHERE id = %s",
            (expense_id,)
        )
        expense = cursor.fetchone()
        if expense is None:
            print("هزینه‌ای با این شناسه پیدا نشد.")
        else:
            print("هزینه موردنظر پیدا شد.")

            cursor.execute(
                "DELETE FROM expenses WHERE id = %s",
                (expense_id,)
                )
            connection.commit()
            print("هزینه با موفقیت حذف شد.")

    except Exception as error:
        print("خطا در حذف هزینه:", error)

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()



while True:
    show_menu()
    choice = input("انتخاب شما: ")

    if choice == "1":
        show_expenses()
    elif choice == "2":
        add_expense()
    elif choice == "3":
        edit_expense()
    elif choice == "4":
        delete_expense()
    elif choice == "5":
        manage_categories()
    elif choice == "6":
        filter_by_category()
    elif choice == "7":
        filter_by_date()
    elif choice == "8":
        show_reports()
    elif choice == "9":
        print("خروج از برنامه...")
        break
