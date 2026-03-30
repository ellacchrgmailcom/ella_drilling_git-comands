פרויקט לימוד Git - סיכום פקודות
commands = {
    "git init": "יצירת מאגר חדש",
    "git add": "הוספת קבצים למעקב",
    "git commit": "שמירת שינויים (חתימה)",
    "git push": "העלאה לענן (GitHub)",
    "git pull": "משיכת עדכונים מהענן",
    "git status": "בדיקת מצב הפרויקט"
}

print("--- סיכום פקודות Git שלמדתי היום ---")
for cmd, desc in commands.items():
    print(f"הפקודה: {cmd} | תפקיד: {desc}")

print("\nבוצע בהצלחה!")