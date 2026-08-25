from pydantic import BaseModel, Field, field_validator
from typing import Optional

class ContactFormSchema(BaseModel):
    name: str = Field(default="", description="Full Name")
    email: str = Field(default="", description="Email Address")
    phone: Optional[str] = Field(default="", max_length=30)
    discipline: str = Field(default="Web Development", description="Selected Discipline")
    budget: Optional[str] = Field(default="$1,000 - $3,000")
    message: str = Field(default="", description="Project Requirements")

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Full Name is required.")
        if len(v) < 2:
            raise ValueError("Full Name must be at least 2 characters long.")
        return v

    @field_validator("email")
    @classmethod
    def validate_email(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Email Address is required.")
        if "@" not in v or "." not in v.split("@")[-1] or len(v) < 5:
            raise ValueError("Please enter a valid email address (e.g. name@domain.com).")
        return v

    @field_validator("message")
    @classmethod
    def validate_message(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Project requirements message is required.")
        if len(v) < 10:
            raise ValueError("Project requirements message must be at least 10 characters long.")
        return v


class ReviewFormSchema(BaseModel):
    name: str = Field(default="")
    role: str = Field(default="")
    company: str = Field(default="")
    loc: str = Field(default="")
    quote: str = Field(default="")

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Your Name is required.")
        if len(v) < 2:
            raise ValueError("Your Name must be at least 2 characters long.")
        return v

    @field_validator("role")
    @classmethod
    def validate_role(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Your Role / Title is required.")
        return v

    @field_validator("company")
    @classmethod
    def validate_company(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Company Name is required.")
        return v

    @field_validator("loc")
    @classmethod
    def validate_loc(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Location is required.")
        return v

    @field_validator("quote")
    @classmethod
    def validate_quote(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Review feedback text is required.")
        if len(v) < 10:
            raise ValueError("Review feedback text must be at least 10 characters long.")
        return v


class AdminLoginFormSchema(BaseModel):
    username: str = Field(default="")
    password: str = Field(default="")

    @field_validator("username")
    @classmethod
    def validate_username(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Email or Username is required.")
        return v

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Password is required.")
        return v


class PortfolioAddSchema(BaseModel):
    title: str = Field(default="")
    discipline: str = Field(default="Web")
    client: str = Field(default="")
    src: str = Field(default="")
    tools: str = Field(default="")
    desc: str = Field(default="")

    @field_validator("title")
    @classmethod
    def validate_title(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Project Title is required.")
        if len(v) < 3:
            raise ValueError("Project Title must be at least 3 characters long.")
        return v

    @field_validator("client")
    @classmethod
    def validate_client(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Client Name is required.")
        return v

    @field_validator("src")
    @classmethod
    def validate_src(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Image File Path is required.")
        return v

    @field_validator("tools")
    @classmethod
    def validate_tools(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Tools / Tech Stack is required.")
        return v

    @field_validator("desc")
    @classmethod
    def validate_desc(cls, v: str) -> str:
        v = v.strip() if v else ""
        if not v:
            raise ValueError("Project Description is required.")
        if len(v) < 5:
            raise ValueError("Project Description must be at least 5 characters long.")
        return v
