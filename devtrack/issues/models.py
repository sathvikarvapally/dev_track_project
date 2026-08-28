
# Create your models here.

from abc import ABC, abstractmethod

class BaseEntity(ABC):
    @abstractmethod
    def validate(self):
        pass

    def to_dict(self):
        return {
            key: value
            for key, value in self.__dict__.items()
        }

class Reporter(BaseEntity):
    def __init__(self, id, name, email, team):
        self.id = id
        self.name = name
        self.email = email
        self.team = team


    # python internally creates user details and stores in __dict__ attribute. So we can use that to convert to dict

    # for example let's say we have a user object with id=1, name='sathvik', email=arvapallysathvik@gmail.com , team="backend"

    # now if we call user.to_dict() it will return a dictionary with the user details like this:
    # {'id': 1, 'name': 'sathvik', 'email': 'arvapallysathvik@gmail.com', 'team': 'backend'}
    

    # if user leaves name empty or email without @ then we can raise an error in validate method

    # for example, if we create a user object with an empty name:
    # user = Reporter(id=1, name='', email='arvapallysathvik@gmail.com', team='backend')
    # user.validate()  # This will raise a ValueError
    

    def validate(self):
        if not self.name:
            raise ValueError('Name cannot be empty')
        if '@' not in self.email:
            raise ValueError('Invalid email')


class Issue(BaseEntity):

    def __init__(
        self,
        id,
        title,
        description,
        status,
        priority,
        reporter_id
    ):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.reporter_id = reporter_id

    def validate(self):
        if not self.title:
            raise ValueError('Title cannot be empty')

        allowed_statuses = ['open', 'in_progress', 'resolved', 'closed']

        if self.status not in allowed_statuses:
            raise ValueError('Invalid status')

        allowed_priorities = ['low', 'medium', 'high', 'critical']

        if self.priority not in allowed_priorities:
            raise ValueError('Invalid priority')

    def describe(self):

        return f"{self.title} [{self.priority}]"


class CriticalIssue(Issue):

    def describe(self):

        return f"[URGENT] {self.title} — needs immediate attention"


class LowPriorityIssue(Issue):

    def describe(self):

        return f"{self.title} — low priority, handle when free"



          