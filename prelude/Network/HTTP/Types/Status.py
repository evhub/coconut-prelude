#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8fae0759

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)


if TYPE_CHECKING:  #13 (line in Coconut source)
    class _coconut_data_fields_Status(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Status", [("statusCode", 'int'), ("statusMessage", 'bytes')])):  #13 (line in Coconut source)
        pass  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _coconut_data_fields_Status = _coconut.NamedTuple("Status", [("statusCode", 'int'), ("statusMessage", 'bytes')])  #13 (line in Coconut source)
class Status(_coconut_data_fields_Status):  #13 (line in Coconut source)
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
        return ((isinstance)(other, Status) and self.statusCode == other.statusCode)  #22 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #25 (line in Coconut source)
        return not self == other  #25 (line in Coconut source)


    def __hash__(self) -> int:  #27 (line in Coconut source)
        return hash(self.statusCode)  #27 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #29 (line in Coconut source)
        return self.statusCode < other.statusCode  #29 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #31 (line in Coconut source)
        return self.statusCode <= other.statusCode  #31 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #33 (line in Coconut source)
        return self.statusCode > other.statusCode  #33 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #35 (line in Coconut source)
        return self.statusCode >= other.statusCode  #35 (line in Coconut source)


    def __fromEnum__(self) -> int:  #37 (line in Coconut source)
        return self.statusCode  #37 (line in Coconut source)


    @staticmethod  #39 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def __toEnum__(code: int) -> Status:  #40 (line in Coconut source)
        return _coconut_tail_call_of(_BY_CODE.get)(code, Status(code, b""))  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    def __minBound__() -> Status:  #43 (line in Coconut source)
        return status100  #43 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    def __maxBound__() -> Status:  #46 (line in Coconut source)
        return status511  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('statusCode', 'statusMessage'))  #46 (line in Coconut source)

def mkStatus(code: int, message: bytes) -> Status:  #49 (line in Coconut source)
    """
    mkStatus :: Int -> ByteString -> Status
    """  #52 (line in Coconut source)
    return Status(code, message)  #53 (line in Coconut source)


#: status100, continue100 :: Status
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStatus)  #49 (line in Coconut source)


status100: Status = Status(100, b"Continue")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
continue100: Status = status100  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
#: status101, switchingProtocols101 :: Status
status101: Status = Status(101, b"Switching Protocols")  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
switchingProtocols101: Status = status101  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
#: status200, ok200 :: Status
status200: Status = Status(200, b"OK")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
ok200: Status = status200  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
#: status201, created201 :: Status
status201: Status = Status(201, b"Created")  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
created201: Status = status201  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
#: status202, accepted202 :: Status
status202: Status = Status(202, b"Accepted")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
accepted202: Status = status202  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
#: status203, nonAuthoritative203 :: Status
status203: Status = Status(203, b"Non-Authoritative Information")  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
nonAuthoritative203: Status = status203  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
#: status204, noContent204 :: Status
status204: Status = Status(204, b"No Content")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
noContent204: Status = status204  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
#: status205, resetContent205 :: Status
status205: Status = Status(205, b"Reset Content")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
resetContent205: Status = status205  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
#: status206, partialContent206 :: Status
status206: Status = Status(206, b"Partial Content")  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
partialContent206: Status = status206  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
#: status300, multipleChoices300 :: Status
status300: Status = Status(300, b"Multiple Choices")  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
multipleChoices300: Status = status300  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)
#: status301, movedPermanently301 :: Status
status301: Status = Status(301, b"Moved Permanently")  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)
movedPermanently301: Status = status301  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
#: status302, found302 :: Status
status302: Status = Status(302, b"Found")  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
found302: Status = status302  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
#: status303, seeOther303 :: Status
status303: Status = Status(303, b"See Other")  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
seeOther303: Status = status303  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)
#: status304, notModified304 :: Status
status304: Status = Status(304, b"Not Modified")  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
notModified304: Status = status304  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
#: status305, useProxy305 :: Status
status305: Status = Status(305, b"Use Proxy")  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)
useProxy305: Status = status305  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
#: status307, temporaryRedirect307 :: Status
status307: Status = Status(307, b"Temporary Redirect")  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)
temporaryRedirect307: Status = status307  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)
#: status308, permanentRedirect308 :: Status
status308: Status = Status(308, b"Permanent Redirect")  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)
permanentRedirect308: Status = status308  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)
#: status400, badRequest400 :: Status
status400: Status = Status(400, b"Bad Request")  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)
badRequest400: Status = status400  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)
#: status401, unauthorized401 :: Status
status401: Status = Status(401, b"Unauthorized")  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)
unauthorized401: Status = status401  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)
#: status402, paymentRequired402 :: Status
status402: Status = Status(402, b"Payment Required")  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)
paymentRequired402: Status = status402  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)
#: status403, forbidden403 :: Status
status403: Status = Status(403, b"Forbidden")  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)
forbidden403: Status = status403  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)
#: status404, notFound404 :: Status
status404: Status = Status(404, b"Not Found")  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)
notFound404: Status = status404  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)
#: status405, methodNotAllowed405 :: Status
status405: Status = Status(405, b"Method Not Allowed")  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)
methodNotAllowed405: Status = status405  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)
#: status406, notAcceptable406 :: Status
status406: Status = Status(406, b"Not Acceptable")  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)
notAcceptable406: Status = status406  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)
#: status407, proxyAuthenticationRequired407 :: Status
status407: Status = Status(407, b"Proxy Authentication Required")  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)
proxyAuthenticationRequired407: Status = status407  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)
#: status408, requestTimeout408 :: Status
status408: Status = Status(408, b"Request Timeout")  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)
requestTimeout408: Status = status408  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)
#: status409, conflict409 :: Status
status409: Status = Status(409, b"Conflict")  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)
conflict409: Status = status409  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)
#: status410, gone410 :: Status
status410: Status = Status(410, b"Gone")  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)
gone410: Status = status410  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)
#: status411, lengthRequired411 :: Status
status411: Status = Status(411, b"Length Required")  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)
lengthRequired411: Status = status411  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)
#: status412, preconditionFailed412 :: Status
status412: Status = Status(412, b"Precondition Failed")  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)
preconditionFailed412: Status = status412  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)
#: status413, requestEntityTooLarge413 :: Status
status413: Status = Status(413, b"Request Entity Too Large")  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)
requestEntityTooLarge413: Status = status413  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)
#: status414, requestURITooLong414 :: Status
status414: Status = Status(414, b"Request-URI Too Long")  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)
requestURITooLong414: Status = status414  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)
#: status415, unsupportedMediaType415 :: Status
status415: Status = Status(415, b"Unsupported Media Type")  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)
unsupportedMediaType415: Status = status415  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)
#: status416, requestedRangeNotSatisfiable416 :: Status
status416: Status = Status(416, b"Requested Range Not Satisfiable")  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)
requestedRangeNotSatisfiable416: Status = status416  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)
#: status417, expectationFailed417 :: Status
status417: Status = Status(417, b"Expectation Failed")  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)
expectationFailed417: Status = status417  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)
#: status418, imATeapot418 :: Status
status418: Status = Status(418, b"I'm a teapot")  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)
imATeapot418: Status = status418  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)
#: status422, unprocessableEntity422 :: Status
status422: Status = Status(422, b"Unprocessable Entity")  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)
unprocessableEntity422: Status = status422  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)
#: status426, upgradeRequired426 :: Status
status426: Status = Status(426, b"Upgrade Required")  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)
upgradeRequired426: Status = status426  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)
#: status428, preconditionRequired428 :: Status
status428: Status = Status(428, b"Precondition Required")  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)
preconditionRequired428: Status = status428  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)
#: status429, tooManyRequests429 :: Status
status429: Status = Status(429, b"Too Many Requests")  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)
tooManyRequests429: Status = status429  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)
#: status431, requestHeaderFieldsTooLarge431 :: Status
status431: Status = Status(431, b"Request Header Fields Too Large")  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)
requestHeaderFieldsTooLarge431: Status = status431  #178 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)
#: status451, unavailableForLegalReasons451 :: Status
status451: Status = Status(451, b"Unavailable For Legal Reasons")  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)
unavailableForLegalReasons451: Status = status451  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #181 (line in Coconut source)
#: status500, internalServerError500 :: Status
status500: Status = Status(500, b"Internal Server Error")  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)
internalServerError500: Status = status500  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)
#: status501, notImplemented501 :: Status
status501: Status = Status(501, b"Not Implemented")  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)
notImplemented501: Status = status501  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)
#: status502, badGateway502 :: Status
status502: Status = Status(502, b"Bad Gateway")  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)
badGateway502: Status = status502  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)
#: status503, serviceUnavailable503 :: Status
status503: Status = Status(503, b"Service Unavailable")  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)
serviceUnavailable503: Status = status503  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)
#: status504, gatewayTimeout504 :: Status
status504: Status = Status(504, b"Gateway Timeout")  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)
gatewayTimeout504: Status = status504  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #196 (line in Coconut source)
#: status505, httpVersionNotSupported505 :: Status
status505: Status = Status(505, b"HTTP Version Not Supported")  #198 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)
httpVersionNotSupported505: Status = status505  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)
#: status511, networkAuthenticationRequired511 :: Status
status511: Status = Status(511, b"Network Authentication Required")  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)
networkAuthenticationRequired511: Status = status511  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)

_BY_CODE: T.Dict[int, Status] = {  #204 (line in Coconut source)
    status.statusCode: status  #205 (line in Coconut source)
    for status in (  #206 (line in Coconut source)
        status100,  #207 (line in Coconut source)
        status101,  #208 (line in Coconut source)
        status200,  #209 (line in Coconut source)
        status201,  #210 (line in Coconut source)
        status202,  #211 (line in Coconut source)
        status203,  #212 (line in Coconut source)
        status204,  #213 (line in Coconut source)
        status205,  #214 (line in Coconut source)
        status206,  #215 (line in Coconut source)
        status300,  #216 (line in Coconut source)
        status301,  #217 (line in Coconut source)
        status302,  #218 (line in Coconut source)
        status303,  #219 (line in Coconut source)
        status304,  #220 (line in Coconut source)
        status305,  #221 (line in Coconut source)
        status307,  #222 (line in Coconut source)
        status308,  #223 (line in Coconut source)
        status400,  #224 (line in Coconut source)
        status401,  #225 (line in Coconut source)
        status402,  #226 (line in Coconut source)
        status403,  #227 (line in Coconut source)
        status404,  #228 (line in Coconut source)
        status405,  #229 (line in Coconut source)
        status406,  #230 (line in Coconut source)
        status407,  #231 (line in Coconut source)
        status408,  #232 (line in Coconut source)
        status409,  #233 (line in Coconut source)
        status410,  #234 (line in Coconut source)
        status411,  #235 (line in Coconut source)
        status412,  #236 (line in Coconut source)
        status413,  #237 (line in Coconut source)
        status414,  #238 (line in Coconut source)
        status415,  #239 (line in Coconut source)
        status416,  #240 (line in Coconut source)
        status417,  #241 (line in Coconut source)
        status418,  #242 (line in Coconut source)
        status422,  #243 (line in Coconut source)
        status426,  #244 (line in Coconut source)
        status428,  #245 (line in Coconut source)
        status429,  #246 (line in Coconut source)
        status431,  #247 (line in Coconut source)
        status451,  #248 (line in Coconut source)
        status500,  #249 (line in Coconut source)
        status501,  #250 (line in Coconut source)
        status502,  #251 (line in Coconut source)
        status503,  #252 (line in Coconut source)
        status504,  #253 (line in Coconut source)
        status505,  #254 (line in Coconut source)
        status511)}  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)


def statusIsInformational(status: Status) -> bool:  #260 (line in Coconut source)
    """
    statusIsInformational :: Status -> Bool
    -- a code from 100 to 199
    """  #264 (line in Coconut source)
    return 100 <= status.statusCode < 200  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusIsInformational)  #260 (line in Coconut source)


def statusIsSuccessful(status: Status) -> bool:  #268 (line in Coconut source)
    """
    statusIsSuccessful :: Status -> Bool
    -- a code from 200 to 299
    """  #272 (line in Coconut source)
    return 200 <= status.statusCode < 300  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusIsSuccessful)  #268 (line in Coconut source)


def statusIsRedirection(status: Status) -> bool:  #276 (line in Coconut source)
    """
    statusIsRedirection :: Status -> Bool
    -- a code from 300 to 399
    """  #280 (line in Coconut source)
    return 300 <= status.statusCode < 400  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusIsRedirection)  #276 (line in Coconut source)


def statusIsClientError(status: Status) -> bool:  #284 (line in Coconut source)
    """
    statusIsClientError :: Status -> Bool
    -- a code from 400 to 499
    """  #288 (line in Coconut source)
    return 400 <= status.statusCode < 500  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusIsClientError)  #284 (line in Coconut source)


def statusIsServerError(status: Status) -> bool:  #292 (line in Coconut source)
    """
    statusIsServerError :: Status -> Bool
    -- a code from 500 to 599
    """  #296 (line in Coconut source)
    return 500 <= status.statusCode < 600  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusIsServerError)  #292 (line in Coconut source)


__all__ = [  #300 (line in Coconut source)
    "Status",  #301 (line in Coconut source)
    "mkStatus",  #302 (line in Coconut source)
    "status100",  #303 (line in Coconut source)
    "continue100",  #304 (line in Coconut source)
    "status101",  #305 (line in Coconut source)
    "switchingProtocols101",  #306 (line in Coconut source)
    "status200",  #307 (line in Coconut source)
    "ok200",  #308 (line in Coconut source)
    "status201",  #309 (line in Coconut source)
    "created201",  #310 (line in Coconut source)
    "status202",  #311 (line in Coconut source)
    "accepted202",  #312 (line in Coconut source)
    "status203",  #313 (line in Coconut source)
    "nonAuthoritative203",  #314 (line in Coconut source)
    "status204",  #315 (line in Coconut source)
    "noContent204",  #316 (line in Coconut source)
    "status205",  #317 (line in Coconut source)
    "resetContent205",  #318 (line in Coconut source)
    "status206",  #319 (line in Coconut source)
    "partialContent206",  #320 (line in Coconut source)
    "status300",  #321 (line in Coconut source)
    "multipleChoices300",  #322 (line in Coconut source)
    "status301",  #323 (line in Coconut source)
    "movedPermanently301",  #324 (line in Coconut source)
    "status302",  #325 (line in Coconut source)
    "found302",  #326 (line in Coconut source)
    "status303",  #327 (line in Coconut source)
    "seeOther303",  #328 (line in Coconut source)
    "status304",  #329 (line in Coconut source)
    "notModified304",  #330 (line in Coconut source)
    "status305",  #331 (line in Coconut source)
    "useProxy305",  #332 (line in Coconut source)
    "status307",  #333 (line in Coconut source)
    "temporaryRedirect307",  #334 (line in Coconut source)
    "status308",  #335 (line in Coconut source)
    "permanentRedirect308",  #336 (line in Coconut source)
    "status400",  #337 (line in Coconut source)
    "badRequest400",  #338 (line in Coconut source)
    "status401",  #339 (line in Coconut source)
    "unauthorized401",  #340 (line in Coconut source)
    "status402",  #341 (line in Coconut source)
    "paymentRequired402",  #342 (line in Coconut source)
    "status403",  #343 (line in Coconut source)
    "forbidden403",  #344 (line in Coconut source)
    "status404",  #345 (line in Coconut source)
    "notFound404",  #346 (line in Coconut source)
    "status405",  #347 (line in Coconut source)
    "methodNotAllowed405",  #348 (line in Coconut source)
    "status406",  #349 (line in Coconut source)
    "notAcceptable406",  #350 (line in Coconut source)
    "status407",  #351 (line in Coconut source)
    "proxyAuthenticationRequired407",  #352 (line in Coconut source)
    "status408",  #353 (line in Coconut source)
    "requestTimeout408",  #354 (line in Coconut source)
    "status409",  #355 (line in Coconut source)
    "conflict409",  #356 (line in Coconut source)
    "status410",  #357 (line in Coconut source)
    "gone410",  #358 (line in Coconut source)
    "status411",  #359 (line in Coconut source)
    "lengthRequired411",  #360 (line in Coconut source)
    "status412",  #361 (line in Coconut source)
    "preconditionFailed412",  #362 (line in Coconut source)
    "status413",  #363 (line in Coconut source)
    "requestEntityTooLarge413",  #364 (line in Coconut source)
    "status414",  #365 (line in Coconut source)
    "requestURITooLong414",  #366 (line in Coconut source)
    "status415",  #367 (line in Coconut source)
    "unsupportedMediaType415",  #368 (line in Coconut source)
    "status416",  #369 (line in Coconut source)
    "requestedRangeNotSatisfiable416",  #370 (line in Coconut source)
    "status417",  #371 (line in Coconut source)
    "expectationFailed417",  #372 (line in Coconut source)
    "status418",  #373 (line in Coconut source)
    "imATeapot418",  #374 (line in Coconut source)
    "status422",  #375 (line in Coconut source)
    "unprocessableEntity422",  #376 (line in Coconut source)
    "status426",  #377 (line in Coconut source)
    "upgradeRequired426",  #378 (line in Coconut source)
    "status428",  #379 (line in Coconut source)
    "preconditionRequired428",  #380 (line in Coconut source)
    "status429",  #381 (line in Coconut source)
    "tooManyRequests429",  #382 (line in Coconut source)
    "status431",  #383 (line in Coconut source)
    "requestHeaderFieldsTooLarge431",  #384 (line in Coconut source)
    "status451",  #385 (line in Coconut source)
    "unavailableForLegalReasons451",  #386 (line in Coconut source)
    "status500",  #387 (line in Coconut source)
    "internalServerError500",  #388 (line in Coconut source)
    "status501",  #389 (line in Coconut source)
    "notImplemented501",  #390 (line in Coconut source)
    "status502",  #391 (line in Coconut source)
    "badGateway502",  #392 (line in Coconut source)
    "status503",  #393 (line in Coconut source)
    "serviceUnavailable503",  #394 (line in Coconut source)
    "status504",  #395 (line in Coconut source)
    "gatewayTimeout504",  #396 (line in Coconut source)
    "status505",  #397 (line in Coconut source)
    "httpVersionNotSupported505",  #398 (line in Coconut source)
    "status511",  #399 (line in Coconut source)
    "networkAuthenticationRequired511",  #400 (line in Coconut source)
    "statusIsInformational",  #401 (line in Coconut source)
    "statusIsSuccessful",  #402 (line in Coconut source)
    "statusIsRedirection",  #403 (line in Coconut source)
    "statusIsClientError",  #404 (line in Coconut source)
    "statusIsServerError"]  #405 (line in Coconut source)
