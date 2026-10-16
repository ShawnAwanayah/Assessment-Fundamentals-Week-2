from datetime import date

today = date.today()


class Trainee:
    """Individual on the graduate programme"""

    def __init__(self, name: str, email: str, d_o_b: date, assessments=None):
        """ Constructor function initialisng the name, email,
        date of birth and assessments completed for a trainee"""
        self.name = name
        self.email = email
        self.date_of_birth = d_o_b
        self.assessments = assessments if assessments else []

    def get_age(self) -> int:
        ''' Caluclates a person's age from their date of birth'''
        age = today.year - self.date_of_birth.year
        if self.date_of_birth.year > today.year:
            raise ValueError("Not a viable date of birth")
        elif self.date_of_birth.year == today.year and self.date_of_birth.month > today.month:
            raise ValueError("Not a viable date of birth")
        elif self.date_of_birth.year == today.year and self.date_of_birth.month == today.month and self.date_of_birth.day > today.day:
            raise ValueError("Not a viable date of birth")
        if self.date_of_birth.month > today.month:
            age -= 1
        elif self.date_of_birth.month >= today.month and self.date_of_birth.day > today.day:
            age -= 1
        return age

    def add_assessment(self, assessment: Assessment) -> None:
        """ Adds an assessment to a Trainee's
        list of completed assessment"""
        if not isinstance(assessment, Assessment):
            raise TypeError("This is not an assessment")
        self.assessments.append(assessment)

    def get_assessment(self, name: str) -> Assessment:
        """Gets an assessment from the Trainee's list
         of completed assessments"""
        if not isinstance(name, str):
            raise TypeError("The name must be in a string")
        for exam in self.assessments:
            if exam.name.lower() == name.lower():
                return exam
        raise ValueError("There is no assessment with this name")

    def get_assessment_of_type(self, type: str) -> list[Assessment]:
        """ Returns a list if a specific type of assessment"""
        if not isinstance(type, str):
            raise TypeError("The type must be in a string")
        type_exams = {"multiple-choice": MultipleChoiceAssessment,
                      'technical': TechnicalAssessment,
                      'presentation': PresentationAssessment}
        num_exams = []
        assessment_type = type_exams[type]
        for exam in self.assessments:
            if isinstance(exam, assessment_type):
                num_exams.append(exam)
        return num_exams


class Assessment:
    """ Exam results for a subject"""

    def __init__(self, name: str, type: str, score: float):
        """ Constructor function initialising the name of an assessment,
        the type and the score in which a trainee recieved"""
        self.name = name
        self.type = type
        self.score = score
        if not 0 <= self.score <= 100:
            raise ValueError("Not a valid score")

    def calculate_score(self):
        ''' Returns the score to help calculate the different
        weighted scores for the types of assessment'''
        return self.score


class MultipleChoiceAssessment(Assessment):
    """Multiple choice assessment results for a topic """

    def __init__(self, name, score):
        """Constructor function initialises the name and score
        of the assessment from the super class Assessment
        for multiple choice assessments"""
        super().__init__(name, type, score)

    def calculate_score(self):
        """Caluculates the score of an assessment,
        weighted for multiple choice assessment"""
        return super().calculate_score() * 0.7


class TechnicalAssessment(Assessment):
    """ Technical assessment results for a topic """

    def __init__(self, name, score):
        """ Constructor function initialises the name and score
        of the assessment from the super class Assessment
        for technical assessments"""
        super().__init__(name, type, score)


class PresentationAssessment(Assessment):
    """ Presentation assessment results for a topic"""

    def __init__(self, name, score):
        """ Constructor function initialises the name and score
        of the assessment from the super class Assessment
        for presentation assessments"""
        super().__init__(name, type, score)

    def calculate_score(self):
        ''' Caluculates the score of an assessment,
        weighted for presentation assessment'''
        return super().calculate_score() * 0.6


class Question:
    ''' Class containing questions and answers'''

    def __init__(self, question: str, chosen_answer: str, correct_answer: str):
        """Constructor function initialising a question, a player's
        chosen answer and the correct answer"""
        self.question = question
        self.chosen_answer = chosen_answer
        self.correct_answer = correct_answer


class Quiz:
    '''Class consisting of a list of Questions '''

    def __init__(self, questions: list[Question], name: str, type: str):
        """Constructor function initialising a list of questions, the 
        quiz's name and the type of quiz """
        self.questions = questions
        self.name = name
        self.type = type
        if not 0 <= len(questions) <= 100:
            raise ValueError("Can not process this number of questions")
        elif not all(isinstance(query, Question) for query in questions):
            raise TypeError('All questions should be from the class Question')


class Marking:
    ''' Class to calculate the score from each quiz'''

    def __init__(self, quiz: Quiz) -> None:
        ''' Constructor function to initialise the quiz'''
        self._quiz = quiz
        if not isinstance(self._quiz, Quiz):
            raise TypeError("The quiz should be from the class Quiz")

    def mark(self) -> int:
        """ Returns the score of a quiz as an integer percentage"""
        points = 0
        questions = 0
        for answer in self._quiz.questions:
            try:
                if answer.chosen_answer.lower() == answer.correct_answer.lower():
                    points += 1
            except:
                points = points
            questions += 1
        if questions == 0:
            score = 0
        else:
            score = int(100 * points/questions)
        return score

    def generate_assessment(self) -> Assessment:
        """ Generates an assessment from the name and scores of a quiz"""
        type_exams = {"multiple-choice": MultipleChoiceAssessment,
                      'technical': TechnicalAssessment,
                      'presentation': PresentationAssessment}
        if self._quiz.type in type_exams:
            return type_exams[self._quiz.type](self._quiz.name, self.mark())
        raise KeyError("This is not a type of exam")
