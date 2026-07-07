# OutfitAI

OutfitAI is a premium smart wardrobe and outfit planning web application built with Flask, SQLAlchemy, Flask-Login, Bootstrap 5, and Chart.js.

## Features
- Authentication: login, register, forgot password, logout
- Wardrobe: upload, manage, search, filter, sort, paginate clothing items
- Categories: built-in and custom categories
- Outfit planner: create, edit, duplicate, favorite, share outfits
- Calendar: weekly and monthly outfit calendar
- Favorites: clothes, outfits, and brands
- Analytics: charts and summaries
- Premium UI: dark mode, glassmorphism, animated visuals, responsive layout

## Setup
1. Create a MySQL database named `outfitai`.
2. Update `.env` with your MySQL credentials.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Initialize the database:
   ```bash
   flask db init
   flask db migrate -m "initial"
   flask db upgrade
   flask seed
   ```
5. Run the app:
   ```bash
   python app.py
   ```

## MySQL Notes
If you prefer to use the provided SQL schema directly in MySQL Workbench, run the statements in [database/schema.sql](database/schema.sql).
