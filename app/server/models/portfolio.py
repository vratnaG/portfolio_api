from typing import Optional, List
from enum import Enum
from datetime import datetime
from pydantic import BaseModel, Field


class Description(BaseModel):
    point: str


class Social(BaseModel):
    site_name: str
    site_link: str


class MarkingScheme(str, Enum):
    cgpa = 'CGPA'
    percentage = 'Percentage'


class Education(BaseModel):
    degree_name: str
    college_name: str
    start_session: Optional[datetime]
    end_session: Optional[datetime]
    location: str
    mark: float
    marking_scheme: MarkingScheme


class Skills(BaseModel):
    name: str
    skills: str


class Certificate(BaseModel):
    name: str


class Intership(BaseModel):
    post: str
    company_name: str
    start_period: Optional[datetime]
    end_period: Optional[datetime]
    description: Optional[List[Description]]


class Projects(BaseModel):
    name: str
    special_: Optional[str]
    start_duration: Optional[datetime]
    end_duration: Optional[datetime]
    description: List[Description]


class Publication(BaseModel):
    paper_title: str
    paper_publication: str
    paper_link: Optional[str]


class ProtfolioSchema(BaseModel):
    fullname: str
    current_status: str
    email: str
    phone: str
    location: str
    social_link: Optional[List[Social]]
    objective: Optional[str]
    education: List[Education]
    techincal_skill: List[Skills]
    certification: Optional[List[Certificate]]
    internship: Optional[List[Intership]]
    projects: Optional[List[Projects]]
    publications: Optional[List[Publication]]

    class Config:
        schema_extra = {
            "example": {
                "fullname": "str",
                "current_status": "str",
                "email": "abc@gmail.com",
                "phone": "+91 9875643456",
                "location": "str",
                "social_link": [{"site_name": "linkdien",
                                 "site_link": "linkdien.com"}],
                "objective": "Get a suceesful job",
                "education": [{"degree_name": "str",
                               "college_name": "str",
                               "start_session": "2020-12-20 21:57:15.294920",
                               "end_session": "2020-12-20 21:57:15.294920",
                               "location": "str",
                               "mark": 8.0,
                               "marking_scheme": "CGPA"}],
                "techincal_skill": [{"name": "str",
                                     "skills": "str"}],
                "certification": [{"name": "str"}],
                "internship": [{"post": "str",
                                "company_name": "str",
                                "start_period": "2020-12-20 21:57:15.294920",
                                "end_period": "2020-12-20 21:57:15.294920",
                                "description": [{"point": "str"}]}],
                "projects": [{"name": "str",
                              "special_": "",
                              "start_duration": "2020-12-20 21:57:15.294920",
                              "end_duration": "2020-12-20 21:57:15.294920",
                              "description": [{"point": "str"}]}],
                "publications": [{"paper_title": "str",
                                  "paper_publication": "str",
                                  "paper_link": "str"}]
            }
        }


class UpdatePortfolioModel(BaseModel):
    fullname: Optional[str]
    current_status: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    location: Optional[str]
    social_link: Optional[List[Social]]
    objective: Optional[str]
    education: Optional[List[Education]]
    techincal_skill: Optional[List[Skills]]
    certification: Optional[List[Certificate]]
    internship: Optional[List[Intership]]
    projects: Optional[List[Projects]]

    class Config:
        schema_extra = {
            "example": {
                "fullname": "str",
                "current_status": "str",
                "email": "abc@gmail.com",
                "phone": "+91 9875643456",
                "location": "str",
                "social_link": [{"site_name": "linkdien",
                                 "site_link": "linkdien.com"}],
                "objective": "Get a suceesful job",
                "education": [{"degree_name": "str",
                               "college_name": "str",
                               "start_session": "2020-12-20 21:57:15.294920",
                               "end_session": "2020-12-20 21:57:15.294920",
                               "location": "str",
                               "mark": 8.0,
                               "marking_scheme": "CGPA"}],
                "techincal_skill": [{"name": "str",
                                     "skills": "str"}],
                "certification": [{"name": "str"}],
                "internship": [{"post": "str",
                                "company_name": "str",
                                "start_period": "2020-12-20 21:57:15.294920",
                                "end_period": "2020-12-20 21:57:15.294920",
                                "description": [{"point": "str"}]}],
                "projects": [{"name": "str",
                              "special_": "",
                              "start_duration": "2020-12-20 21:57:15.294920",
                              "end_duration": "2020-12-20 21:57:15.294920",
                              "description": [{"point": "str"}]}],
                "publications": [{"paper_title": "str",
                                  "paper_publication": "str",
                                  "paper_link": "str"}]
            }
        }


def ResponseModel(data, message):
    return {
        "data": data,
        "code": 200,
        "message": message,
    }


def ErrorResponseModel(error, code, message):
    return {"error": error, "code": code, "message": message}
