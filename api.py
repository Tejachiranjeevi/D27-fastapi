# from fastapi import FastAPI
# from db1 import connection
# from pyd import Emp_model,update_emp

# app=FastAPI()

# @app.get("/")
# def index():
#     return {"msg": "welecome to fastapi"}

# #get ALL

# @app.get("/all_emp")
# def get_all():
#     cursor=connection.cursor()
#     cursor.execute("select * from emp")
#     data=cursor.fetchall()
#     cursor.close()
#     return {"emp":data}

# @app.get("/sinle_emp/{emp_id}")
# def get_single_epm(emp_id:int):
#     cursor=connection.cursor()
#     cursor.execute(
#         "select* from emp where emp_id=%s",
#                    (emp_id,)
#     )
#     data=cursor.fetchone()
#     cursor.close()
#     return {"emp":data}


# @app.post("/created_new_data")
# def add_users(emp:Emp_model):
#     emp=emp.model_dump()
#     cursor=connection.cursor()
#     cursor.execute(
#         """insert into emp 
#         (emp_id,name,salary,dep,mobile) values 
#         (%s,%s,%s,%s,%s)""",
#         (emp["emp_id"],
#         emp["name"],
#         emp["salary"],
#         emp["dep"],
#         emp["mobile"])
#     )
#     connection.commit()
#     cursor.close()
#     return {"msg":"employe added successfully"}

# @app.patch("/update_dt")
# def update_all_details(emp: update_emp):
#     emp = emp.model_dump(exclude_unset=True)

#     cursor = connection.cursor()
#     cursor.execute(
#         """
#         UPDATE emp
#         SET name=COALESCE(%s, name),
#             salary=COALESCE(%s, salary),
#             dep=COALESCE(%s, dep),
#             mobile=COALESCE(%s, mobile)
#         WHERE emp_id=%s
#         """,
#         (
#             emp.get("name"),
#             emp.get("salary"),
#             emp.get("dep"),
#             emp.get("mobile"),
#             emp["emp_id"]
#         )
#     )

#     connection.commit()
#     cursor.close()

#     return {"msg": "Employee updated successfully"}

# @app.put("/update_all")
# def update_det(emp:Emp_model):
#     cursor=connection.cursor()
#     cursor.execute(
#         """update emp set name=%s,
#         salary=%s,dep=%s,mobile=%s 
#         where emp_id=%s""",
#         (emp.name,
#          emp.salary,
#          emp.dep,
#          emp.mobile,
#          emp.emp_id)
#     )
#     connection.commit()
#     cursor.close()
#     return {"msg":"empdatails upd successfully"}
    



# @app.delete("/delete_emp/{emp_id}")
# def delete_emp(emp_id: int):
#     cursor = connection.cursor()
#     cursor.execute(
#         "DELETE FROM emp WHERE emp_id=%s",
#         (emp_id,)
#     )
#     connection.commit()
#     cursor.close()
#     return {"msg": "Employee deleted successfully"}





from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from psycopg2.extras import RealDictCursor
from main1 import get_connection
from pyd import Emp_model, update_emp

import cloudinary.uploader
import cloud

app = FastAPI()


@app.get("/")
def index():
    return {"msg": "Welcome to FastAPI PostgreSQL"}


# GET ALL EMPLOYEES
@app.get("/all_emp")
def get_all():
    connection = get_connection()
    try:
        cursor = connection.cursor(cursor_factory=RealDictCursor)
        cursor.execute("SELECT * FROM emp")
        data = cursor.fetchall()
        cursor.close()
        return {"emp": data}
    finally:
        connection.close()


# GET SINGLE EMPLOYEE
@app.get("/single_emp/{emp_id}")
def get_single_emp(emp_id: int):
    connection = get_connection()
    try:
        cursor = connection.cursor(cursor_factory=RealDictCursor)
        cursor.execute(
            "SELECT * FROM emp WHERE emp_id=%s",
            (emp_id,)
        )
        data = cursor.fetchone()
        cursor.close()

        if data is None:
            raise HTTPException(status_code=404, detail="Employee not found")

        return {"emp": data}
    finally:
        connection.close()


# POST - INSERT
# @app.post("/created_new_data")
# POST - INSERT EMPLOYEE WITH IMAGE

@app.post("/created_new_data")
def add_users(
    emp_id: int = Form(...),
    name: str = Form(...),
    salary: float = Form(...),
    dep: str = Form(...),
    mobile: str = Form(...),
    file: UploadFile = File(...)
):
    emp = Emp_model(
        emp_id=emp_id,
        name=name,
        salary=salary,
        dep=dep,
        mobile=mobile
    )
    connection = get_connection()

    try:
        result = cloudinary.uploader.upload(
            file.file,
            folder="employees"
        )
        image_url = result["secure_url"]
        print("Cloudinary Result:", result)
        print("Image URL:", image_url)
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO emp
            (emp_id, name, salary, dep, mobile, image_url)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
                emp.emp_id,
                emp.name,
                emp.salary,
                emp.dep,
                emp.mobile,
                image_url
            )
        )
        connection.commit()
        cursor.close()
        return {
            "msg": "Employee added successfully",
            "image_url": image_url
        }
    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
        file.file.close()


# PATCH - PARTIAL UPDATE
# PATCH - PARTIAL UPDATE WITH IMAGE

@app.patch("/update_dt")
def update_all_details(
    emp_id: int = Form(...),
    name: str = Form(None),
    salary: float = Form(None),
    dep: str = Form(None),
    mobile: str = Form(None),
    file: UploadFile = File(None)
):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        image_url = None

        # Upload image if provided
        if file is not None:
            result = cloudinary.uploader.upload(
                file.file,
                folder="employees"
            )
            image_url = result["secure_url"]

        cursor.execute(
            """
            UPDATE emp
            SET name = COALESCE(%s, name),
                salary = COALESCE(%s, salary),
                dep = COALESCE(%s, dep),
                mobile = COALESCE(%s, mobile),
                image_url = COALESCE(%s, image_url)
            WHERE emp_id = %s
            """,
            (
                name,
                salary,
                dep,
                mobile,
                image_url,
                emp_id
            )
        )
        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )
        connection.commit()
        cursor.close()
        return {
            "msg": "Employee details updated successfully"
        }
    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
        if file is not None:
            file.file.close()


# PUT - COMPLETE UPDATE
@app.put("/update_all")
def update_det(emp: Emp_model):
    connection = get_connection()
    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE emp
            SET name=%s, salary=%s, dep=%s, mobile=%s
            WHERE emp_id=%s
            """,
            (emp.name, emp.salary, emp.dep, emp.mobile, emp.emp_id)
        )

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Employee not found")

        connection.commit()
        cursor.close()
        return {"msg": "Employee details updated successfully"}
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


# DELETE
@app.delete("/delete_emp/{emp_id}")
def delete_emp(emp_id: int):
    connection = get_connection()
    cursor=None
    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM emp WHERE emp_id=%s",
            (emp_id,)
        )

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Employee not found")

        connection.commit()
        cursor.close()
        return {"msg": "Employee deleted successfully"}
    except Exception:
        connection.rollback()
        raise
    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

