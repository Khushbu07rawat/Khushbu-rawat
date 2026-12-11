from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class AuthRegisterRequest(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    email: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=8, max_length=128)


class AuthLoginRequest(BaseModel):
    email: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=1, max_length=128)


class AuthGoogleRequest(BaseModel):
    id_token: str = Field(min_length=1)


class AuthUserOut(BaseModel):
    id: str
    name: str
    email: str


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: AuthUserOut


class ProfileOut(BaseModel):
    id: str
    name: str
    email: str
    college: str | None = None
    branch: str | None = None
    semester: int | None = None
    created_at: datetime


class ProfileUpdateRequest(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=120)
    college: str | None = Field(default=None, max_length=200)
    branch: str | None = Field(default=None, max_length=200)
    semester: int | None = Field(default=None, ge=1, le=12)


class SubjectCreateRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)


class SubjectUpdateRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)


class SubjectOut(BaseModel):
    id: str
    name: str
    notes_count: int
    pyq_count: int
    created_at: datetime


class DocumentUploadOut(BaseModel):
    id: str
    file_name: str
    subject_id: str
    document_type: str
    status: str
    uploaded_at: datetime


class DocumentOut(BaseModel):
    id: str
    file_name: str
    file_type: str
    subject_id: str
    document_type: str
    status: str
    page_count: int | None = None
    chunk_count: int
    error_message: str | None = None
    uploaded_at: datetime


class QuestionCreateRequest(BaseModel):
    subject_id: str
    question: str = Field(min_length=1, max_length=1000)
    answer_format: Literal["brief", "detailed"] = "detailed"


class CitationOut(BaseModel):
    document_id: str | None = None
    document_name: str
    document_type: str
    page_start: int | None = None
    page_end: int | None = None
    line_start: int | None = None
    line_end: int | None = None
    excerpt: str


class QuestionOut(BaseModel):
    id: str
    subject_id: str
    question: str
    answer_format: str
    status: str
    answer: str | None = None
    citations: list[CitationOut]
    created_at: datetime


class DashboardCounts(BaseModel):
    subjects: int
    study_materials: int
    pyqs_analyzed: int
    important_topics: int


class RecentActivityOut(BaseModel):
    type: str
    subject_id: str | None = None
    label: str
    created_at: datetime


class DashboardSummaryOut(BaseModel):
    counts: DashboardCounts
    recent_activity: list[RecentActivityOut]


class RepeatedQuestionOut(BaseModel):
    rank: int
    label: str
    times_asked: int


class TopicDistributionOut(BaseModel):
    topic: str
    percentage: float


class MarksDistributionOut(BaseModel):
    marks: int
    count: int
    percentage: float


class PYQAnalysisOut(BaseModel):
    subject_id: str
    papers_analyzed: int
    years: list[int]
    repeated_questions: list[RepeatedQuestionOut]
    topic_distribution: list[TopicDistributionOut]
    marks_distribution: list[MarksDistributionOut]


class ImportantTopicOut(BaseModel):
    rank: int
    topic: str
    subject_id: str
    subject_name: str
    reason: str
    priority: Literal["very_high", "high", "medium", "low"]


class StudyPlanItemOut(BaseModel):
    id: str
    date: str
    subject_id: str | None = None
    subject_name: str
    title: str
    duration_minutes: int
    details: str
    completed: bool


class StudyPlanOut(BaseModel):
    period: Literal["this_week", "next_week", "this_month"]
    items: list[StudyPlanItemOut]


class StudyPlanItemUpdateRequest(BaseModel):
    completed: bool
