from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="Bai Tập thực hành 01",
    version="1.0.0"
)

class CoursesSchema(BaseModel):
    code: str
    name: str
    duration: int = Field(..., gt=0)
    fee: int = Field(..., ge=0)


courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

@app.post("/courses", tags=["Courses"])
def add_student(student: CoursesSchema):
    for value in courses:
        if value.get("code") == student.code:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Đã tồn tại mã khóa học này rồi!"
            )
        
    new_student = {
        "id": len(courses) + 1,
        "code": student.code,
        "name": student.name,
        "duration": student.duration,
        "fee": student.fee
    }
    courses.append(new_student)

    return {
        "status_code": 201,
        "message": "Thêm thành công khóa học",
        "data": new_student
    }


@app.get("/courses", tags=['Courses'])
def get_all_students():
    if not courses:
        raise HTTPException(
            status_code=status.HTTP_204_NO_CONTENT,
            detail="Hiện tại chưa có khóa học nào!"
        )
    
    return {
        "status_code": 200,
        "message": "Lấy toàn bộ danh sách sinh viên thành công!",
        "data": courses
    }

@app.get("/courses/{courses_id}", tags=["Courses"])
def get_courses_id(courses_id: str):
    for value in courses:
        if value.get("code") == courses_id:
            return {
                "status_code": 200,
                "message": "Lấy chi tiết khóa học thành công!",
                "data": value
            }
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
        
@app.put("/courses/{courses_id}", tags=["Courses"])
def update_courses_id(courses_id: str, payload: CoursesSchema):
    course = next((course for course in courses if course.get("code") == courses_id), None)

    if course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    
    course["code"] = payload.code
    course["name"] = payload.name
    course["duration"] = payload.duration
    course["fee"] = payload.fee

    return {
        "status_code": 200,
        "message": "Cập nhật thành công khóa học!",
        "data": course
    }

@app.delete("/courses/{courses_id}", tags=["Courses"])
def update_courses_id(courses_id: str):
    course = next((course for course in courses if course.get("code") == courses_id), None)

    if course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    
    courses.remove(course)

    return {
        "status_code": 200,
        "message": "Xóa thành công khóa học!",
        "data": course
    }

@app.get("/courses/search/", tags=["Courses"])
def search_courses(keyword: str = None,
                   max_fee: float = float("inf"),
                   min_fee: int = 0
):
    result = courses
    if keyword:
        result = [rsl for rsl in result if (keyword.lower() in rsl.get("name").lower()) or (keyword.lower() in rsl.get("code").lower())]

    result = [rsl for rsl in result if min_fee <= rsl.get("fee") <= max_fee]

    return result