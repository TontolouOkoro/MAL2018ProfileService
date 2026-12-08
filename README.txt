#MAL2018 ProfileService

A microserver developed using Python, FastAPI and using Microsoft SQL Server to store user data in a database. The application includes API endpoints for managing user profile data.


# Before running this project:

Please ensure that you have installed the following:

- Docker Desktop - (https://www.docker.com/products/docker-desktop/)
- Microsoft SQL Server - (https://www.microsoft.com/en-us/sql-server/sql-server-downloads)
- SQL Server Management Studio (SSMS) - (https://learn.microsoft.com/en-us/ssms/install/install)

# Project Structure

ProfileService/
├── App/
│   ├── main.py
│   └── database_connection.py
├── database/
│   └── ProfileService.bak
├── .env
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md


Steps to setup:

### 1. Restore the Database

The database backup is provided in:

"database/ProfileService.bak"

1. Open SQL Server Management Studio (SSMS).
2. Connect to your local SQL Server instance.
3. Right-click "Databases".
4. Select "Restore Database".
5. Select "Device" as the source.
6. Browse and find "database/ProfileService.bak".
7. Select the backup file.
8. Click "OK" to restore the database.

The restored database should be named:

"ProfileService"

### 2. Configure SQL Server

The application connects to SQL Server running on the host computer.

Configure SQL Server as follows:

1. Enable TCP/IP in SQL Server Configuration Manager.
2. Set the TCP port to `1433`.
3. Restart the SQL Server service.
4. Enable SQL Server Authentication (Mixed Mode).
5. Create a SQL login with access to the `ProfileService` database.

The login must have the necessary permissions to execute the application's database operations.

### 3. Configure Environment Variables

Create a ".env" file by copying the example file and renaming it in the project root directory.

Use the following configuration:

DB_SERVER=host.docker.internal,1433
DB_NAME=ProfileService
DB_USER=TestUser
DB_PASSWORD=your_sql_password <--replace the password with your own

### 4. Run the Application

1. Ensure Docker Desktop is running.
2. Open a terminal in the project directory.
3. Run the following command into the windows powershell:

"docker compose up --build"


Docker will build the application image and start the FastAPI container.

### 5. Access the API

Once the container has started, access the interactive Swagger documentation:

http://localhost:8000/docs

The API can also be accessed at:

http://localhost:8000

### 6. Stop the Application

To stop and remove the application container, open the windows powershell again and run:

"docker compose down"

## 7. Troubleshooting

in the case where the Database connection failed

Check that:

- SQL Server is running.
- TCP/IP is enabled.
- SQL Server is listening on port "1433".
- The database has been restored successfully.
- The SQL login and password are correct.
- The login has the necessary database permissions.

### things used

- Python
- FastAPI
- Microsoft SQL Server
- pyodbc
- Docker
- Docker Compose
