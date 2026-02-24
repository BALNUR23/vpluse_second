"""
Запуск: python seed_data.py
Заполняет БД начальными данными: отделы, должности, 5 тестовых пользователей.
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'vpluse.settings')
django.setup()

from accounts.models import User, Department, Position
from content.models import Regulation, Instruction
from schedules.models import WorkSchedule, Holiday
from onboarding.models import OnboardingProgram, OnboardingDay

print("🌱 Заполняем базу данных...")

# ── Отделы ───────────────────────────────────────────────────────────────────
depts_data = [
    'Разработка', 'Отдел маркетинга', 'Отдел холодных продаж',
    'HR', 'Управление', 'Логистика', 'ОКК'
]
depts = {}
for name in depts_data:
    d, _ = Department.objects.get_or_create(name=name)
    depts[name] = d
print(f"  ✅ Отделы: {len(depts)}")

# ── Должности ────────────────────────────────────────────────────────────────
positions_data = [
    ('Frontend-разработчик', 'Разработка'),
    ('Backend-разработчик', 'Разработка'),
    ('Стажёр', 'Разработка'),
    ('SMM-специалист', 'Отдел маркетинга'),
    ('Проект-менеджер', 'Отдел маркетинга'),
    ('Менеджер продаж', 'Отдел холодных продаж'),
    ('HR-менеджер', 'HR'),
    ('Руководитель отдела', 'Управление'),
    ('Суперадминистратор', 'Управление'),
]
positions = {}
for name, dept_name in positions_data:
    p, _ = Position.objects.get_or_create(name=name, defaults={'department': depts[dept_name]})
    positions[name] = p
print(f"  ✅ Должности: {len(positions)}")

# ── Пользователи ─────────────────────────────────────────────────────────────
users_data = [
    dict(username='alexey', first_name='Алексей', last_name='Петров',
         email='alex.p@vpluse.kg', role='intern', password='1234',
         dept='Разработка', pos='Стажёр', phone='+996 555 123 456', telegram='@alex_petrov'),
    dict(username='aibek', first_name='Айбек', last_name='Усупов',
         email='aibek.u@vpluse.kg', role='employee', password='1234',
         dept='Отдел холодных продаж', pos='Менеджер продаж', phone='+996 700 200 300', telegram='@aibek_u'),
    dict(username='sultan', first_name='Максат', last_name='Султаналиев',
         email='sultan.m@vpluse.kg', role='projectmanager', password='1234',
         dept='Отдел маркетинга', pos='Проект-менеджер', phone='+996 999 555 194', telegram='@sultan_m'),
    dict(username='ivan', first_name='Иван', last_name='С.',
         email='ivan.s@vpluse.kg', role='admin', password='1234',
         dept='Управление', pos='Руководитель отдела', phone='+996 555 200 100', telegram='@ivan_sales'),
    dict(username='maria', first_name='Мария', last_name='К.',
         email='maria.k@vpluse.kg', role='superadmin', password='1234',
         dept='Управление', pos='Суперадминистратор', phone='+996 555 600 500', telegram='@maria_k',
         is_staff=True, is_superuser=True),
]
for u_data in users_data:
    if not User.objects.filter(username=u_data['username']).exists():
        user = User(
            username=u_data['username'],
            first_name=u_data['first_name'],
            last_name=u_data['last_name'],
            email=u_data['email'],
            role=u_data['role'],
            department=depts.get(u_data['dept']),
            position=positions.get(u_data['pos']),
            phone=u_data.get('phone', ''),
            telegram=u_data.get('telegram', ''),
            is_staff=u_data.get('is_staff', False),
            is_superuser=u_data.get('is_superuser', False),
        )
        user.set_password(u_data['password'])
        user.save()
        print(f"  👤 Создан: {user.username} ({user.get_role_display()})")
    else:
        print(f"  ⏩ Уже существует: {u_data['username']}")

# ── Графики работы ───────────────────────────────────────────────────────────
schedules_data = [
    dict(name='5/2 Стандарт', work_days=['mon','tue','wed','thu','fri'],
         start_time='09:00', end_time='18:00', break_minutes=60),
    dict(name='5/2 Ранний', work_days=['mon','tue','wed','thu','fri'],
         start_time='08:00', end_time='17:00', break_minutes=60),
    dict(name='6/1 Суббота', work_days=['mon','tue','wed','thu','fri','sat'],
         start_time='09:00', end_time='18:00', break_minutes=60),
]
for s in schedules_data:
    WorkSchedule.objects.get_or_create(name=s['name'], defaults=s)
print(f"  ✅ Графики работы: {len(schedules_data)}")

# ── Праздники 2025-2026 ──────────────────────────────────────────────────────
holidays = [
    ('2025-01-01', "Новый год", 2025), ('2025-01-07', "Рождество", 2025),
    ('2025-02-23', "День защитника", 2025), ('2025-03-08', "8 Марта", 2025),
    ('2025-03-21', "Нооруз", 2025), ('2025-05-01', "День труда", 2025),
    ('2025-05-05', "День Конституции", 2025), ('2025-08-31', "День независимости", 2025),
    ('2025-11-07', "День Октябрьской революции", 2025),
    ('2026-01-01', "Новый год", 2026), ('2026-01-07', "Рождество", 2026),
    ('2026-03-08', "8 Марта", 2026), ('2026-03-21', "Нооруз", 2026),
    ('2026-05-01', "День труда", 2026), ('2026-08-31', "День независимости", 2026),
]
for date, name, year in holidays:
    Holiday.objects.get_or_create(date=date, defaults={'name': name, 'year': year})
print(f"  ✅ Праздники: {len(holidays)}")

# ── Регламенты ───────────────────────────────────────────────────────────────
regs_data = [
    ('Корпоративная культура', 'Ценности и нормы поведения в компании', 'pdf', 'Для всех сотрудников'),
    ('Регламент менеджера продаж', 'Обязанности и KPI менеджера', 'pdf', 'Отдел холодных продаж'),
    ('Инструкция по онбордингу', 'Порядок прохождения онбординга', 'docx', None),
    ('Должностная инструкция SMM', 'Обязанности SMM-специалиста', 'pdf', 'Отдел маркетинга'),
]
admin_user = User.objects.filter(role='superadmin').first()
for title, desc, dtype, dept_name in regs_data:
    dept = depts.get(dept_name) if dept_name else None
    Regulation.objects.get_or_create(title=title, defaults={
        'description': desc, 'doc_type': dtype,
        'department': dept, 'author': admin_user
    })
print(f"  ✅ Регламенты: {len(regs_data)}")

# ── FAQ/Инструкции ───────────────────────────────────────────────────────────
faqs = [
    ('Как изменить профиль?', 'Перейдите в Профиль → Персональные данные → Сохранить.', 'Профиль', 1),
    ('Как отправить отчёт?', 'Онбординг → выберите день → заполните поля → Отправить.', 'Онбординг', 2),
    ('Как посмотреть регламент?', 'Регламенты → найдите документ → кнопка Открыть/Скачать.', 'Регламенты', 3),
    ('Как связаться с HR?', 'Используйте форму Обратной связи или напишите в Telegram HR-менеджеру.', 'Контакты', 4),
]
for question, answer, category, order in faqs:
    Instruction.objects.get_or_create(question=question, defaults={
        'answer': answer, 'category': category, 'order': order
    })
print(f"  ✅ FAQ: {len(faqs)}")

# ── Программа онбординга ─────────────────────────────────────────────────────
prog, created = OnboardingProgram.objects.get_or_create(
    name='Стандартная программа (5 дней)',
    defaults={'department': depts.get('Разработка'), 'is_active': True}
)
if created:
    days = [
        (1, 'Знакомство с компанией', 'Первый день', ['Изучить историю компании', 'Познакомиться с командой']),
        (2, 'Рабочие инструменты', 'Настройка', ['Установить ПО', 'Получить доступы', 'Ознакомиться с CRM']),
        (3, 'Регламенты и процессы', 'Изучение', ['Прочитать корп. культуру', 'Изучить регламент отдела']),
        (4, 'Первые задачи', 'Практика', ['Выполнить тестовое задание', 'Отправить отчёт руководителю']),
        (5, 'Итоги онбординга', 'Финал', ['Пройти тест', 'Встреча с HR', 'Подписать документы']),
    ]
    for num, title, stage, goals in days:
        OnboardingDay.objects.create(
            program=prog, day_number=num, title=title, stage=stage, goals=goals
        )
    print(f"  ✅ Программа онбординга с {len(days)} днями создана")
else:
    print("  ⏩ Программа онбординга уже существует")

print("\n🎉 База данных заполнена успешно!")
print("\nТестовые аккаунты (пароль для всех: 1234):")
print("  alexey  — Стажёр")
print("  aibek   — Сотрудник")
print("  sultan  — Проект-менеджер")
print("  ivan    — Администратор")
print("  maria   — Суперадминистратор")
