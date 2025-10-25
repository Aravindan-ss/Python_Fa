# FastAPI CRUD Microservice with Beanie & MongoDB

A modern, lightweight FastAPI microservice for performing CRUD operations using **MongoDB** as the database and **Beanie ODM** for object modeling.  
This project is designed for scalability, async performance, and clean architecture separation.

---

## Features

FastAPI-based RESTful APIs  
Asynchronous MongoDB access via Beanie  
Pydantic v2 schemas for validation  
Centralized exception handling  
Environment-based configuration  
Logging integrated for startup and runtime events  

---

### Environment Variables

Create a `.env` file in your project root directory with the following keys:

```env
# MongoDB connection string
DATABASE_URL=mongodb://localhost:27017/my_database_name

# Secret key for encryption / JWT / session security
SECRET_KEY=your-secret-key-her
```
