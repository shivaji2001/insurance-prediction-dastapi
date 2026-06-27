from pydantic import BaseModel, Field, computed_field,field_validator
from typing import Literal, Annotated, Literal
from config.city_tier import tier_1_cities,tier_2_cities

class UserInput(BaseModel):
    age: Annotated[int, Field(..., description="age of the person")]
    weight: Annotated[
        float, Field(..., gt=0, description="weight of the person in kgs")
    ]
    height: Annotated[
        float, Field(..., gt=0, lt=3, description="height of person in meters")
    ]
    income_lpa: Annotated[
        float, Field(..., gt=0, description="income of person per year in lpa")
    ]
    smoker: Annotated[bool, Field(..., description="is the person a smoker")]
    city: Annotated[str, Field(..., description="city to which the person belongs to")]
    occupation: Annotated[
        Literal[
            "retired",
            "freelancer",
            "student",
            "government_job",
            "business_owner",
            "unemployed",
            "private_job",
        ],
        Field(..., description="Occupation of the person:-retired,freelancer,student,government_job,business_owner,unemployed,private_job" )
    ]
    @field_validator('city')
    @classmethod
    def normalize_city(cls,val:str)->str:
        val=val.strip().title()
        return val

    @computed_field
    @property
    def bmi(self)->float:
        return round(self.weight/(self.height**2),2)
    
    @computed_field
    @property
    def lifestyle_risk(self)->str:
        if self.smoker and self.bmi>30:
            return "high"
        elif self.smoker or self.bmi>27:
            return "medium"
        else:
            return "low"
        
    @computed_field
    @property
    def age_group(self)->str:
        if self.age<25:
            return "young"
        elif self.age<45:
            return "adult"
        elif self.age<60:
            return "middle_aged"
        else:
            return "senior"
    
    @computed_field
    @property
    def city_tier(self)->int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3