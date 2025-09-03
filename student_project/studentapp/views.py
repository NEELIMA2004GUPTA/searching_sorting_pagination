from django.http import JsonResponse
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Student

def student_list_api(request):
  

    # Get query params
    search_query = request.GET.get('q', '')         # search text
    sort_by = request.GET.get('sort', 'name')       # default sort by name
    page_number = request.GET.get('page', 1)        # default page 1

    # Searching
    students = Student.objects.all()
    if search_query:
        students = students.filter(
            Q(name__icontains=search_query) |
            Q(course__icontains=search_query)
        )

    # Sorting
    students = students.order_by(sort_by)

    # Pagination
    paginator = Paginator(students, 5)  # 5 per page
    page_obj = paginator.get_page(page_number)

    # Serialize data
    student_data = [
        {"id": s.id, "name": s.name, "age": s.age, "course": s.course}
        for s in page_obj
    ]

    # Return JSON response
    return JsonResponse({
        "students": student_data,
        "page": page_obj.number,
        "total_pages": paginator.num_pages,
        "total_students": paginator.count,
        "has_next": page_obj.has_next(),
        "has_previous": page_obj.has_previous(),
    })
