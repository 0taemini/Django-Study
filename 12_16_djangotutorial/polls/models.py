from django.db import models

class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published")
    def __str__(self):
        return self.question_text 

# Django의 Model 클래스를 상속 받으면 Django ORM의 기능을 사용할 수 있음
# FieId는 데이터베이스 컬럼에 대응하는 정의임 Spring으로 치면 변수 타입으로 컬럼을 지정하는 느낌?
# Django는 별도로 PK를 지정하지 않으면 기본 설정에 따라 자동 증가하는 기본키 필드를 생성해줌
# ForeigKey는 JPA의 @ManyToOne과 유사함
#   실제 데이터베이스에서는 기본적으로 question_id 컬럼이 만들어짐
# on_delete=models.CASCADE는 Django ORM을 통해 Question을 삭제했을 때 Question과 연관된 Choice도 함께 삭제하는 설정임

class Choice(models.Model):
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE
    )
    choice_text = models.CharField(max_length=200)
    vote = models.IntegerField(default=0)
    def __str__(self):
        return self.choice_text 




