from .group import GroupError, GroupAlreadyExists, GroupNotFound, FacultyNotFound

__all__ = [
    'FacultyNotFound',
    'GroupAlreadyExists',
    'GroupError',
    'GroupNotFound',
]


STATUS = {
    GroupNotFound: 404,
    FacultyNotFound: 404,
    GroupAlreadyExists: 409,
}
