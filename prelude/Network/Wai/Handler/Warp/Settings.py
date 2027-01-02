#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5548a539

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Network/Wai/Handler/Warp/Settings.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Handler.Warp.Settings: what can be chosen about a server.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import socket as _socket  #5 (line in Coconut source)
import traceback as _traceback  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Control.Exception import SomeAsyncException  #9 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #11 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #11 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #11 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #12 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import badRequest400  #12 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import internalServerError500  #12 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import BadThingHappen  #17 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsClosed  #17 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsReset  #17 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsTimeout  #17 (line in Coconut source)
from prelude.Network.Wai import Request  #20 (line in Coconut source)
from prelude.Network.Wai import Response  #20 (line in Coconut source)
from prelude.Network.Wai import SockAddr  #20 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #20 (line in Coconut source)
from prelude.System.IO import hPutStr  #21 (line in Coconut source)
from prelude.System.IO import stderr  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.io import unIO  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)


#: type Port = Int
if TYPE_CHECKING:  #27 (line in Coconut source)
    Port = _coconut.TypeAliasType("Port", 'int')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    Port = _coconut_type_alias('Port', 'int', _coconut.globals())  #27 (line in Coconut source)

#: type HostPreference
#: -- a host or an address, or "*" or "*4" for any IPv4 one, or "*6" for any
#: --  IPv6 one
if TYPE_CHECKING:  #31 (line in Coconut source)
    HostPreference = _coconut.TypeAliasType("HostPreference", 'str')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    HostPreference = _coconut_type_alias('HostPreference', 'str', _coconut.globals())  #31 (line in Coconut source)


#: warpVersion :: String
warpVersion: str = "3.4.7"  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)


class InvalidRequest(Exception):  #37 (line in Coconut source)
    """
    data InvalidRequest = NotEnoughLines [String] | BadFirstLine String | NonHttp | IncompleteHeaders | OverLargeHeader | ...
    -- what was received isn't a request, for the reason that it's given
    """  #41 (line in Coconut source)


# Settings:


@_coconut_tco  #47 (line in Coconut source)
def defaultShouldDisplayException(exc: BaseException) -> bool:  #47 (line in Coconut source)
    """
    defaultShouldDisplayException :: SomeException -> Bool
    -- not if it only says that the client went away, or sent something
    --  that isn't a request
    """  #52 (line in Coconut source)
    while True:  #47 (line in Coconut source)
        if (isinstance)(exc, BadThingHappen):  # (the same from 3.10)  #55 (line in Coconut source)
            try:  # (the same from 3.10)  #54 (line in Coconut source)
                _coconut_tre_check_0 = defaultShouldDisplayException is _coconut_recursive_func_0  # (the same from 3.10)  #54 (line in Coconut source)
            except _coconut.NameError:  # (the same from 3.10)  #54 (line in Coconut source)
                _coconut_tre_check_0 = False  # (the same from 3.10)  #54 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  # (the same from 3.10)  #54 (line in Coconut source)
                (exc,) = (exc.error,)  # (the same from 3.10)  #54 (line in Coconut source)
                continue  # (the same from 3.10)  #54 (line in Coconut source)
            else:  # (the same from 3.10)  #54 (line in Coconut source)
                return _coconut_tail_call_of(defaultShouldDisplayException)(exc.error)  # (the same from 3.10)  #54 (line in Coconut source)
        return not (isinstance)(exc, (SomeAsyncException,  #57 (line in Coconut source)
                InvalidRequest,  #58 (line in Coconut source)
                ConnectionError,  #59 (line in Coconut source)
                TimeoutError,  #60 (line in Coconut source)
                _socket.timeout,  # (the same from 3.10)  #61 (line in Coconut source)
                ConnectionIsClosed,  #62 (line in Coconut source)
                ConnectionIsTimeout,  #63 (line in Coconut source)
                ConnectionIsReset))  #64 (line in Coconut source)
        return None  #47 (line in Coconut source)


_coconut_recursive_func_0 = defaultShouldDisplayException  #47 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultShouldDisplayException)  #47 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def defaultOnException(req: Maybe[Request], exc: BaseException) -> IO[Unit]:  #69 (line in Coconut source)
    """
    defaultOnException :: Maybe Request -> SomeException -> IO ()
    -- prints it, with where it's from, to stderr
    """  #73 (line in Coconut source)
    if (defaultShouldDisplayException(exc)):  #75 (line in Coconut source)
        return _coconut_tail_call_of(hPutStr)(stderr, "".join(_traceback.format_exception(type(exc), exc, exc.__traceback__)))  #74 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultOnException)  #69 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def defaultOnExceptionResponse(exc: BaseException) -> Response:  #79 (line in Coconut source)
    """
    defaultOnExceptionResponse :: SomeException -> Response
    -- which doesn't say what went wrong, as that could be a secret
    """  #83 (line in Coconut source)
    if (_coconut.isinstance)(exc, InvalidRequest):  #84 (line in Coconut source)
        return _coconut_tail_call_of(responseLBS)(badRequest400, plainText, b"Bad Request")  #84 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(internalServerError500, plainText, b"Something went wrong")  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultOnExceptionResponse)  #79 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def exceptionResponseForDebug(exc: BaseException) -> Response:  #89 (line in Coconut source)
    """
    exceptionResponseForDebug :: SomeException -> Response
    -- which does say
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(  #94 (line in Coconut source)
        internalServerError500,  #95 (line in Coconut source)
        plainText,  #96 (line in Coconut source)
        f"Exception: {type(exc).__name__}: {exc}".encode())  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptionResponseForDebug)  #89 (line in Coconut source)


plainText: _coconut.typing.Sequence[Header] = [(hContentType, b"text/plain; charset=utf-8"),]  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


class Settings(_coconut.NamedTuple("Settings", [("settingsPort", 'Port'), ("settingsHost", 'HostPreference'), ("settingsOnException", '_coconut.typing.Callable[[Maybe[Request], BaseException], IO[Unit]]'), ("settingsOnExceptionResponse", '_coconut.typing.Callable[[BaseException], Response]'), ("settingsOnOpen", '_coconut.typing.Callable[[SockAddr], IO[bool]]'), ("settingsOnClose", '_coconut.typing.Callable[[SockAddr], IO[Unit]]'), ("settingsTimeout", 'int'), ("settingsBeforeMainLoop", 'IO[T.Any]'), ("settingsNoParsePath", 'bool'), ("settingsInstallShutdownHandler", '_coconut.typing.Callable[[IO[Unit]], IO[T.Any]]'), ("settingsServerName", 'bytes'), ("settingsMaximumBodyFlush", 'Maybe[int]'), ("settingsLogger", '_coconut.typing.Callable[[Request, Status, Maybe[int]], IO[T.Any]]'), ("settingsGracefulShutdownTimeout", 'Maybe[int]'), ("settingsAltSvc", 'Maybe[bytes]'), ("settingsHTTP2Enabled", 'bool'), ("settingsServerPushLogger", '_coconut.typing.Callable[[Request, bytes, int], IO[T.Any]]')])):  #104 (line in Coconut source)
    """
    data Settings
    -- see defaultSettings, and the functions that change one: setPort, ...
    """  #132 (line in Coconut source)

    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('settingsPort', 'settingsHost', 'settingsOnException', 'settingsOnExceptionResponse', 'settingsOnOpen', 'settingsOnClose', 'settingsTimeout', 'settingsBeforeMainLoop', 'settingsNoParsePath', 'settingsInstallShutdownHandler', 'settingsServerName', 'settingsMaximumBodyFlush', 'settingsLogger', 'settingsGracefulShutdownTimeout', 'settingsAltSvc', 'settingsHTTP2Enabled', 'settingsServerPushLogger')  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        settingsPort: Port  #104 (line in Coconut source)
        settingsHost: HostPreference  #104 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[Request], BaseException], IO[Unit]]  #104 (line in Coconut source)
        settingsOnExceptionResponse: _coconut.typing.Callable[[BaseException], Response]  #104 (line in Coconut source)
        settingsOnOpen: _coconut.typing.Callable[[SockAddr], IO[bool]]  #104 (line in Coconut source)
        settingsOnClose: _coconut.typing.Callable[[SockAddr], IO[Unit]]  #104 (line in Coconut source)
        settingsTimeout: int  #104 (line in Coconut source)
        settingsBeforeMainLoop: IO[T.Any]  #104 (line in Coconut source)
        settingsNoParsePath: bool  #104 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]  #104 (line in Coconut source)
        settingsServerName: bytes  #104 (line in Coconut source)
        settingsMaximumBodyFlush: Maybe[int]  #104 (line in Coconut source)
        settingsLogger: _coconut.typing.Callable[[Request, Status, Maybe[int]], IO[T.Any]]  #104 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]  #104 (line in Coconut source)
        settingsAltSvc: Maybe[bytes]  #104 (line in Coconut source)
        settingsHTTP2Enabled: bool  #104 (line in Coconut source)
        settingsServerPushLogger: _coconut.typing.Callable[[Request, bytes, int], IO[T.Any]]  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settingsPort, settingsHost, settingsOnException, settingsOnExceptionResponse, settingsOnOpen, settingsOnClose, settingsTimeout, settingsBeforeMainLoop, settingsNoParsePath, settingsInstallShutdownHandler, settingsServerName, settingsMaximumBodyFlush, settingsLogger, settingsGracefulShutdownTimeout, settingsAltSvc, settingsHTTP2Enabled, settingsServerPushLogger,) = _coconut.data_field_getters(17)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    def __new__(cls,  #104 (line in Coconut source)
        settingsPort: Port=3000,  #105 (line in Coconut source)
        settingsHost: HostPreference="*4",  #106 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[Request], BaseException], IO[  #107 (line in Coconut source)
            Unit]  #108 (line in Coconut source)
        ]=defaultOnException,  #109 (line in Coconut source)
        settingsOnExceptionResponse: _coconut.typing.Callable[[BaseException], Response]=defaultOnExceptionResponse,  #110 (line in Coconut source)
        settingsOnOpen: _coconut.typing.Callable[[SockAddr], IO[bool]]=const(IO.__pure__(True)),  #111 (line in Coconut source)
        settingsOnClose: _coconut.typing.Callable[[SockAddr], IO[Unit]]=const(IO.__pure__(())),  #112 (line in Coconut source)
        settingsTimeout: int=30,  #113 (line in Coconut source)
        settingsBeforeMainLoop: IO[T.Any]=IO.__pure__(()),  #114 (line in Coconut source)
        settingsNoParsePath: bool=False,  #115 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]=const(IO.__pure__(())),  #116 (line in Coconut source)
        settingsServerName: bytes=b"Warp/" + warpVersion.encode(),  #117 (line in Coconut source)
        settingsMaximumBodyFlush: Maybe[int]=Just(8192),  #118 (line in Coconut source)
        settingsLogger: _coconut.typing.Callable[[Request, Status, Maybe[int]], IO[  #119 (line in Coconut source)
            T.Any]]=  #120 (line in Coconut source)
        lambda _, _status, _size: IO.__pure__(()),  #121 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]=nothing,  #122 (line in Coconut source)
        settingsAltSvc: Maybe[bytes]=nothing,  #123 (line in Coconut source)
        settingsHTTP2Enabled: bool=True,  #124 (line in Coconut source)
        settingsServerPushLogger: _coconut.typing.Callable[[Request, bytes, int], IO[  #125 (line in Coconut source)
            T.Any]]=  #126 (line in Coconut source)
        lambda _, _path, _size: IO.__pure__(())):  #127 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (settingsPort, settingsHost, settingsOnException, settingsOnExceptionResponse, settingsOnOpen, settingsOnClose, settingsTimeout, settingsBeforeMainLoop, settingsNoParsePath, settingsInstallShutdownHandler, settingsServerName, settingsMaximumBodyFlush, settingsLogger, settingsGracefulShutdownTimeout, settingsAltSvc, settingsHTTP2Enabled, settingsServerPushLogger))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16]}  #104 (line in Coconut source)
        _field_defaults = {"settingsPort": __new__.__defaults__[0], "settingsHost": __new__.__defaults__[1], "settingsOnException": __new__.__defaults__[2], "settingsOnExceptionResponse": __new__.__defaults__[3], "settingsOnOpen": __new__.__defaults__[4], "settingsOnClose": __new__.__defaults__[5], "settingsTimeout": __new__.__defaults__[6], "settingsBeforeMainLoop": __new__.__defaults__[7], "settingsNoParsePath": __new__.__defaults__[8], "settingsInstallShutdownHandler": __new__.__defaults__[9], "settingsServerName": __new__.__defaults__[10], "settingsMaximumBodyFlush": __new__.__defaults__[11], "settingsLogger": __new__.__defaults__[12], "settingsGracefulShutdownTimeout": __new__.__defaults__[13], "settingsAltSvc": __new__.__defaults__[14], "settingsHTTP2Enabled": __new__.__defaults__[15], "settingsServerPushLogger": __new__.__defaults__[16]}  #104 (line in Coconut source)

    def __repr__(self) -> str:  #134 (line in Coconut source)
        return f"<Settings {self.settingsHost}:{self.settingsPort}>"  #134 (line in Coconut source)


    #: defaultSettings :: Settings

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settingsPort', 'settingsHost', 'settingsOnException', 'settingsOnExceptionResponse', 'settingsOnOpen', 'settingsOnClose', 'settingsTimeout', 'settingsBeforeMainLoop', 'settingsNoParsePath', 'settingsInstallShutdownHandler', 'settingsServerName', 'settingsMaximumBodyFlush', 'settingsLogger', 'settingsGracefulShutdownTimeout', 'settingsAltSvc', 'settingsHTTP2Enabled', 'settingsServerPushLogger'))  #134 (line in Coconut source)

defaultSettings: Settings = Settings()  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def setPort(port: Port, settings: Settings) -> Settings:  #141 (line in Coconut source)
    """
    setPort :: Port -> Settings -> Settings
    -- 3000 by default
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsPort=port)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPort)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def setHost(host: HostPreference, settings: Settings) -> Settings:  #149 (line in Coconut source)
    """
    setHost :: HostPreference -> Settings -> Settings
    -- which addresses to listen on: "*4", the default, is all of them, and
    --  "127.0.0.1" is only for this computer
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsHost=host)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHost)  #149 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def setOnException(  #158 (line in Coconut source)
    handler: _coconut.typing.Callable[[Maybe[Request], BaseException], IO[Unit]],  #159 (line in Coconut source)
    settings: Settings  #160 (line in Coconut source)
    ) -> Settings:  #161 (line in Coconut source)
    """
    setOnException :: (Maybe Request -> SomeException -> IO ()) -> Settings -> Settings
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnException=handler)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnException)  #158 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def setOnExceptionResponse(  #168 (line in Coconut source)
    handler: _coconut.typing.Callable[[BaseException], Response],  #169 (line in Coconut source)
    settings: Settings  #170 (line in Coconut source)
    ) -> Settings:  #171 (line in Coconut source)
    """
    setOnExceptionResponse :: (SomeException -> Response) -> Settings -> Settings
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnExceptionResponse=handler)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnExceptionResponse)  #168 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def setOnOpen(handler: _coconut.typing.Callable[[SockAddr], IO[bool]], settings: Settings) -> Settings:  #178 (line in Coconut source)
    """
    setOnOpen :: (SockAddr -> IO Bool) -> Settings -> Settings
    -- called for each connection, which is closed if it gives False
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnOpen=handler)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnOpen)  #178 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def setOnClose(handler: _coconut.typing.Callable[[SockAddr], IO[Unit]], settings: Settings) -> Settings:  #186 (line in Coconut source)
    """
    setOnClose :: (SockAddr -> IO ()) -> Settings -> Settings
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnClose=handler)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnClose)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def setTimeout(seconds: int, settings: Settings) -> Settings:  #193 (line in Coconut source)
    """
    setTimeout :: Int -> Settings -> Settings
    -- how many seconds to wait for the client, 30 by default
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsTimeout=seconds)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTimeout)  #193 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def setBeforeMainLoop(action: IO[T.Any], settings: Settings) -> Settings:  #201 (line in Coconut source)
    """
    setBeforeMainLoop :: IO () -> Settings -> Settings
    -- what to do once it's listening
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsBeforeMainLoop=action)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setBeforeMainLoop)  #201 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def setNoParsePath(no_parse: bool, settings: Settings) -> Settings:  #209 (line in Coconut source)
    """
    setNoParsePath :: Bool -> Settings -> Settings
    -- leave requests' pathInfo empty
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsNoParsePath=no_parse)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNoParsePath)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def setInstallShutdownHandler(  #217 (line in Coconut source)
    install: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]],  #218 (line in Coconut source)
    settings: Settings  #219 (line in Coconut source)
    ) -> Settings:  #220 (line in Coconut source)
    """
    setInstallShutdownHandler :: (IO () -> IO ()) -> Settings -> Settings
    -- given an action that has the server stop listening, and end once the
    --  connections that there are do, or once setGracefulShutdownTimeout is up
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsInstallShutdownHandler=install)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInstallShutdownHandler)  #217 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def setGracefulShutdownTimeout(seconds: Maybe[int], settings: Settings) -> Settings:  #229 (line in Coconut source)
    """
    setGracefulShutdownTimeout :: Maybe Int -> Settings -> Settings
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsGracefulShutdownTimeout=seconds)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setGracefulShutdownTimeout)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def setServerName(name: bytes, settings: Settings) -> Settings:  #236 (line in Coconut source)
    """
    setServerName :: ByteString -> Settings -> Settings
    -- for the Server header, which there isn't one of if this is empty
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsServerName=name)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setServerName)  #236 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def setMaximumBodyFlush(size: Maybe[int], settings: Settings) -> Settings:  #244 (line in Coconut source)
    """
    setMaximumBodyFlush :: Maybe Int -> Settings -> Settings
    -- how much of a body that the application didn't read to skip over, so
    --  that the connection can be used again
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsMaximumBodyFlush=size)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaximumBodyFlush)  #244 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def setLogger(  #253 (line in Coconut source)
    logger: _coconut.typing.Callable[[Request, Status, Maybe[int]], IO[T.Any]],  #254 (line in Coconut source)
    settings: Settings  #255 (line in Coconut source)
    ) -> Settings:  #256 (line in Coconut source)
    """
    setLogger :: (Request -> Status -> Maybe Integer -> IO ()) -> Settings -> Settings
    -- called for each response, with the size of its file if it has one
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsLogger=logger)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogger)  #253 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def setAltSvc(value: bytes, settings: Settings) -> Settings:  #264 (line in Coconut source)
    """
    setAltSvc :: ByteString -> Settings -> Settings
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsAltSvc=Just(value))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAltSvc)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def altSvc(settings: Settings) -> ResponseHeaders:  #271 (line in Coconut source)
    """The header that setAltSvc asks for."""  #272 (line in Coconut source)
    return _coconut_tail_call_of(maybe)([], lambda value: [(_ALT_SVC, value),], settings.settingsAltSvc)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(altSvc)  #271 (line in Coconut source)


_ALT_SVC = mk(b"Alt-Svc")  #276 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def setHTTP2Disabled(settings: Settings) -> Settings:  #279 (line in Coconut source)
    """
    setHTTP2Disabled :: Settings -> Settings
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsHTTP2Enabled=False)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHTTP2Disabled)  #279 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def setServerPushLogger(  #286 (line in Coconut source)
    logger: _coconut.typing.Callable[[Request, bytes, int], IO[T.Any]],  #287 (line in Coconut source)
    settings: Settings  #288 (line in Coconut source)
    ) -> Settings:  #289 (line in Coconut source)
    """
    setServerPushLogger :: (Request -> ByteString -> Integer -> IO ()) -> Settings -> Settings
    -- called for each file that's pushed, with its path and size
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsServerPushLogger=logger)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setServerPushLogger)  #286 (line in Coconut source)


def getPort(settings: Settings) -> Port:  #297 (line in Coconut source)
    """
    getPort :: Settings -> Port
    """  #300 (line in Coconut source)
    return settings.settingsPort  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPort)  #297 (line in Coconut source)


def getHost(settings: Settings) -> HostPreference:  #304 (line in Coconut source)
    """
    getHost :: Settings -> HostPreference
    """  #307 (line in Coconut source)
    return settings.settingsHost  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHost)  #304 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def tell(settings: Settings, req: Maybe[Request], exc: BaseException) -> Unit:  #311 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(settings.settingsOnException(req, exc))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #311 (line in Coconut source)


__all__ = [  #315 (line in Coconut source)
    "altSvc",  #316 (line in Coconut source)
    "defaultOnException",  #317 (line in Coconut source)
    "defaultOnExceptionResponse",  #318 (line in Coconut source)
    "defaultSettings",  #319 (line in Coconut source)
    "defaultShouldDisplayException",  #320 (line in Coconut source)
    "exceptionResponseForDebug",  #321 (line in Coconut source)
    "getHost",  #322 (line in Coconut source)
    "getPort",  #323 (line in Coconut source)
    "HostPreference",  #324 (line in Coconut source)
    "InvalidRequest",  #325 (line in Coconut source)
    "plainText",  #326 (line in Coconut source)
    "Port",  #327 (line in Coconut source)
    "setAltSvc",  #328 (line in Coconut source)
    "setBeforeMainLoop",  #329 (line in Coconut source)
    "setGracefulShutdownTimeout",  #330 (line in Coconut source)
    "setHost",  #331 (line in Coconut source)
    "setHTTP2Disabled",  #332 (line in Coconut source)
    "setInstallShutdownHandler",  #333 (line in Coconut source)
    "setLogger",  #334 (line in Coconut source)
    "setMaximumBodyFlush",  #335 (line in Coconut source)
    "setNoParsePath",  #336 (line in Coconut source)
    "setOnClose",  #337 (line in Coconut source)
    "setOnException",  #338 (line in Coconut source)
    "setOnExceptionResponse",  #339 (line in Coconut source)
    "setOnOpen",  #340 (line in Coconut source)
    "setPort",  #341 (line in Coconut source)
    "setServerName",  #342 (line in Coconut source)
    "setServerPushLogger",  #343 (line in Coconut source)
    "setTimeout",  #344 (line in Coconut source)
    "Settings",  #345 (line in Coconut source)
    "tell",  #346 (line in Coconut source)
    "warpVersion"]  #347 (line in Coconut source)
