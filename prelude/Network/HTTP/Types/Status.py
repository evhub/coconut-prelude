#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa5ef0560

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Network/HTTP/Types/Status.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Types.Status (from the http-types package): the status of an HTTP
response, and a name for each common one.

    status404 == notFound404
    statusIsClientError(status404)
    mkStatus(299, b"Something Else")
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)


class Status(_coconut.typing.NamedTuple("Status", [("statusCode", 'int'), ("statusMessage", 'bytes')])):  #13 (line in Coconut source)
    """
    data Status = Status {statusCode :: Int, statusMessage :: ByteString}
    -- compared by its code alone; toEnum(404, Status) is notFound404
    """  #17 (line in Coconut source)

    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('statusCode', 'statusMessage')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        statusCode: int  #13 (line in Coconut source)
        statusMessage: bytes  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (statusCode, statusMessage,) = _coconut.data_field_getters(2)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    def __new__(cls, statusCode: int, statusMessage: bytes=b""):  #13 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (statusCode, statusMessage))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #13 (line in Coconut source)
        _field_defaults = {"statusMessage": __new__.__defaults__[0]}  #13 (line in Coconut source)
    __record_syntax__ = True  #19 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #21 (line in Coconut source)
        return (isinstance)(other, Status) and self.statusCode == other.statusCode  #21 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #23 (line in Coconut source)
        return not self == other  #23 (line in Coconut source)


    def __hash__(self) -> int:  #25 (line in Coconut source)
        return hash(self.statusCode)  #25 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #27 (line in Coconut source)
        return self.statusCode < other.statusCode  #27 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #29 (line in Coconut source)
        return self.statusCode <= other.statusCode  #29 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #31 (line in Coconut source)
        return self.statusCode > other.statusCode  #31 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #33 (line in Coconut source)
        return self.statusCode >= other.statusCode  #33 (line in Coconut source)


    def __fromEnum__(self) -> int:  #35 (line in Coconut source)
        return self.statusCode  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def __toEnum__(code: int) -> Status:  #38 (line in Coconut source)
        return _coconut_tail_call_of(_BY_CODE.get)(code, Status(code, b""))  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    def __minBound__() -> Status:  #41 (line in Coconut source)
        return status100  #41 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    def __maxBound__() -> Status:  #44 (line in Coconut source)
        return status511  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('statusCode', 'statusMessage'))  #44 (line in Coconut source)

def mkStatus(code: int, message: bytes) -> Status:  #47 (line in Coconut source)
    """
    mkStatus :: Int -> ByteString -> Status
    """  #50 (line in Coconut source)
    return Status(code, message)  #51 (line in Coconut source)


#: status100, continue100 :: Status
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStatus)  #47 (line in Coconut source)


status100: Status = Status(100, b"Continue")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
continue100: Status = status100  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
#: status101, switchingProtocols101 :: Status
status101: Status = Status(101, b"Switching Protocols")  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
switchingProtocols101: Status = status101  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
#: status200, ok200 :: Status
status200: Status = Status(200, b"OK")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
ok200: Status = status200  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
#: status201, created201 :: Status
status201: Status = Status(201, b"Created")  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
created201: Status = status201  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
#: status202, accepted202 :: Status
status202: Status = Status(202, b"Accepted")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
accepted202: Status = status202  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
#: status203, nonAuthoritative203 :: Status
status203: Status = Status(203, b"Non-Authoritative Information")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
nonAuthoritative203: Status = status203  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
#: status204, noContent204 :: Status
status204: Status = Status(204, b"No Content")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
noContent204: Status = status204  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
#: status205, resetContent205 :: Status
status205: Status = Status(205, b"Reset Content")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
resetContent205: Status = status205  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
#: status206, partialContent206 :: Status
status206: Status = Status(206, b"Partial Content")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
partialContent206: Status = status206  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
#: status300, multipleChoices300 :: Status
status300: Status = Status(300, b"Multiple Choices")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
multipleChoices300: Status = status300  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
#: status301, movedPermanently301 :: Status
status301: Status = Status(301, b"Moved Permanently")  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)
movedPermanently301: Status = status301  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)
#: status302, found302 :: Status
status302: Status = Status(302, b"Found")  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
found302: Status = status302  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
#: status303, seeOther303 :: Status
status303: Status = Status(303, b"See Other")  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
seeOther303: Status = status303  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)
#: status304, notModified304 :: Status
status304: Status = Status(304, b"Not Modified")  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)
notModified304: Status = status304  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)
#: status305, useProxy305 :: Status
status305: Status = Status(305, b"Use Proxy")  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
useProxy305: Status = status305  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
#: status307, temporaryRedirect307 :: Status
status307: Status = Status(307, b"Temporary Redirect")  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
temporaryRedirect307: Status = status307  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)
#: status308, permanentRedirect308 :: Status
status308: Status = Status(308, b"Permanent Redirect")  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)
permanentRedirect308: Status = status308  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)
#: status400, badRequest400 :: Status
status400: Status = Status(400, b"Bad Request")  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)
badRequest400: Status = status400  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)
#: status401, unauthorized401 :: Status
status401: Status = Status(401, b"Unauthorized")  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)
unauthorized401: Status = status401  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)
#: status402, paymentRequired402 :: Status
status402: Status = Status(402, b"Payment Required")  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)
paymentRequired402: Status = status402  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)
#: status403, forbidden403 :: Status
status403: Status = Status(403, b"Forbidden")  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)
forbidden403: Status = status403  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)
#: status404, notFound404 :: Status
status404: Status = Status(404, b"Not Found")  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)
notFound404: Status = status404  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)
#: status405, methodNotAllowed405 :: Status
status405: Status = Status(405, b"Method Not Allowed")  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)
methodNotAllowed405: Status = status405  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)
#: status406, notAcceptable406 :: Status
status406: Status = Status(406, b"Not Acceptable")  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)
notAcceptable406: Status = status406  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)
#: status407, proxyAuthenticationRequired407 :: Status
status407: Status = Status(407, b"Proxy Authentication Required")  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)
proxyAuthenticationRequired407: Status = status407  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)
#: status408, requestTimeout408 :: Status
status408: Status = Status(408, b"Request Timeout")  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)
requestTimeout408: Status = status408  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)
#: status409, conflict409 :: Status
status409: Status = Status(409, b"Conflict")  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)
conflict409: Status = status409  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)
#: status410, gone410 :: Status
status410: Status = Status(410, b"Gone")  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)
gone410: Status = status410  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)
#: status411, lengthRequired411 :: Status
status411: Status = Status(411, b"Length Required")  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)
lengthRequired411: Status = status411  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)
#: status412, preconditionFailed412 :: Status
status412: Status = Status(412, b"Precondition Failed")  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)
preconditionFailed412: Status = status412  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)
#: status413, requestEntityTooLarge413 :: Status
status413: Status = Status(413, b"Request Entity Too Large")  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)
requestEntityTooLarge413: Status = status413  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)
#: status414, requestURITooLong414 :: Status
status414: Status = Status(414, b"Request-URI Too Long")  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)
requestURITooLong414: Status = status414  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)
#: status415, unsupportedMediaType415 :: Status
status415: Status = Status(415, b"Unsupported Media Type")  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)
unsupportedMediaType415: Status = status415  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)
#: status416, requestedRangeNotSatisfiable416 :: Status
status416: Status = Status(416, b"Requested Range Not Satisfiable")  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)
requestedRangeNotSatisfiable416: Status = status416  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)
#: status417, expectationFailed417 :: Status
status417: Status = Status(417, b"Expectation Failed")  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)
expectationFailed417: Status = status417  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)
#: status418, imATeapot418 :: Status
status418: Status = Status(418, b"I'm a teapot")  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)
imATeapot418: Status = status418  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)
#: status422, unprocessableEntity422 :: Status
status422: Status = Status(422, b"Unprocessable Entity")  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)
unprocessableEntity422: Status = status422  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)
#: status426, upgradeRequired426 :: Status
status426: Status = Status(426, b"Upgrade Required")  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)
upgradeRequired426: Status = status426  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)
#: status428, preconditionRequired428 :: Status
status428: Status = Status(428, b"Precondition Required")  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)
preconditionRequired428: Status = status428  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)
#: status429, tooManyRequests429 :: Status
status429: Status = Status(429, b"Too Many Requests")  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)
tooManyRequests429: Status = status429  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)
#: status431, requestHeaderFieldsTooLarge431 :: Status
status431: Status = Status(431, b"Request Header Fields Too Large")  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)
requestHeaderFieldsTooLarge431: Status = status431  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)
#: status451, unavailableForLegalReasons451 :: Status
status451: Status = Status(451, b"Unavailable For Legal Reasons")  #178 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)
unavailableForLegalReasons451: Status = status451  #179 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)
#: status500, internalServerError500 :: Status
status500: Status = Status(500, b"Internal Server Error")  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #181 (line in Coconut source)
internalServerError500: Status = status500  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)
#: status501, notImplemented501 :: Status
status501: Status = Status(501, b"Not Implemented")  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)
notImplemented501: Status = status501  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)
#: status502, badGateway502 :: Status
status502: Status = Status(502, b"Bad Gateway")  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)
badGateway502: Status = status502  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)
#: status503, serviceUnavailable503 :: Status
status503: Status = Status(503, b"Service Unavailable")  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)
serviceUnavailable503: Status = status503  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)
#: status504, gatewayTimeout504 :: Status
status504: Status = Status(504, b"Gateway Timeout")  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)
gatewayTimeout504: Status = status504  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)
#: status505, httpVersionNotSupported505 :: Status
status505: Status = Status(505, b"HTTP Version Not Supported")  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #196 (line in Coconut source)
httpVersionNotSupported505: Status = status505  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)
#: status511, networkAuthenticationRequired511 :: Status
status511: Status = Status(511, b"Network Authentication Required")  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)
networkAuthenticationRequired511: Status = status511  #200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #200 (line in Coconut source)

_BY_CODE: T.Dict[int, Status] = {  #202 (line in Coconut source)
    status.statusCode: status  #203 (line in Coconut source)
    for status in (  #204 (line in Coconut source)
        status100,  #205 (line in Coconut source)
        status101,  #206 (line in Coconut source)
        status200,  #207 (line in Coconut source)
        status201,  #208 (line in Coconut source)
        status202,  #209 (line in Coconut source)
        status203,  #210 (line in Coconut source)
        status204,  #211 (line in Coconut source)
        status205,  #212 (line in Coconut source)
        status206,  #213 (line in Coconut source)
        status300,  #214 (line in Coconut source)
        status301,  #215 (line in Coconut source)
        status302,  #216 (line in Coconut source)
        status303,  #217 (line in Coconut source)
        status304,  #218 (line in Coconut source)
        status305,  #219 (line in Coconut source)
        status307,  #220 (line in Coconut source)
        status308,  #221 (line in Coconut source)
        status400,  #222 (line in Coconut source)
        status401,  #223 (line in Coconut source)
        status402,  #224 (line in Coconut source)
        status403,  #225 (line in Coconut source)
        status404,  #226 (line in Coconut source)
        status405,  #227 (line in Coconut source)
        status406,  #228 (line in Coconut source)
        status407,  #229 (line in Coconut source)
        status408,  #230 (line in Coconut source)
        status409,  #231 (line in Coconut source)
        status410,  #232 (line in Coconut source)
        status411,  #233 (line in Coconut source)
        status412,  #234 (line in Coconut source)
        status413,  #235 (line in Coconut source)
        status414,  #236 (line in Coconut source)
        status415,  #237 (line in Coconut source)
        status416,  #238 (line in Coconut source)
        status417,  #239 (line in Coconut source)
        status418,  #240 (line in Coconut source)
        status422,  #241 (line in Coconut source)
        status426,  #242 (line in Coconut source)
        status428,  #243 (line in Coconut source)
        status429,  #244 (line in Coconut source)
        status431,  #245 (line in Coconut source)
        status451,  #246 (line in Coconut source)
        status500,  #247 (line in Coconut source)
        status501,  #248 (line in Coconut source)
        status502,  #249 (line in Coconut source)
        status503,  #250 (line in Coconut source)
        status504,  #251 (line in Coconut source)
        status505,  #252 (line in Coconut source)
        status511)}  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)


def statusIsInformational(status: Status) -> bool:  #258 (line in Coconut source)
    """
    statusIsInformational :: Status -> Bool
    -- a code from 100 to 199
    """  #262 (line in Coconut source)
    return 100 <= status.statusCode < 200  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusIsInformational)  #258 (line in Coconut source)


def statusIsSuccessful(status: Status) -> bool:  #266 (line in Coconut source)
    """
    statusIsSuccessful :: Status -> Bool
    -- a code from 200 to 299
    """  #270 (line in Coconut source)
    return 200 <= status.statusCode < 300  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusIsSuccessful)  #266 (line in Coconut source)


def statusIsRedirection(status: Status) -> bool:  #274 (line in Coconut source)
    """
    statusIsRedirection :: Status -> Bool
    -- a code from 300 to 399
    """  #278 (line in Coconut source)
    return 300 <= status.statusCode < 400  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusIsRedirection)  #274 (line in Coconut source)


def statusIsClientError(status: Status) -> bool:  #282 (line in Coconut source)
    """
    statusIsClientError :: Status -> Bool
    -- a code from 400 to 499
    """  #286 (line in Coconut source)
    return 400 <= status.statusCode < 500  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusIsClientError)  #282 (line in Coconut source)


def statusIsServerError(status: Status) -> bool:  #290 (line in Coconut source)
    """
    statusIsServerError :: Status -> Bool
    -- a code from 500 to 599
    """  #294 (line in Coconut source)
    return 500 <= status.statusCode < 600  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusIsServerError)  #290 (line in Coconut source)


__all__ = [  #298 (line in Coconut source)
    "Status",  #299 (line in Coconut source)
    "mkStatus",  #300 (line in Coconut source)
    "status100",  #301 (line in Coconut source)
    "continue100",  #302 (line in Coconut source)
    "status101",  #303 (line in Coconut source)
    "switchingProtocols101",  #304 (line in Coconut source)
    "status200",  #305 (line in Coconut source)
    "ok200",  #306 (line in Coconut source)
    "status201",  #307 (line in Coconut source)
    "created201",  #308 (line in Coconut source)
    "status202",  #309 (line in Coconut source)
    "accepted202",  #310 (line in Coconut source)
    "status203",  #311 (line in Coconut source)
    "nonAuthoritative203",  #312 (line in Coconut source)
    "status204",  #313 (line in Coconut source)
    "noContent204",  #314 (line in Coconut source)
    "status205",  #315 (line in Coconut source)
    "resetContent205",  #316 (line in Coconut source)
    "status206",  #317 (line in Coconut source)
    "partialContent206",  #318 (line in Coconut source)
    "status300",  #319 (line in Coconut source)
    "multipleChoices300",  #320 (line in Coconut source)
    "status301",  #321 (line in Coconut source)
    "movedPermanently301",  #322 (line in Coconut source)
    "status302",  #323 (line in Coconut source)
    "found302",  #324 (line in Coconut source)
    "status303",  #325 (line in Coconut source)
    "seeOther303",  #326 (line in Coconut source)
    "status304",  #327 (line in Coconut source)
    "notModified304",  #328 (line in Coconut source)
    "status305",  #329 (line in Coconut source)
    "useProxy305",  #330 (line in Coconut source)
    "status307",  #331 (line in Coconut source)
    "temporaryRedirect307",  #332 (line in Coconut source)
    "status308",  #333 (line in Coconut source)
    "permanentRedirect308",  #334 (line in Coconut source)
    "status400",  #335 (line in Coconut source)
    "badRequest400",  #336 (line in Coconut source)
    "status401",  #337 (line in Coconut source)
    "unauthorized401",  #338 (line in Coconut source)
    "status402",  #339 (line in Coconut source)
    "paymentRequired402",  #340 (line in Coconut source)
    "status403",  #341 (line in Coconut source)
    "forbidden403",  #342 (line in Coconut source)
    "status404",  #343 (line in Coconut source)
    "notFound404",  #344 (line in Coconut source)
    "status405",  #345 (line in Coconut source)
    "methodNotAllowed405",  #346 (line in Coconut source)
    "status406",  #347 (line in Coconut source)
    "notAcceptable406",  #348 (line in Coconut source)
    "status407",  #349 (line in Coconut source)
    "proxyAuthenticationRequired407",  #350 (line in Coconut source)
    "status408",  #351 (line in Coconut source)
    "requestTimeout408",  #352 (line in Coconut source)
    "status409",  #353 (line in Coconut source)
    "conflict409",  #354 (line in Coconut source)
    "status410",  #355 (line in Coconut source)
    "gone410",  #356 (line in Coconut source)
    "status411",  #357 (line in Coconut source)
    "lengthRequired411",  #358 (line in Coconut source)
    "status412",  #359 (line in Coconut source)
    "preconditionFailed412",  #360 (line in Coconut source)
    "status413",  #361 (line in Coconut source)
    "requestEntityTooLarge413",  #362 (line in Coconut source)
    "status414",  #363 (line in Coconut source)
    "requestURITooLong414",  #364 (line in Coconut source)
    "status415",  #365 (line in Coconut source)
    "unsupportedMediaType415",  #366 (line in Coconut source)
    "status416",  #367 (line in Coconut source)
    "requestedRangeNotSatisfiable416",  #368 (line in Coconut source)
    "status417",  #369 (line in Coconut source)
    "expectationFailed417",  #370 (line in Coconut source)
    "status418",  #371 (line in Coconut source)
    "imATeapot418",  #372 (line in Coconut source)
    "status422",  #373 (line in Coconut source)
    "unprocessableEntity422",  #374 (line in Coconut source)
    "status426",  #375 (line in Coconut source)
    "upgradeRequired426",  #376 (line in Coconut source)
    "status428",  #377 (line in Coconut source)
    "preconditionRequired428",  #378 (line in Coconut source)
    "status429",  #379 (line in Coconut source)
    "tooManyRequests429",  #380 (line in Coconut source)
    "status431",  #381 (line in Coconut source)
    "requestHeaderFieldsTooLarge431",  #382 (line in Coconut source)
    "status451",  #383 (line in Coconut source)
    "unavailableForLegalReasons451",  #384 (line in Coconut source)
    "status500",  #385 (line in Coconut source)
    "internalServerError500",  #386 (line in Coconut source)
    "status501",  #387 (line in Coconut source)
    "notImplemented501",  #388 (line in Coconut source)
    "status502",  #389 (line in Coconut source)
    "badGateway502",  #390 (line in Coconut source)
    "status503",  #391 (line in Coconut source)
    "serviceUnavailable503",  #392 (line in Coconut source)
    "status504",  #393 (line in Coconut source)
    "gatewayTimeout504",  #394 (line in Coconut source)
    "status505",  #395 (line in Coconut source)
    "httpVersionNotSupported505",  #396 (line in Coconut source)
    "status511",  #397 (line in Coconut source)
    "networkAuthenticationRequired511",  #398 (line in Coconut source)
    "statusIsInformational",  #399 (line in Coconut source)
    "statusIsSuccessful",  #400 (line in Coconut source)
    "statusIsRedirection",  #401 (line in Coconut source)
    "statusIsClientError",  #402 (line in Coconut source)
    "statusIsServerError"]  #403 (line in Coconut source)
