1. Clone the repository
2. Create a `.env` file in the root:
   ```ini
   SECRET_KEY=your-secret-key
   DATABASE_URL=sqlite:///./familycloud.db
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Initialize migrations:
   ```bash
   alembic upgrade head
   ```
5. Run the server:
   ```bash
   uvicorn app.main:app --reload
   ```

## API Endpoints
- **POST** `/auth/register`         → Register a new user
- **POST** `/auth/token`            → Login and get JWT token
- **POST** `/files/upload`          → Upload a file (requires auth)
- **GET**  `/files/list`            → List your files (requires auth)
- **GET**  `/files/download/{id}`   → Download a file by ID (requires auth)
- **POST** `/folders`               → Create a new folder (requires auth)
- **GET**  `/folders/{id}/contents` → List files & subfolders in a folder
- **POST** `/shares`                → Share a file or folder with another user