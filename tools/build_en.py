"""Builds en/index.html (English) from index.html (Ukrainian).

The Ukrainian page is the source of truth. After editing it, run:
    python tools/build_en.py
If you changed or added Ukrainian text, add its translation to T below; the script
stops and lists any Ukrainian text it couldn't translate, so nothing slips through.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GF = 'href="https://forms.gle/uAZBdsBwxTfS7oZ38" target="_blank" rel="noopener"'

T = {
    # head
    '<html lang="uk">': '<html lang="en">',
    "Refren — домашнє з нотаток уроку за кілька хвилин": "Refren — homework from your lesson notes in minutes",
    "Refren робить із нотаток або запису уроку домашнє завдання, підсумок для учня й картки — і пам'ятає кожного учня. Ви перевіряєте все перед надсиланням.":
        "Refren turns your lesson notes or recording into homework, a student summary and flashcards — and remembers every student. You review everything before it's sent.",
    "Робочий простір для приватних викладачів мов. З пам'яттю про кожного учня.": "A workspace for private language tutors. With a memory of every student.",
    '"uk_UA"': '"en_US"',
    '<meta property="og:url" content="https://app-refren.github.io/">': '<meta property="og:url" content="https://app-refren.github.io/en/">',
    '<link rel="canonical" href="https://app-refren.github.io/">': '<link rel="canonical" href="https://app-refren.github.io/en/">',
    "assets/img/preview-uk.jpg": "assets/img/preview-en.jpg",
    # nav
    "Перейти до змісту": "Skip to content",
    "Refren — на початок": "Refren — back to top",
    "Основна навігація": "Main navigation",
    '<a href="en/index.html" class="lang" hreflang="en" lang="en" aria-label="English version">EN</a>':
        '<a href="../index.html" class="lang" hreflang="uk" lang="uk" aria-label="Українська версія">UA</a>',
    '<a href="en/index.html" hreflang="en" lang="en">English</a>': '<a href="../index.html" hreflang="uk" lang="uk">Українська</a>',
    ">Як це працює<": ">How it works<",
    ">Можливості<": ">Features<",
    ">Приватність<": ">Privacy<",
    ">Команда<": ">Team<",
    ">Контакти<": ">Contact<",
    ">Я бета-тестер<": ">I'm a beta tester<",
    "Стати бета-тестером": "Become a beta tester",
    'aria-label="Меню"': 'aria-label="Menu"',
    # hero
    "Робочий простір для приватних викладачів мов": "A workspace for private language tutors",
    ">Нотатки після уроку<": ">Lesson notes<",
    ">домашнє<": ">homework<",
    ">підсумок<": ">summary<",
    ">картки<": ">flashcards<",
    ">список слів<": ">word list<",
    ">домашнє, підсумок, картки<": ">homework, summary, flashcards<",
    "<em>за кілька хвилин</em>": "<em>in minutes</em>",
    "Refren аналізує урок, оновлює пам'ять про учня й готує матеріали. Ви перевіряєте все, перш ніж учень це побачить.":
        "Refren analyses the lesson, updates its memory of the student and prepares materials. You review everything before the student sees it.",
    "Бета відкрита · Windows і macOS": "Beta is open · Windows and macOS",
    "Нотатки · приклад": "Notes · example",
    "Готово до перевірки": "Ready for review",
    ">Домашнє завдання<": ">Homework<",
    ">Підсумок для учня<": ">Student summary<",
    ">Список слів<": ">Word list<",
    ">Картки Quizlet<": ">Quizlet cards<",
    "Перевірити й надіслати": "Review &amp; send",
    # problem
    "Викладачка ввечері за столом із зошитами й ноутбуком": "A tutor at her desk in the evening with notebooks and a laptop",
    "«Я ненавиджу створювати уроки. Я&nbsp;люблю викладати.»": "“I hate creating lessons. I&nbsp;love teaching.”",
    "Репетитор англійської, ~20 учнів": "English tutor, ~20 students",
    "«Слово записали в чат, але ми до нього так і не повертаємось.»": "“I wrote the word in the chat, but we never go back to them.”",
    "Учень, з інтерв'ю": "Student, from an interview",
    'Урок закінчився.<br>А робота — <span class="accent">ні</span>.': 'The lesson is over.<br>The work <span class="accent">isn\'t</span>.',
    "<small> хв</small>": "<small> min</small>",
    "підготовки до кожного уроку — і ще до години роботи після нього. Неоплачуваної.": "of prep for every lesson — plus up to an hour of work after it. Unpaid.",
    "<small> з 11</small>": "<small> of 11</small>",
    "викладачів працюють понад 2 години на тиждень поза уроками. П'ятеро з них — 5–10 годин.": "tutors work more than 2 hours a week outside lessons. Five of them, 5–10 hours.",
    "<small> з 18</small>": "<small> of 18</small>",
    "уже користуються ШІ. Але ChatGPT не пам'ятає учня — його доводиться описувати з нуля.": "already use AI. But ChatGPT doesn't remember the student — you have to describe them from scratch.",
    "<small> місць</small>": "<small> places</small>",
    "де живе контекст учня: зошит, Word, Notion, Telegram — і голова викладача.": "where a student's context lives: a notebook, Word, Notion, Telegram — and the tutor's head.",
    "Джерело: 8 інтерв'ю з викладачами та анкета реєстрації на бета-тест Refren, 2026.": "Source: 8 interviews with tutors and the Refren beta sign-up survey, 2026.",
    # how
    "Чотири кроки від уроку до домашнього": "Four steps from lesson to homework",
    "Нотатки — основний і найшвидший спосіб. Запис уроку — за бажанням і лише за згодою всіх учасників.": "Notes are the main and fastest way. Recording is optional and only with everyone's consent.",
    "Нотатки й запис уроку → Refren → домашнє завдання": "Lesson notes and recording → Refren → homework",
    "Нотатки або запис": "Notes or recording",
    "Вставте нотатки: лексику, помилки «сказав → правильно», «P:» для вимови. Або запишіть урок у Chrome чи Edge, або завантажте транскрипт.":
        "Paste your notes: vocabulary, mistakes as “said → correct”, “P:” for pronunciation. Or record the lesson in Chrome or Edge, or upload a transcript.",
    "<h3>Аналіз</h3>": "<h3>Analysis</h3>",
    "Refren знаходить справжні помилки, нову лексику, вимову, теми й сильні сторони — і оновлює пам'ять про учня.":
        "Refren finds real mistakes, new vocabulary, pronunciation, topics and strengths — and updates its memory of the student.",
    "<h3>Матеріали</h3>": "<h3>Materials</h3>",
    "Домашнє саме з цього уроку, підсумок для Telegram, список слів, картки Quizlet і speaking cards.":
        "Homework built from this very lesson, a Telegram summary, a word list, Quizlet cards and speaking cards.",
    "Ви перевіряєте": "You review",
    "Редагуйте, створіть заново або натисніть «Надіслати». Жоден матеріал не йде учню без вас.": "Edit, regenerate or press “Send”. Nothing reaches the student without you.",
    # features
    "Усе, що потрібно між уроками": "Everything you need between lessons",
    "Кожен матеріал можна відредагувати вручну, скопіювати з форматуванням Telegram або створити заново з «Приміткою для Refren».":
        "Every material can be edited by hand, copied with Telegram formatting or regenerated with a “Note for Refren”.",
    "Годинник, зошити, картки й ноутбук — усе, що викладач робить між уроками": "A clock, notebooks, cards and a laptop — everything a tutor does between lessons",
    "Домашнє з повторенням": "Homework with spaced review",
    "Вправи з помилок і лексики уроку + 3 слова з минулого уроку та 2 зі старіших.": "Exercises from the lesson's mistakes and vocabulary + 3 words from the previous lesson and 2 from older ones.",
    "<h3>Підсумок для учня</h3>": "<h3>Student summary</h3>",
    "Дружній підсумок, готовий до Telegram.": "A friendly summary, ready for Telegram.",
    "<h3>Список слів</h3>": "<h3>Word list</h3>",
    "Уся нова лексика з перекладами.": "All new vocabulary with translations.",
    "<h3>Картки Quizlet</h3>": "<h3>Quizlet cards</h3>",
    "П'ять форматів: EN → UA, визначення, пропуски та інші.": "Five formats: EN → UA, definitions, gap-fills and more.",
    "Рольові картки на двох: діалог і шпаргалка.": "Role-play cards for two: a dialogue and a cheat sheet.",
    "Запитайте Refren": "Ask Refren",
    "Чат поруч з уроком. Кожну зміну можна скасувати.": "A chat next to the lesson. Every change can be undone.",
    "Дошка прогресу": "Progress board",
    "Теми учня: потребує роботи → покращується → засвоєно.": "Student topics: needs work → improving → mastered.",
    "Учень підключається один раз — і нотатки завжди йдуть правильній людині.": "The student connects once — and notes always reach the right person.",
    # memory + control
    "Викладачка за ноутбуком, поруч картки учнів": "A tutor at a laptop with student cards beside her",
    "Не ще один генератор уроків": "Not just another lesson generator",
    "Refren пам'ятає кожного учня": "Refren remembers every student",
    "Кожен наступний урок враховує попередні: історія навчання, нотатки, лексика, помилки й прогрес — в одному місці.":
        "Each new lesson builds on the previous ones: learning history, notes, vocabulary, mistakes and progress — in one place.",
    ">засвоєно<": ">mastered<",
    ">покращується<": ">improving<",
    ">потребує роботи<": ">needs work<",
    "Приклад. Статус змінюється за реальними уроками: правильно на трьох уроках поспіль — «засвоєно».": "Example. Statuses follow real lessons: correct three lessons in a row means “mastered”.",
    "Викладачка перевіряє матеріали Refren на ноутбуці": "A tutor reviewing Refren materials on a laptop",
    "Ви — головні": "You're in charge",
    "Рішення завжди за вами": "You always decide",
    "Refren готує чернетки. Ви перевіряєте, редагуєте й самі натискаєте «Надіслати».": "Refren prepares drafts. You review, edit and press “Send” yourself.",
    "Нічого не потрапляє до учня автоматично": "Nothing reaches the student automatically",
    "Кожен матеріал можна відредагувати вручну": "Every material can be edited by hand",
    "Будь-яку зміну можна скасувати": "Any change can be undone",
    "Refren не вигадує помилок — лише те, що є в нотатках": "Refren doesn't invent mistakes — only what's in your notes",
    "100% матеріалів спершу бачите ви.": "You see 100% of materials first.",
    # privacy
    "Дані учнів — на вашому комп'ютері": "Student data stays on your computer",
    "Локально й зашифровано": "Local and encrypted",
    "Дані зберігаються на вашому комп'ютері з шифруванням AES-256 і видаляються на ваш запит.": "Data is stored on your computer with AES-256 encryption and deleted at your request.",
    "<h3>Без імен</h3>": "<h3>No names</h3>",
    "Імена прибираються перед тим, як текст іде до ШІ. Провайдери нічого не зберігають і не навчаються на ваших даних.":
        "Names are removed before text goes to the AI. Providers store nothing and don't train on your data.",
    "Без реклами й трекінгу": "No ads, no tracking",
    "Жодної аналітики. Нічого не надсилається команді Refren.": "No analytics. Nothing is sent to the Refren team.",
    "Нотатки за замовчуванням": "Notes by default",
    "Запис уроку вмикається лише за вашим бажанням і за згодою всіх учасників.": "Lesson recording turns on only when you choose and with everyone's consent.",
    # team + contact
    "Ми будуємо Refren разом із викладачами, які його тестують.": "We're building Refren together with the tutors who test it.",
    "Вікторія": "Victoria",
    "Марія": "Maria",
    "Адріана": "Adriana",
    "Викладачка англійської. Продукт і бізнес.": "English teacher. Product and business.",
    "Розробка, ШІ та дизайн продукту.": "Development, AI and product design.",
    "SMM і маркетинг. Instagram і спільнота.": "SMM and marketing. Instagram and community.",
    "Викладачка тримає картку з логотипом Refren": "A tutor holding a card with the Refren logo",
    "<b>Бета-тест відкритий.</b> Ваші відгуки формують продукт.": "<b>The beta is open.</b> Your feedback shapes the product.",
    "Напишіть нам": "Write to us",
    "Маєте питання про Refren чи пропозицію? Відповімо особисто.": "Have a question about Refren or a proposal? We'll reply personally.",
    ">Тема<": ">Topic<",
    "Питання про Refren": "Question about Refren",
    "Мовна школа / співпраця": "Language school / partnership",
    ">Інше<": ">Other<",
    ">Ім'я<": ">Name<",
    ">Повідомлення<": ">Message<",
    "Наприклад: викладаю англійську онлайн, 12 учнів": "For example: I teach English online, 12 students",
    ">Сайт<": ">Website<",
    ">Надіслати<": ">Send<",
    "Або: ": "Or: ",
    # faq
    "Часті запитання": "Frequently asked questions",
    "Чи обов'язково записувати урок?": "Do I have to record the lesson?",
    "Ні. Основний режим — ваші нотатки після уроку: це найшвидше й працює на будь-якому ноутбуці. Запис — лише за бажанням і зі згодою всіх учасників.":
        "No. The main mode is your notes after the lesson: it's the fastest and works on any laptop. Recording is optional and only with everyone's consent.",
    "Чи надсилає Refren щось учням сам?": "Does Refren send anything to students on its own?",
    "Ніколи. Refren готує чернетки, а ви перевіряєте, редагуєте й самі натискаєте «Надіслати».": "Never. Refren prepares drafts; you review, edit and press “Send” yourself.",
    "Де зберігаються дані учнів?": "Where is student data stored?",
    "На вашому комп'ютері, у зашифрованому вигляді. Без реклами й аналітики; нічого не надсилається команді Refren.": "On your computer, encrypted. No ads or analytics; nothing is sent to the Refren team.",
    "На яких комп'ютерах працює Refren?": "Which computers does Refren run on?",
    "Windows і macOS. Для запису уроку потрібні Chrome або Edge і навушники.": "Windows and macOS. Recording a lesson needs Chrome or Edge and headphones.",
    "Що буде, якщо ШІ недоступний?": "What if the AI is unavailable?",
    "Refren перейде в базовий режим: вбудований аналізатор нотаток усе одно створить урок. Коли ШІ знову доступний, уроки оновляться автоматично.":
        "Refren switches to basic mode: the built-in notes analyser still creates the lesson. When the AI is back, lessons update automatically.",
    "Як отримати доступ до бета-версії?": "How do I get access to the beta?",
    f"Заповніть <a {GF}>анкету бета-тестера</a>. Ми надішлемо вам пароль особисто — після входу можна завантажити Refren і переглянути інструкцію.":
        f"Fill in the <a {GF}>beta tester form</a>. We'll send you the password personally; after logging in you can download Refren and read the guide.",
    # footer
    "Refren робить викладача сильнішим, а викладання — людським.": "Refren makes the tutor stronger and teaching more human.",
    "Посилання у футері": "Footer links",
    "Вхід для бета-тестерів": "Beta tester login",
    "Зроблено в Україні": "Made in Ukraine",
}

# Ukrainian text that should stay as it is on the English page.
KEEP = ["Українська версія", "Українська", "дедлайн"]

src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
out = src
for ua in sorted(T, key=len, reverse=True):  # longest first, so phrases win over words inside them
    if ua not in out:
        sys.exit(f"Not found in index.html (text changed?): {ua[:80]}")
    out = out.replace(ua, T[ua])

# Paths: the English page lives one folder down.
out = re.sub(r'(href|src)="(assets|css|js)/', r'\1="../\2/', out)

left = re.sub("|".join(map(re.escape, KEEP)), "", out)
missing = sorted(set(re.findall(r"[^<>\"]*[\u0400-\u04FF][^<>\"]*", left)))
if missing:
    print("Untranslated Ukrainian text, add it to T:")
    for m in missing:
        print("  ", m.strip()[:100])
    sys.exit(1)

os.makedirs(os.path.join(ROOT, "en"), exist_ok=True)
open(os.path.join(ROOT, "en", "index.html"), "w", encoding="utf-8").write(out)
print("wrote en/index.html")
