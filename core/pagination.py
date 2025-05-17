from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger


def paginate_objects(request, objects, per_page=10):
    """
    Paginate objects with error handling
    
    Args:
        request: HTTP request object
        objects: QuerySet or list of objects to paginate
        per_page: Number of objects per page
    
    Returns:
        Tuple of (paginator, page, objects_page, is_paginated)
    """
    paginator = Paginator(objects, per_page)
    page = request.GET.get('page', 1)
    
    try:
        objects_page = paginator.page(page)
    except PageNotAnInteger:
        # If page is not an integer, deliver first page
        objects_page = paginator.page(1)
    except EmptyPage:
        # If page is out of range, deliver last page
        objects_page = paginator.page(paginator.num_pages)
    
    is_paginated = objects_page.has_other_pages()
    
    return (paginator, page, objects_page, is_paginated) 