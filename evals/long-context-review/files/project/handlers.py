from utils import paginate


def list_users(users, page_size=20):
    return paginate(users, page_size)
