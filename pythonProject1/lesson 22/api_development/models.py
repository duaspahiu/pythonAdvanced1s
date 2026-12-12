from dataclasses import field

from Pydantic import (Basemodel,fieldvalidationinfo, field_validator, constr, conint)




class User(Basemodel):
    id:int
    name:str
    age:int

    @field_validator('age')
    def age_must_be_positive(cls,v,info:fieldvalidationinfo):
        if v<=0:
            raise ValueError("age must be positive")
        return v

try:
    user = User(id=1,name="donjeta",age=-10)
    print(user)
except ValueError as e:
    print(e)

class Adress(Basemodel):
    street:str
    city:str

adresa1 = Adress(street="pashkovasa",city="prishtina")

print(adresa1)

class another_user(Basemodel):
    ID:conint(gt=0)
    name:constr(min_length=2,max_length=50)