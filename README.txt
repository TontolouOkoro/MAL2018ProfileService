# ProfileService

A RESTful microservice developed using Python, FastAPI and Microsoft SQL Server. The application provides API endpoints for managing user profile data.

## Prerequisites

Before running this project, install:

- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [Microsoft SQL Server](https://www.microsoft.com/en-us/sql-server/sql-server-downloads)
- [SQL Server Management Studio (SSMS)](https://learn.microsoft.com/en-us/ssms/install/install)

Visual Studio Code and a local Python installation are not required.

## Project Structure

```text
ProfileService/
├── App/
│   ├── main.py
│   └── database_connection.py
├── database/
│   └── ProfileService.bak
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## 1. Restore the Database

The database backup is provided in:

`database/ProfileService.bak`

1. Open SQL Server Management Studio (SSMS).
2. Connect to your local SQL Server instance.
3. Right-click **Databases**.
4. Select **Restore Database**.
5. Select **Device** as the source.
6. Browse to `database/ProfileService.bak`.
7. Select the backup file.
8. Click **OK** to restore the database.

The restored database should be named:

`ProfileService`

## 2. Configure SQL Server

The application connects to SQL Server running on the host computer.

Configure SQL Server as follows:

1. Enable TCP/IP in SQL Server Configuration Manager.
2. Set the TCP port to `1433`.
3. Restart the SQL Server service.
4. Enable SQL Server Authentication (Mixed Mode).
5. Create a SQL login with access to the `ProfileService` database.

The login must have the necessary permissions to execute the application's database operations.

## 3. Configure Environment Variables

Create a `.env` file in the project root directory.

Use the following configuration:

```env
DB_SERVER=host.docker.internal,1433
DB_NAME=ProfileService
DB_USER=FastAPI_User
DB_PASSWORD=your_sql_password
```

Replace `your_sql_password` with the password for your SQL Server login.

**Important:** Do not share or commit your `.env` file.

## 4. Run the Application

1. Ensure Docker Desktop is running.
2. Open a terminal in the project directory.
3. Run the following command:

```powershell
docker compose up --build
```

Docker will build the application image and start the FastAPI container.

## 5. Access the API

Once the container has started, access the interactive Swagger documentation:

http://localhost:8000/docs

The API can also be accessed at:

http://localhost:8000

## 6. Stop the Application

To stop and remove the application container, run:

```powershell
docker compose down
```

## 7. Troubleshooting

### Database connection failed

Check that:

- SQL Server is running.
- TCP/IP is enabled.
- SQL Server is listening on port `1433`.
- The database has been restored successfully.
- The SQL login and password are correct.
- The login has the necessary database permissions.

### Docker cannot connect to SQL Server

Ensure the connection string uses:

`host.docker.internal,1433`

Do not use `localhost` as the SQL Server address inside the Docker container.

### Port 8000 is already in use

Stop the application using port 8000 or change the port mapping in `docker-compose.yml`.

---

## Technologies Used

- Python
- FastAPI
- Microsoft SQL Server
- pyodbc
- Docker
- Docker Compose