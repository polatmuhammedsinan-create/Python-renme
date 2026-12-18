# question class

class Question:
    def __init__(self,text,choices,answer):
        self.text = text
        self.choices = choices
        self.answer = answer
    def checkAnswer(self,answer):
        return self.answer == answer


# quiz class

class Quiz:
    def __init__(self,questions):
        self.questions = questions
        self.score = 0
        self.questionIndex = 0 
    def getQuestion(self):
        return self.questions[self.questionIndex] 
    def displayQuestion(self):
        question = self.getQuestion()
        print(f'Soru {self.questionIndex + 1}: {question.text}')

        for q in question.choices:
            print('-'+ q)

        answer = input('cevap: ')
        print(question.checkAnswer(answer))


q1 = Question('En iyi programlama dili hangisidir.',['Python' , 'C++' ,'Javascript','java'],'Python' )
q2 = Question('En popüler programlama dili hangisidir.',['Python' , 'C++' ,'Javascript','java'],'Python' )
q3 = Question('En çok para kazandıran programlama dili hangisidir.',['Python' , 'C++' ,'Javascript','java'],'Python' )

questions =[q1,q2,q3]


quiz = Quiz(questions)
quiz.displayQuestion()














# print(Q1.check_answers('Python'))
# print(Q2.check_answers('Python'))
# print(Q3.check_answers('Python'))
