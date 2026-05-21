class GroupError(Exception):
    ...


class GroupNotFound(GroupError):
    ...


class GroupAlreadyExists(GroupError):
    ...


class FacultyNotFound(GroupError):
    ...
