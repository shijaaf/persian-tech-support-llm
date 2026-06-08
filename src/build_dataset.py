import pandas as pd
from pathlib import Path


DATA_DIR = Path("data")
PROCESSED_DIR = DATA_DIR / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def build_initial_dataset():
    data = [
        # =========================
        # Python - 50 samples
        # =========================
        {
            "question": "Python چیست؟",
            "answer": "Python یک زبان برنامه‌نویسی ساده، خوانا و پرکاربرد است که برای توسعه وب، هوش مصنوعی، تحلیل داده، اسکریپت‌نویسی و اتوماسیون استفاده می‌شود.",
            "category": "python",
        },
        {
            "question": "چطور نسخه Python را بررسی کنم؟",
            "answer": "برای بررسی نسخه Python در ترمینال یا PowerShell دستور python --version یا py --version را اجرا کنید.",
            "category": "python",
        },
        {
            "question": "چرا دستور python در ویندوز شناخته نمی‌شود؟",
            "answer": "این مشکل معمولاً به دلیل اضافه نشدن Python به PATH ویندوز است. هنگام نصب Python گزینه Add Python to PATH را فعال کنید یا از دستور py استفاده کنید.",
            "category": "python",
        },
        {
            "question": "چطور محیط مجازی Python بسازم؟",
            "answer": "برای ساخت محیط مجازی وارد پوشه پروژه شوید و دستور py -3.12 -m venv .venv را اجرا کنید.",
            "category": "python",
        },
        {
            "question": "چطور venv را در PowerShell فعال کنم؟",
            "answer": "برای فعال‌سازی محیط مجازی در PowerShell از دستور .venv\\Scripts\\activate استفاده کنید.",
            "category": "python",
        },
        {
            "question": "چرا Activate.ps1 اجرا نمی‌شود؟",
            "answer": "این خطا به دلیل Execution Policy ویندوز است. دستور Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned را اجرا کنید و دوباره venv را فعال کنید.",
            "category": "python",
        },
        {
            "question": "چطور venv را در cmd فعال کنم؟",
            "answer": "در cmd برای فعال‌سازی محیط مجازی از دستور .venv\\Scripts\\activate.bat استفاده کنید.",
            "category": "python",
        },
        {
            "question": "چطور محیط مجازی را غیرفعال کنم؟",
            "answer": "برای خروج از محیط مجازی کافی است دستور deactivate را در ترمینال اجرا کنید.",
            "category": "python",
        },
        {
            "question": "pip چیست؟",
            "answer": "pip ابزار مدیریت پکیج در Python است و برای نصب، حذف و مدیریت کتابخانه‌های Python استفاده می‌شود.",
            "category": "python",
        },
        {
            "question": "چطور یک پکیج Python نصب کنم؟",
            "answer": "بعد از فعال‌سازی venv، دستور pip install package_name را اجرا کنید. مثلاً pip install pandas.",
            "category": "python",
        },
        {
            "question": "چطور یک پکیج را حذف کنم؟",
            "answer": "برای حذف یک پکیج از دستور pip uninstall package_name استفاده کنید.",
            "category": "python",
        },
        {
            "question": "چطور لیست پکیج‌های نصب‌شده را ببینم؟",
            "answer": "برای دیدن پکیج‌های نصب‌شده دستور pip list را اجرا کنید.",
            "category": "python",
        },
        {
            "question": "فایل requirements.txt چیست؟",
            "answer": "فایل requirements.txt لیست پکیج‌های مورد نیاز پروژه را نگه می‌دارد تا نصب پروژه روی سیستم دیگر ساده‌تر شود.",
            "category": "python",
        },
        {
            "question": "چطور requirements.txt بسازم؟",
            "answer": "بعد از نصب پکیج‌های پروژه، دستور pip freeze > requirements.txt را اجرا کنید.",
            "category": "python",
        },
        {
            "question": "چطور پکیج‌های requirements.txt را نصب کنم؟",
            "answer": "برای نصب همه پکیج‌های داخل requirements.txt دستور pip install -r requirements.txt را اجرا کنید.",
            "category": "python",
        },
        {
            "question": "خطای ModuleNotFoundError یعنی چه؟",
            "answer": "این خطا یعنی ماژول یا پکیجی که import کرده‌اید نصب نیست یا Python نمی‌تواند آن را پیدا کند. ابتدا venv را فعال کنید و سپس پکیج را نصب کنید.",
            "category": "python",
        },
        {
            "question": "خطای ImportError در Python چیست؟",
            "answer": "ImportError یعنی Python نتوانسته ماژول یا بخشی از یک ماژول را import کند. نام پکیج، مسیر فایل و نصب بودن کتابخانه را بررسی کنید.",
            "category": "python",
        },
        {
            "question": "خطای SyntaxError یعنی چه؟",
            "answer": "SyntaxError یعنی ساختار کد Python اشتباه نوشته شده است. معمولاً به دلیل جا افتادن پرانتز، کوتیشن، دونقطه یا تورفتگی اشتباه رخ می‌دهد.",
            "category": "python",
        },
        {
            "question": "خطای IndentationError چیست؟",
            "answer": "IndentationError یعنی تورفتگی کد درست نیست. در Python فاصله‌گذاری اهمیت دارد و باید داخل بلاک‌ها با تورفتگی یکسان نوشته شود.",
            "category": "python",
        },
        {
            "question": "خطای NameError یعنی چه؟",
            "answer": "NameError یعنی از متغیر یا تابعی استفاده کرده‌اید که قبلاً تعریف نشده یا نام آن را اشتباه نوشته‌اید.",
            "category": "python",
        },
        {
            "question": "خطای TypeError در Python چیست؟",
            "answer": "TypeError وقتی رخ می‌دهد که نوع داده برای یک عملیات مناسب نباشد. مثلاً جمع کردن رشته و عدد بدون تبدیل نوع باعث این خطا می‌شود.",
            "category": "python",
        },
        {
            "question": "خطای ValueError یعنی چه؟",
            "answer": "ValueError یعنی نوع داده درست است اما مقدار آن برای عملیات مورد نظر معتبر نیست. مثلاً تبدیل رشته abc به عدد باعث ValueError می‌شود.",
            "category": "python",
        },
        {
            "question": "خطای FileNotFoundError چیست؟",
            "answer": "FileNotFoundError یعنی فایلی که در کد معرفی کرده‌اید در مسیر مشخص‌شده وجود ندارد. مسیر فایل و محل اجرای برنامه را بررسی کنید.",
            "category": "python",
        },
        {
            "question": "چطور فایل CSV را با pandas بخوانم؟",
            "answer": "برای خواندن فایل CSV با pandas از دستور pd.read_csv('file.csv') استفاده کنید.",
            "category": "python",
        },
        {
            "question": "چطور DataFrame را به CSV ذخیره کنم؟",
            "answer": "برای ذخیره DataFrame به CSV از df.to_csv('file.csv', index=False, encoding='utf-8-sig') استفاده کنید.",
            "category": "python",
        },
        {
            "question": "چرا متن فارسی در CSV خراب نمایش داده می‌شود؟",
            "answer": "برای نمایش درست فارسی در Excel بهتر است هنگام ذخیره CSV از encoding='utf-8-sig' استفاده کنید.",
            "category": "python",
        },
        {
            "question": "Pathlib در Python چیست؟",
            "answer": "pathlib کتابخانه‌ای برای مدیریت مسیر فایل‌ها و پوشه‌ها در Python است و کار با مسیرها را خواناتر و ساده‌تر می‌کند.",
            "category": "python",
        },
        {
            "question": "چطور یک پوشه در Python بسازم؟",
            "answer": "با pathlib می‌توانید از Path('folder').mkdir(parents=True, exist_ok=True) برای ساخت پوشه استفاده کنید.",
            "category": "python",
        },
        {
            "question": "تابع در Python چیست؟",
            "answer": "تابع بخشی از کد است که یک کار مشخص انجام می‌دهد و می‌توان چندین بار از آن استفاده کرد. تابع با def تعریف می‌شود.",
            "category": "python",
        },
        {
            "question": "چطور در Python تابع تعریف کنم؟",
            "answer": "برای تعریف تابع از کلمه def استفاده می‌کنیم. مثلاً def hello(): سپس کد تابع را با تورفتگی می‌نویسیم.",
            "category": "python",
        },
        {
            "question": "لیست در Python چیست؟",
            "answer": "لیست یک ساختار داده برای نگهداری چند مقدار است. لیست با کروشه ساخته می‌شود، مثل numbers = [1, 2, 3].",
            "category": "python",
        },
        {
            "question": "دیکشنری در Python چیست؟",
            "answer": "دیکشنری ساختاری برای نگهداری داده‌ها به صورت کلید و مقدار است. مثلاً {'name': 'Ali', 'age': 20}.",
            "category": "python",
        },
        {
            "question": "تفاوت list و tuple چیست؟",
            "answer": "list قابل تغییر است اما tuple بعد از ساخت تغییر نمی‌کند. list با [] و tuple با () ساخته می‌شود.",
            "category": "python",
        },
        {
            "question": "حلقه for در Python چه کاربردی دارد؟",
            "answer": "حلقه for برای پیمایش روی لیست، رشته، range یا سایر iterable ها استفاده می‌شود.",
            "category": "python",
        },
        {
            "question": "حلقه while در Python چیست؟",
            "answer": "حلقه while تا زمانی اجرا می‌شود که شرط آن درست باشد. اگر شرط همیشه درست بماند، حلقه بی‌نهایت ایجاد می‌شود.",
            "category": "python",
        },
        {
            "question": "چطور خطاها را در Python مدیریت کنم؟",
            "answer": "برای مدیریت خطاها از ساختار try و except استفاده می‌شود تا برنامه هنگام وقوع خطا متوقف نشود.",
            "category": "python",
        },
        {
            "question": "کلاس در Python چیست؟",
            "answer": "کلاس قالبی برای ساخت object است و در برنامه‌نویسی شی‌گرا استفاده می‌شود.",
            "category": "python",
        },
        {
            "question": "__init__ در Python چیست؟",
            "answer": "__init__ متدی است که هنگام ساخت object از یک کلاس اجرا می‌شود و معمولاً برای مقداردهی اولیه استفاده می‌شود.",
            "category": "python",
        },
        {
            "question": "self در کلاس Python یعنی چه؟",
            "answer": "self به نمونه فعلی کلاس اشاره می‌کند و برای دسترسی به ویژگی‌ها و متدهای همان object استفاده می‌شود.",
            "category": "python",
        },
        {
            "question": "چطور فایل Python را اجرا کنم؟",
            "answer": "برای اجرای فایل Python در ترمینال از دستور python file_name.py یا py file_name.py استفاده کنید.",
            "category": "python",
        },
        {
            "question": "چرا کد Python من اجرا نمی‌شود؟",
            "answer": "ممکن است venv فعال نباشد، مسیر فایل اشتباه باشد، خطای syntax وجود داشته باشد یا پکیج‌های لازم نصب نشده باشند.",
            "category": "python",
        },
        {
            "question": "if __name__ == '__main__' یعنی چه؟",
            "answer": "این شرط مشخص می‌کند که بخشی از کد فقط زمانی اجرا شود که فایل مستقیماً اجرا شده باشد، نه زمانی که import شده است.",
            "category": "python",
        },
        {
            "question": "چطور کد Python را تمیزتر بنویسم؟",
            "answer": "برای تمیزتر نوشتن کد از نام‌گذاری واضح، تابع‌های کوچک، حذف تکرار، کامنت‌های مفید و ساختار پوشه‌بندی مناسب استفاده کنید.",
            "category": "python",
        },
        {
            "question": "چرا نباید همه کدها را در یک فایل Python بنویسم؟",
            "answer": "وقتی پروژه بزرگ می‌شود، بهتر است کدها در فایل‌ها و ماژول‌های جدا قرار بگیرند تا خوانایی، نگهداری و تست کردن ساده‌تر شود.",
            "category": "python",
        },
        {
            "question": "چطور در Python کامنت بنویسم؟",
            "answer": "برای نوشتن کامنت تک‌خطی از علامت # استفاده می‌شود. کامنت‌ها برای توضیح بخش‌های مهم کد کاربرد دارند.",
            "category": "python",
        },
        {
            "question": "چطور کد Python را فرمت کنم؟",
            "answer": "برای فرمت کردن کد Python می‌توانید از ابزارهایی مثل black یا قابلیت Reformat Code در PyCharm استفاده کنید.",
            "category": "python",
        },
        {
            "question": "چرا باید از virtual environment استفاده کنیم؟",
            "answer": "محیط مجازی باعث می‌شود پکیج‌های هر پروژه جداگانه نصب شوند و وابستگی‌های پروژه‌ها با هم تداخل نداشته باشند.",
            "category": "python",
        },
        {
            "question": "چطور pip را آپدیت کنم؟",
            "answer": "برای آپدیت pip دستور python -m pip install --upgrade pip را اجرا کنید.",
            "category": "python",
        },
        {
            "question": "چرا pip install کند است؟",
            "answer": "کندی pip install معمولاً به دلیل سرعت اینترنت، سنگین بودن پکیج، مشکل DNS یا دانلود از سرورهای خارجی است.",
            "category": "python",
        },
        {
            "question": "چطور مسیر اجرای برنامه Python را بفهمم؟",
            "answer": "می‌توانید از Path.cwd() در pathlib یا os.getcwd() استفاده کنید تا مسیر فعلی اجرای برنامه را ببینید.",
            "category": "python",
        },

        # =========================
        # Git - 50 samples
        # =========================
        {
            "question": "Git چیست؟",
            "answer": "Git یک سیستم کنترل نسخه است که تغییرات فایل‌ها را ثبت می‌کند و امکان بازگشت به نسخه‌های قبلی و همکاری تیمی را فراهم می‌کند.",
            "category": "git",
        },
        {
            "question": "GitHub چیست؟",
            "answer": "GitHub یک سرویس آنلاین برای میزبانی ریپازیتوری‌های Git است و برای اشتراک‌گذاری کد و همکاری تیمی استفاده می‌شود.",
            "category": "git",
        },
        {
            "question": "تفاوت Git و GitHub چیست؟",
            "answer": "Git ابزار کنترل نسخه روی سیستم شماست، اما GitHub یک پلتفرم آنلاین برای نگهداری و اشتراک‌گذاری ریپازیتوری‌های Git است.",
            "category": "git",
        },
        {
            "question": "چطور یک پروژه را Git کنم؟",
            "answer": "وارد پوشه پروژه شوید و دستور git init را اجرا کنید تا ریپازیتوری Git ساخته شود.",
            "category": "git",
        },
        {
            "question": "دستور git status چه کاری انجام می‌دهد؟",
            "answer": "git status وضعیت فایل‌های پروژه را نشان می‌دهد؛ مثلاً چه فایل‌هایی تغییر کرده‌اند، stage شده‌اند یا هنوز track نشده‌اند.",
            "category": "git",
        },
        {
            "question": "دستور git add چیست؟",
            "answer": "git add فایل‌های تغییرکرده را وارد stage می‌کند تا در commit بعدی ثبت شوند.",
            "category": "git",
        },
        {
            "question": "چطور همه فایل‌ها را stage کنم؟",
            "answer": "برای stage کردن همه فایل‌های تغییرکرده از دستور git add . استفاده کنید.",
            "category": "git",
        },
        {
            "question": "commit در Git چیست؟",
            "answer": "commit یک نقطه ذخیره از تغییرات پروژه است که همراه با پیام توضیحی در تاریخچه Git ثبت می‌شود.",
            "category": "git",
        },
        {
            "question": "چطور commit بزنم؟",
            "answer": "بعد از git add، دستور git commit -m \"message\" را اجرا کنید و به جای message توضیح کوتاهی درباره تغییرات بنویسید.",
            "category": "git",
        },
        {
            "question": "چطور تاریخچه commit ها را ببینم؟",
            "answer": "برای دیدن تاریخچه commit ها از دستور git log استفاده کنید. نسخه خلاصه‌تر آن git log --oneline است.",
            "category": "git",
        },
        {
            "question": "branch در Git چیست؟",
            "answer": "branch یک شاخه جدا از مسیر اصلی توسعه است که اجازه می‌دهد بدون خراب کردن کد اصلی، تغییرات جدید را آزمایش کنید.",
            "category": "git",
        },
        {
            "question": "چطور branch جدید بسازم؟",
            "answer": "برای ساخت branch جدید از دستور git branch branch_name استفاده کنید.",
            "category": "git",
        },
        {
            "question": "چطور وارد یک branch شوم؟",
            "answer": "برای رفتن به یک branch از دستور git checkout branch_name یا git switch branch_name استفاده کنید.",
            "category": "git",
        },
        {
            "question": "چطور branch جدید بسازم و همزمان وارد آن شوم؟",
            "answer": "از دستور git checkout -b branch_name یا git switch -c branch_name استفاده کنید.",
            "category": "git",
        },
        {
            "question": "چطور branch ها را ببینم؟",
            "answer": "برای دیدن branch های پروژه از دستور git branch استفاده کنید.",
            "category": "git",
        },
        {
            "question": "merge در Git چیست؟",
            "answer": "merge یعنی تغییرات یک branch را با branch دیگر ترکیب کنیم. معمولاً برای اضافه کردن تغییرات branch فرعی به main استفاده می‌شود.",
            "category": "git",
        },
        {
            "question": "چطور یک branch را merge کنم؟",
            "answer": "ابتدا وارد branch مقصد شوید، مثلاً git switch main، سپس دستور git merge branch_name را اجرا کنید.",
            "category": "git",
        },
        {
            "question": "conflict در Git چیست؟",
            "answer": "conflict زمانی رخ می‌دهد که Git نتواند تغییرات دو branch را خودکار ترکیب کند، معمولاً چون یک بخش از فایل در هر دو branch تغییر کرده است.",
            "category": "git",
        },
        {
            "question": "چطور conflict را حل کنم؟",
            "answer": "فایل‌های conflict دار را باز کنید، بخش‌های مشخص‌شده با <<<<<<< و ======= و >>>>>>> را اصلاح کنید، سپس git add و git commit انجام دهید.",
            "category": "git",
        },
        {
            "question": "remote در Git چیست؟",
            "answer": "remote آدرس ریپازیتوری آنلاین مثل GitHub است که پروژه محلی شما به آن وصل می‌شود.",
            "category": "git",
        },
        {
            "question": "چطور remote اضافه کنم؟",
            "answer": "برای اضافه کردن remote از دستور git remote add origin REPOSITORY_URL استفاده کنید.",
            "category": "git",
        },
        {
            "question": "چطور remote ها را ببینم؟",
            "answer": "برای دیدن remote های پروژه دستور git remote -v را اجرا کنید.",
            "category": "git",
        },
        {
            "question": "چطور remote را تغییر بدهم؟",
            "answer": "برای تغییر آدرس remote از دستور git remote set-url origin NEW_URL استفاده کنید.",
            "category": "git",
        },
        {
            "question": "push در Git چیست؟",
            "answer": "push یعنی ارسال commit های محلی به ریپازیتوری آنلاین مثل GitHub.",
            "category": "git",
        },
        {
            "question": "چطور پروژه را به GitHub push کنم؟",
            "answer": "بعد از commit و اضافه کردن remote، دستور git push -u origin main را اجرا کنید.",
            "category": "git",
        },
        {
            "question": "pull در Git چیست؟",
            "answer": "pull یعنی دریافت آخرین تغییرات از remote و ترکیب آن‌ها با پروژه محلی.",
            "category": "git",
        },
        {
            "question": "چطور تغییرات GitHub را دریافت کنم؟",
            "answer": "برای دریافت تغییرات جدید از GitHub دستور git pull را اجرا کنید.",
            "category": "git",
        },
        {
            "question": "clone در Git چیست؟",
            "answer": "clone یعنی کپی کردن یک ریپازیتوری از GitHub یا remote دیگر روی سیستم محلی.",
            "category": "git",
        },
        {
            "question": "چطور یک ریپازیتوری را clone کنم؟",
            "answer": "برای clone کردن ریپازیتوری از دستور git clone REPOSITORY_URL استفاده کنید.",
            "category": "git",
        },
        {
            "question": ".gitignore چیست؟",
            "answer": ".gitignore فایلی است که مشخص می‌کند Git چه فایل‌ها و پوشه‌هایی را نادیده بگیرد، مثل .venv، __pycache__ و فایل‌های خروجی.",
            "category": "git",
        },
        {
            "question": "چه چیزهایی را باید در .gitignore پروژه Python قرار بدهم؟",
            "answer": "معمولاً .venv/، __pycache__/، *.pyc، .idea/، outputs/ و فایل‌های بزرگ یا موقت را در .gitignore قرار می‌دهیم.",
            "category": "git",
        },
        {
            "question": "چرا git add فایل من را اضافه نمی‌کند؟",
            "answer": "ممکن است فایل در .gitignore قرار داشته باشد. با git status بررسی کنید و اگر لازم بود از git add -f path استفاده کنید.",
            "category": "git",
        },
        {
            "question": "چطور یک فایل را از stage خارج کنم؟",
            "answer": "برای خارج کردن فایل از stage از دستور git restore --staged file_name استفاده کنید.",
            "category": "git",
        },
        {
            "question": "چطور تغییرات یک فایل را برگردانم؟",
            "answer": "اگر هنوز commit نکرده‌اید، با دستور git restore file_name می‌توانید تغییرات فایل را به آخرین commit برگردانید.",
            "category": "git",
        },
        {
            "question": "چطور commit آخر را لغو کنم ولی تغییرات باقی بماند؟",
            "answer": "برای حذف commit آخر و نگه داشتن تغییرات از دستور git reset --soft HEAD~1 استفاده کنید.",
            "category": "git",
        },
        {
            "question": "چطور commit آخر را کامل حذف کنم؟",
            "answer": "اگر مطمئن هستید تغییرات را نمی‌خواهید، از git reset --hard HEAD~1 استفاده کنید. این دستور تغییرات را حذف می‌کند.",
            "category": "git",
        },
        {
            "question": "چطور پیام آخرین commit را تغییر بدهم؟",
            "answer": "برای تغییر پیام آخرین commit از دستور git commit --amend -m \"new message\" استفاده کنید.",
            "category": "git",
        },
        {
            "question": "خطای 403 هنگام git push یعنی چه؟",
            "answer": "خطای 403 یعنی شما دسترسی لازم برای push به آن ریپازیتوری را ندارید. اکانت GitHub، سطح دسترسی و Personal Access Token را بررسی کنید.",
            "category": "git",
        },
        {
            "question": "چرا git push خطای RPC failed می‌دهد؟",
            "answer": "این خطا معمولاً به دلیل حجم زیاد فایل‌ها، مشکل اینترنت یا قطع ارتباط با سرور رخ می‌دهد. فایل‌های بزرگ را از commit حذف کنید یا از Git LFS استفاده کنید.",
            "category": "git",
        },
        {
            "question": "چرا نباید ویدیو را مستقیم در GitHub آپلود کنم؟",
            "answer": "ویدیوها معمولاً حجیم هستند و باعث بزرگ شدن ریپو، کند شدن clone و خطای push می‌شوند. بهتر است ویدیوها را در Google Drive یا Git LFS نگه دارید.",
            "category": "git",
        },
        {
            "question": "Git LFS چیست؟",
            "answer": "Git LFS ابزاری برای مدیریت فایل‌های بزرگ در Git است. به جای ذخیره مستقیم فایل بزرگ در تاریخچه Git، نسخه سبک‌تری را track می‌کند.",
            "category": "git",
        },
        {
            "question": "چطور بفهمم پروژه من چند commit جلوتر از GitHub است؟",
            "answer": "با دستور git status می‌توانید ببینید branch محلی چند commit از origin جلوتر یا عقب‌تر است.",
            "category": "git",
        },
        {
            "question": "origin در Git یعنی چه؟",
            "answer": "origin نام پیش‌فرض remote اصلی پروژه است که معمولاً به آدرس ریپازیتوری GitHub اشاره می‌کند.",
            "category": "git",
        },
        {
            "question": "main در Git چیست؟",
            "answer": "main معمولاً branch اصلی پروژه است که نسخه پایدارتر کد در آن نگهداری می‌شود.",
            "category": "git",
        },
        {
            "question": "چطور فایل‌های حذف‌شده را در Git ثبت کنم؟",
            "answer": "اگر فایلی را حذف کرده‌اید، با git add . یا git add -u حذف آن را stage کنید و سپس commit بزنید.",
            "category": "git",
        },
        {
            "question": "چطور یک فایل خاص را commit کنم؟",
            "answer": "ابتدا همان فایل را با git add file_name stage کنید و سپس git commit -m \"message\" را اجرا کنید.",
            "category": "git",
        },
        {
            "question": "چطور بفهمم چه چیزی در فایل‌ها تغییر کرده است؟",
            "answer": "برای دیدن تغییرات فایل‌ها قبل از commit از دستور git diff استفاده کنید.",
            "category": "git",
        },
        {
            "question": "چطور تفاوت فایل‌های stage شده را ببینم؟",
            "answer": "برای دیدن تغییرات stage شده از دستور git diff --staged استفاده کنید.",
            "category": "git",
        },
        {
            "question": "چطور tag در Git بسازم؟",
            "answer": "برای ساخت tag از دستور git tag v1.0.0 استفاده کنید. سپس برای ارسال tag به GitHub از git push origin v1.0.0 استفاده کنید.",
            "category": "git",
        },
        {
            "question": "چطور branch محلی را حذف کنم؟",
            "answer": "برای حذف branch محلی از دستور git branch -d branch_name استفاده کنید. اگر branch merge نشده باشد، Git هشدار می‌دهد.",
            "category": "git",
        },
    ]

    df = pd.DataFrame(data)

    output_path = PROCESSED_DIR / "persian_tech_support_dataset.csv"
    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"Dataset created successfully: {output_path}")
    print(f"Number of samples: {len(df)}")
    print("Category counts:")
    print(df["category"].value_counts())


if __name__ == "__main__":
    build_initial_dataset()