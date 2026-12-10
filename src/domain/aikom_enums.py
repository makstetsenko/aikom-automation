from enum import StrEnum


class StudyingForm(StrEnum):
    ON_CAMPUS = "Очна (денна)"
    FAMILY = "Сімейна (домашня)"
    PEDAGOGICAL_SUPPORT = "Педагогічний патронаж"
    EXTERNAL_EDUCATION = "Екстернатна"


class DocumentType(StrEnum):
    BIRTH_CERTIFICATE = "Свідоцтво про народження українського зразка"


class RelationshipToStudentType(StrEnum):
    MOTHER = "Мати"
    FATHER = "Батько"
    GUARDIAN = "Опікун"


class StudentTransferOrderType(StrEnum):
    TRANSFER_TO_NEXT_GRADE = "Переведення учнів до наступного класу"
    REPEAT_GRADE = "Залишення на повторний курс навчання"
    TRANSFER_WITHIN_GRADE = "Переведення з класу в клас в межах паралелі"
    TRANSFER_TO_INDIVIDUAL_STUDY = "Переведення на індивідуальну форму навчання"


class ClassType(StrEnum):
    ON_CAMPUS = "Загального типу денний очний"
    SPECIALIZED = "Спеціальний"
    BLENDED = "Загального типу денний змішаний"


class PedagogicalSupportReason(StrEnum):
    REFUGEE = "діти-біженці"
    CRIMINAL_CONVICTION = "засуджений/а"
    INSUFFICIENT_CLASS_SIZE = "несформованість класу (до 5 учнів)"
    TEMPORARILY_OCCUPIED_TERRITORY = "перебування на ТОТ"
    HEALTH_CONDITION = "стан здоров'я"
    INPATIENT_TREATMENT = "стаціонарне лікування"
