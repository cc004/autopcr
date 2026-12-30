#type: ignore
from typing import ClassVar, Generic, TypeVar, Optional, Type, Union, List
from .pydantic_compat import BaseModel, GenericModel, PYDANTIC_V2
from .common import Notification

class ErrorInfo(BaseModel):
    title: str = None
    message: str = None
    status: int = 0

    def __str__(self) -> str:
        return f'{self.title}: {self.message} (code={self.status})'

class ResponseBase(BaseModel):
    server_error: ErrorInfo = None
    notification: Notification = None
    update_bank_gold: int = None
    async def update(self, mgr: "datamgr", request): ...

TResponse = TypeVar('TResponse', bound=ResponseBase, covariant=True)

class ResponseHeader(BaseModel):
    sid: str = None
    request_id: str = None
    viewer_id: str = None
    servertime: int = 0
    result_code: int = -1
    short_udid: Union[str, bool] = None

class Response(GenericModel, Generic[TResponse]):
    data_headers: ResponseHeader = None
    data: Optional[TResponse] = None

class Request(GenericModel, Generic[TResponse]):
    response_type: ClassVar[Type[ResponseBase]]
    viewer_id: str = None

    @classmethod
    def __class_getitem__(cls, response_type):
        # Record the response type for the API client's parser.
        request_type = super().__class_getitem__(response_type)
        request_type.response_type = response_type
        return request_type
    
    @property
    def crypted(self) -> bool: return True

    @property
    def url(self) -> str:
        raise NotImplementedError()
