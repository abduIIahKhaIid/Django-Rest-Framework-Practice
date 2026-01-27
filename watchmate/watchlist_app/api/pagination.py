from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination, CursorPagination

class ReviewListPagination(PageNumberPagination):
    page_size = 1
    page_query_param = 'page'
    page_size_query_param = 'page_size'
    max_page_size = 5
    last_page_strings = 'last'

class ReviewListLoPagination(LimitOffsetPagination):
    default_limit = 2
    limit_query_param = 'limit'
    offset_query_param = 'offset'
    max_limit = 5