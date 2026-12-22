#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x237d702c

# Compiled with Coconut version 3.4.0-post_dev20
# This file was compiled from ../../../../prelude-source/Network/Wai/Middleware/RequestLogger.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Middleware.RequestLogger (from the wai-extra package): writing down
each request, and what the answer was.

    logStdoutDev                # a Middleware, for while you're writing something: several lines, in color
    logStdout                   # one line, as Apache does

    logger = await mkRequestLogger(defaultRequestLoggerSettings._replace(
        outputFormat=Apache(FromHeader()), destination=Handle(handle)
    ))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import fractions as _fractions  #13 (line in Coconut source)
import threading as _threading  #14 (line in Coconut source)
import time as _time  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.classes import bind  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.io import unIO  #19 (line in Coconut source)
from prelude.base.show import show  #20 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Nothing  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.base.types import maybe  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #22 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #23 (line in Coconut source)
from prelude.Data.IORef import newIORef  #23 (line in Coconut source)
from prelude.Data.List import lookup  #24 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #25 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAccept  #26 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #27 (line in Coconut source)
from prelude.Network.Wai import Application  #28 (line in Coconut source)
from prelude.Network.Wai import KnownLength  #28 (line in Coconut source)
from prelude.Network.Wai import Middleware  #28 (line in Coconut source)
from prelude.Network.Wai import Request  #28 (line in Coconut source)
from prelude.Network.Wai import Response  #28 (line in Coconut source)
from prelude.Network.Wai import ResponseRaw  #28 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #28 (line in Coconut source)
from prelude.Network.Wai import consumeRequestBodyStrict  #28 (line in Coconut source)
from prelude.Network.Wai import responseHeaders  #28 (line in Coconut source)
from prelude.Network.Wai import responseStatus  #28 (line in Coconut source)
from prelude.Network.Wai import setRequestBodyChunks  #28 (line in Coconut source)
from prelude.Network.Wai.Header import contentLength  #41 (line in Coconut source)
from prelude.Network.Wai.Parse import Param  #42 (line in Coconut source)
from prelude.Network.Wai.Parse import getRequestBodyType  #42 (line in Coconut source)
from prelude.Network.Wai.Parse import lbsBackEnd  #42 (line in Coconut source)
from prelude.Network.Wai.Parse import noLimitParseRequestBodyOptions  #42 (line in Coconut source)
from prelude.Network.Wai.Parse import sinkRequestBodyEx  #42 (line in Coconut source)
from prelude.System.Console.ANSI import Color  #43 (line in Coconut source)
from prelude.System.Console.ANSI import Cyan  #43 (line in Coconut source)
from prelude.System.Console.ANSI import Dull  #43 (line in Coconut source)
from prelude.System.Console.ANSI import Foreground  #43 (line in Coconut source)
from prelude.System.Console.ANSI import Green  #43 (line in Coconut source)
from prelude.System.Console.ANSI import Magenta  #43 (line in Coconut source)
from prelude.System.Console.ANSI import Red  #43 (line in Coconut source)
from prelude.System.Console.ANSI import Reset  #43 (line in Coconut source)
from prelude.System.Console.ANSI import SetColor  #43 (line in Coconut source)
from prelude.System.Console.ANSI import White  #43 (line in Coconut source)
from prelude.System.Console.ANSI import Yellow  #43 (line in Coconut source)
from prelude.System.Console.ANSI import Blue  #43 (line in Coconut source)
from prelude.System.Console.ANSI import setSGRCode  #43 (line in Coconut source)
import prelude.System.IO as _IO  #44 (line in Coconut source)


class _coconut_union_IPAddrSource(_coconut.union_base):  #47 (line in Coconut source)
    """
    data IPAddrSource = FromSocket | FromHeader | FromFallback
    -- where to get the client's address from: the connection, the X-Real-IP
    --  or X-Forwarded-For header, or whichever there is
    """  #52 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FromSocket], _coconut.typing.Type[FromHeader], _coconut.typing.Type[FromFallback]], ...]]'  #47 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IPAddrSource]]'  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _coconut_union_variants = ('FromSocket', 'FromHeader', 'FromFallback')  #47 (line in Coconut source)
_coconut.class_named(_coconut_py_str('IPAddrSource'))(_coconut_union_IPAddrSource)  #47 (line in Coconut source)
class FromSocket(_coconut_union_IPAddrSource, _coconut.collections.namedtuple("FromSocket", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class FromHeader(_coconut_union_IPAddrSource, _coconut.collections.namedtuple("FromHeader", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class FromFallback(_coconut_union_IPAddrSource, _coconut.collections.namedtuple("FromFallback", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)



if TYPE_CHECKING:  #47 (line in Coconut source)
    IPAddrSource = FromSocket | FromHeader | FromFallback  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _coconut_union_IPAddrSource.__union_variants__ = (FromSocket, FromHeader, FromFallback)  #47 (line in Coconut source)
    _coconut_union_IPAddrSource.__union__ = _coconut_union_IPAddrSource  #47 (line in Coconut source)
    IPAddrSource = _coconut_union_IPAddrSource  #47 (line in Coconut source)

class ApacheSettings(_coconut.typing.NamedTuple("ApacheSettings", [("apacheIPAddrSource", 'IPAddrSource'), ("apacheUserGetter", '_coconut.typing.Callable[[Request], Maybe[bytes]]'), ("apacheRequestFilter", '_coconut.typing.Callable[[Request, Response], bool]')])):  #58 (line in Coconut source)
    """
    data ApacheSettings
    """  #65 (line in Coconut source)


#: defaultApacheSettings :: ApacheSettings
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('apacheIPAddrSource', 'apacheUserGetter', 'apacheRequestFilter')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        apacheIPAddrSource: IPAddrSource  #58 (line in Coconut source)
        apacheUserGetter: _coconut.typing.Callable[[Request], Maybe[bytes]]  #58 (line in Coconut source)
        apacheRequestFilter: _coconut.typing.Callable[[Request, Response], bool]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (apacheIPAddrSource, apacheUserGetter, apacheRequestFilter,) = _coconut.data_field_getters(3)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    def __new__(cls,  #58 (line in Coconut source)
        apacheIPAddrSource: IPAddrSource=FromSocket(),  #59 (line in Coconut source)
        apacheUserGetter: _coconut.typing.Callable[[Request], Maybe[bytes]]=const(nothing),  #60 (line in Coconut source)
        apacheRequestFilter: _coconut.typing.Callable[[Request, Response], bool]=const(True)):  #61 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (apacheIPAddrSource, apacheUserGetter, apacheRequestFilter))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #58 (line in Coconut source)
        _field_defaults = {"apacheIPAddrSource": __new__.__defaults__[0], "apacheUserGetter": __new__.__defaults__[1], "apacheRequestFilter": __new__.__defaults__[2]}  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('apacheIPAddrSource', 'apacheUserGetter', 'apacheRequestFilter'))  #58 (line in Coconut source)

defaultApacheSettings: ApacheSettings = ApacheSettings()  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def setApacheIPAddrSource(source: IPAddrSource, settings: ApacheSettings) -> ApacheSettings:  #72 (line in Coconut source)
    """
    setApacheIPAddrSource :: IPAddrSource -> ApacheSettings -> ApacheSettings
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(apacheIPAddrSource=source)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setApacheIPAddrSource)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def setApacheRequestFilter(pred: _coconut.typing.Callable[[Request, Response], bool], settings: ApacheSettings) -> ApacheSettings:  #79 (line in Coconut source)
    """
    setApacheRequestFilter :: (Request -> Response -> Bool) -> ApacheSettings -> ApacheSettings
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(apacheRequestFilter=pred)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setApacheRequestFilter)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def setApacheUserGetter(getter: _coconut.typing.Callable[[Request], Maybe[bytes]], settings: ApacheSettings) -> ApacheSettings:  #86 (line in Coconut source)
    """
    setApacheUserGetter :: (Request -> Maybe ByteString) -> ApacheSettings -> ApacheSettings
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(apacheUserGetter=getter)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setApacheUserGetter)  #86 (line in Coconut source)


class DetailedSettings(_coconut.typing.NamedTuple("DetailedSettings", [("useColors", 'bool'), ("mModifyParams", 'Maybe[_coconut.typing.Callable[[Param], Maybe[Param]]]'), ("mFilterRequests", 'Maybe[_coconut.typing.Callable[[Request, Response], bool]]'), ("mPrelogRequests", 'bool')])):  #93 (line in Coconut source)
    """
    data DetailedSettings = DetailedSettings {
        useColors :: Bool, mModifyParams :: Maybe (Param -> Maybe Param),
        mFilterRequests :: Maybe (Request -> Response -> Bool), mPrelogRequests :: Bool
    }
    -- mModifyParams is for leaving out passwords, and so on
    """  #105 (line in Coconut source)


#: defaultDetailedSettings :: DetailedSettings
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('useColors', 'mModifyParams', 'mFilterRequests', 'mPrelogRequests')  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        useColors: bool  #93 (line in Coconut source)
        mModifyParams: Maybe[_coconut.typing.Callable[[Param], Maybe[Param]]]  #93 (line in Coconut source)
        mFilterRequests: Maybe[_coconut.typing.Callable[[Request, Response], bool]]  #93 (line in Coconut source)
        mPrelogRequests: bool  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (useColors, mModifyParams, mFilterRequests, mPrelogRequests,) = _coconut.data_field_getters(4)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    def __new__(cls,  #93 (line in Coconut source)
        useColors: bool=True,  #94 (line in Coconut source)
        mModifyParams: Maybe[_coconut.typing.Callable[[Param], Maybe[Param]]]=nothing,  #95 (line in Coconut source)
        mFilterRequests: Maybe[_coconut.typing.Callable[[Request, Response], bool]]=nothing,  #96 (line in Coconut source)
        mPrelogRequests: bool=False):  #97 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (useColors, mModifyParams, mFilterRequests, mPrelogRequests))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #93 (line in Coconut source)
        _field_defaults = {"useColors": __new__.__defaults__[0], "mModifyParams": __new__.__defaults__[1], "mFilterRequests": __new__.__defaults__[2], "mPrelogRequests": __new__.__defaults__[3]}  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('useColors', 'mModifyParams', 'mFilterRequests', 'mPrelogRequests'))  #93 (line in Coconut source)

defaultDetailedSettings: DetailedSettings = DetailedSettings()  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)

#: type OutputFormatter = ZonedDate -> Request -> Status -> Maybe Integer -> LogStr
#: -- given the time, the request, the response's status, and its length
if TYPE_CHECKING:  #113 (line in Coconut source)
    OutputFormatter: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[str, Request, Status, Maybe[int]], str]'  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    OutputFormatter = _coconut_type_alias('OutputFormatter', '_coconut.typing.Callable[[str, Request, Status, Maybe[int]], str]', _coconut.globals())  #113 (line in Coconut source)

#: type OutputFormatterWithDetails =
#: --  ZonedDate -> Request -> Status -> Maybe Integer -> NominalDiffTime -> [ByteString] -> Builder -> LogStr
#: -- given how long it took and the request's body too
if TYPE_CHECKING:  #117 (line in Coconut source)
    OutputFormatterWithDetails: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[str, Request, Status, Maybe[int], NominalDiffTime, bytes], str]'  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    OutputFormatterWithDetails = _coconut_type_alias('OutputFormatterWithDetails', '_coconut.typing.Callable[[str, Request, Status, Maybe[int], NominalDiffTime, bytes], str]', _coconut.globals())  #117 (line in Coconut source)



class _coconut_union_OutputFormat(_coconut.union_base):  #120 (line in Coconut source)
    """
    data OutputFormat
        = Apache IPAddrSource | ApacheWithSettings ApacheSettings
        | Detailed Bool | DetailedWithSettings DetailedSettings
        | CustomOutputFormat OutputFormatter | CustomOutputFormatWithDetails OutputFormatterWithDetails
    """  #126 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    if TYPE_CHECKING:  #120 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Apache], _coconut.typing.Type[ApacheWithSettings], _coconut.typing.Type[Detailed], _coconut.typing.Type[DetailedWithSettings], _coconut.typing.Type[CustomOutputFormat], _coconut.typing.Type[CustomOutputFormatWithDetails]], ...]]'  #120 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OutputFormat]]'  #120 (line in Coconut source)
    else:  #120 (line in Coconut source)
        _coconut_union_variants = ('Apache', 'ApacheWithSettings', 'Detailed', 'DetailedWithSettings', 'CustomOutputFormat', 'CustomOutputFormatWithDetails')  #120 (line in Coconut source)
_coconut.class_named(_coconut_py_str('OutputFormat'))(_coconut_union_OutputFormat)  #120 (line in Coconut source)
class Apache(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("Apache", [("source", 'IPAddrSource')]), _coconut.union_variant):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('source',)  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        source: IPAddrSource  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source',))  #127 (line in Coconut source)
class ApacheWithSettings(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("ApacheWithSettings", [("settings", 'ApacheSettings')]), _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('settings',)  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        settings: ApacheSettings  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settings,) = _coconut.data_field_getters(1)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settings',))  #128 (line in Coconut source)
class Detailed(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("Detailed", [("colors", 'bool')]), _coconut.union_variant):  #129 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('colors',)  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        colors: bool  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (colors,) = _coconut.data_field_getters(1)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('colors',))  #129 (line in Coconut source)
class DetailedWithSettings(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("DetailedWithSettings", [("settings", 'DetailedSettings')]), _coconut.union_variant):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('settings',)  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        settings: DetailedSettings  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settings,) = _coconut.data_field_getters(1)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settings',))  #130 (line in Coconut source)
class CustomOutputFormat(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("CustomOutputFormat", [("formatter", 'OutputFormatter')]), _coconut.union_variant):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('formatter',)  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        formatter: OutputFormatter  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatter,) = _coconut.data_field_getters(1)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatter',))  #131 (line in Coconut source)
class CustomOutputFormatWithDetails(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("CustomOutputFormatWithDetails", [("formatter", 'OutputFormatterWithDetails')]), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('formatter',)  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        formatter: OutputFormatterWithDetails  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatter,) = _coconut.data_field_getters(1)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatter',))  #132 (line in Coconut source)


#: type Callback = LogStr -> IO ()
if TYPE_CHECKING:  #120 (line in Coconut source)
    OutputFormat = Apache | ApacheWithSettings | Detailed | DetailedWithSettings | CustomOutputFormat | CustomOutputFormatWithDetails  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    _coconut_union_OutputFormat.__union_variants__ = (Apache, ApacheWithSettings, Detailed, DetailedWithSettings, CustomOutputFormat, CustomOutputFormatWithDetails)  #120 (line in Coconut source)
    _coconut_union_OutputFormat.__union__ = _coconut_union_OutputFormat  #120 (line in Coconut source)
    OutputFormat = _coconut_union_OutputFormat  #120 (line in Coconut source)

if TYPE_CHECKING:  #136 (line in Coconut source)
    Callback: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[str], IO[T.Any]]'  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    Callback = _coconut_type_alias('Callback', '_coconut.typing.Callable[[str], IO[T.Any]]', _coconut.globals())  #136 (line in Coconut source)



class _coconut_union_Destination(_coconut.union_base):  #139 (line in Coconut source)
    """
    data Destination = Handle Handle | Callback Callback
    """  #142 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    if TYPE_CHECKING:  #139 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Handle], _coconut.typing.Type[Callback_]], ...]]'  #139 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Destination]]'  #139 (line in Coconut source)
    else:  #139 (line in Coconut source)
        _coconut_union_variants = ('Handle', 'Callback_')  #139 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Destination'))(_coconut_union_Destination)  #139 (line in Coconut source)
class Handle(_coconut_union_Destination, _coconut.typing.NamedTuple("Handle", [("handle", '_IO.Handle')]), _coconut.union_variant):  #143 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ('handle',)  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        handle: _IO.Handle  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handle,) = _coconut.data_field_getters(1)  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handle',))  #143 (line in Coconut source)
class Callback_(_coconut_union_Destination, _coconut.typing.NamedTuple("Callback_", [("func", 'Callback')]), _coconut.union_variant):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('func',)  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        func: Callback  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #144 (line in Coconut source)


if TYPE_CHECKING:  #139 (line in Coconut source)
    Destination = Handle | Callback_  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    _coconut_union_Destination.__union_variants__ = (Handle, Callback_)  #139 (line in Coconut source)
    _coconut_union_Destination.__union__ = _coconut_union_Destination  #139 (line in Coconut source)
    Destination = _coconut_union_Destination  #139 (line in Coconut source)

class RequestLoggerSettings(_coconut.typing.NamedTuple("RequestLoggerSettings", [("outputFormat", 'OutputFormat'), ("autoFlush", 'bool'), ("destination", 'Destination')])):  #147 (line in Coconut source)
    """
    data RequestLoggerSettings = RequestLoggerSettings {outputFormat :: OutputFormat, autoFlush :: Bool, destination :: Destination}
    """  #154 (line in Coconut source)


#: defaultRequestLoggerSettings :: RequestLoggerSettings
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('outputFormat', 'autoFlush', 'destination')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        outputFormat: OutputFormat  #147 (line in Coconut source)
        autoFlush: bool  #147 (line in Coconut source)
        destination: Destination  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outputFormat, autoFlush, destination,) = _coconut.data_field_getters(3)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    def __new__(cls,  #147 (line in Coconut source)
        outputFormat: OutputFormat=Detailed(True),  #148 (line in Coconut source)
        autoFlush: bool=True,  #149 (line in Coconut source)
        destination: Destination=Handle(_IO.stdout)):  #150 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outputFormat, autoFlush, destination))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #147 (line in Coconut source)
        _field_defaults = {"outputFormat": __new__.__defaults__[0], "autoFlush": __new__.__defaults__[1], "destination": __new__.__defaults__[2]}  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outputFormat', 'autoFlush', 'destination'))  #147 (line in Coconut source)

defaultRequestLoggerSettings: RequestLoggerSettings = RequestLoggerSettings()  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)


if TYPE_CHECKING:  #161 (line in Coconut source)
    def _writer(destination: Destination, flushes: bool) -> _coconut.typing.Callable[[str], IO[T.Any]]:  #161 (line in Coconut source)
        """How to write something to the destination, all at once."""  #161 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #161 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(destination: Destination, flushes: bool) -> None:  #161 (line in Coconut source)
        if _coconut.isinstance(destination, Callback_) or _coconut.isinstance(destination, Handle):  #161 (line in Coconut source)
            pass  #161 (line in Coconut source)
        else:  #161 (line in Coconut source)
            _coconut.match_must_be_total(destination)  #161 (line in Coconut source)

else:  #161 (line in Coconut source)
    @_coconut_match_params('1 destination, flushes', {"destination": 'Destination', "flushes": 'bool', "return": '_coconut.typing.Callable[[str], IO[T.Any]]'})  #161 (line in Coconut source)
    def _writer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)
        """How to write something to the destination, all at once."""  #161 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        if TYPE_CHECKING:  #161 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #161 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        if not _coconut_match_check_0:  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #164 (line in Coconut source)
                func = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 2:  #164 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Callback_):  #164 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Callback_ and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Callback_, 'Callback_', 1)  #164 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1[0]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                func = _coconut_match_set_name_func  #164 (line in Coconut source)

                return func  #164 (line in Coconut source)

        if not _coconut_match_check_0:  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_sentinel  #165 (line in Coconut source)
                _coconut_match_set_name_flushes = _coconut_sentinel  #165 (line in Coconut source)
                handle = _coconut_sentinel  #165 (line in Coconut source)
                flushes = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("flushes" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #165 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("flushes")  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Handle):  #165 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Handle and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Handle, 'Handle', 1)  #165 (line in Coconut source)
                    _coconut_match_set_name_flushes = _coconut_match_temp_3  #165 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #165 (line in Coconut source)
                        _coconut_match_set_name_handle = _coconut_match_temp_4[0]  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_0 = True  #165 (line in Coconut source)
            if _coconut_match_check_0:  #165 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #165 (line in Coconut source)
                flushes = _coconut_match_set_name_flushes  #165 (line in Coconut source)

                _coconut_where_lock_0 = _threading.Lock()  #167 (line in Coconut source)


                return lambda text: IO(lambda: _write_to(_coconut_where_lock_0, handle, text, flushes))  #166 (line in Coconut source)


        if _coconut_match_check_0 is False:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _writer:', _coconut_match_args)  #161 (line in Coconut source)




def _write_to(lock: T.Any, handle: _IO.Handle, text: str, flushes: bool) -> Unit:  #170 (line in Coconut source)
    with lock:  #171 (line in Coconut source)
        unIO(_IO.hPutStr(handle, text))  #172 (line in Coconut source)
        return unIO(_IO.hFlush(handle)) if flushes else ()  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_to)  #170 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def mkRequestLogger(settings: RequestLoggerSettings) -> IO[Middleware]:  #176 (line in Coconut source)
    """
    mkRequestLogger :: RequestLoggerSettings -> IO Middleware
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(_logger(settings.outputFormat, _writer(settings.destination, settings.autoFlush)))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkRequestLogger)  #176 (line in Coconut source)


if TYPE_CHECKING:  #183 (line in Coconut source)
    _Write: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[str], IO[T.Any]]'  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    _Write = _coconut_type_alias('_Write', '_coconut.typing.Callable[[str], IO[T.Any]]', _coconut.globals())  #183 (line in Coconut source)



if TYPE_CHECKING:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def _logger(format: OutputFormat, write: _Write) -> Middleware:  #186 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #186 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(format: OutputFormat, write: _Write) -> None:  #186 (line in Coconut source)
        if _coconut.isinstance(format, Apache) or _coconut.isinstance(format, ApacheWithSettings) or _coconut.isinstance(format, Detailed) or _coconut.isinstance(format, DetailedWithSettings) or _coconut.isinstance(format, CustomOutputFormat) or _coconut.isinstance(format, CustomOutputFormatWithDetails):  #186 (line in Coconut source)
            pass  #186 (line in Coconut source)
        else:  #186 (line in Coconut source)
            _coconut.match_must_be_total(format)  #186 (line in Coconut source)

else:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    @_coconut_match_params('1 format, write', {"format": 'OutputFormat', "write": '_Write', "return": 'Middleware'})  #187 (line in Coconut source)
    def _logger(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        if TYPE_CHECKING:  #186 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #186 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #186 (line in Coconut source)
        if not _coconut_match_check_1:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if TYPE_CHECKING:  #188 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #188 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #188 (line in Coconut source)
                source = _coconut_sentinel  #188 (line in Coconut source)
                write = _coconut_sentinel  #188 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #188 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #188 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Apache):  #188 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Apache and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Apache, 'Apache', 1)  #188 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_6  #188 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #188 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_7[0]  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_1 = True  #188 (line in Coconut source)
            if _coconut_match_check_1:  #188 (line in Coconut source)
                source = _coconut_match_set_name_source  #188 (line in Coconut source)
                write = _coconut_match_set_name_write  #188 (line in Coconut source)

                return _coconut_tail_call_of(_simple)(_coconut_partial(_apache_line, ApacheSettings(source)), const(True), write)  #188 (line in Coconut source)

        if not _coconut_match_check_1:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #189 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_sentinel  #189 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #189 (line in Coconut source)
                settings = _coconut_sentinel  #189 (line in Coconut source)
                write = _coconut_sentinel  #189 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #189 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #189 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ApacheWithSettings):  #189 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ApacheWithSettings and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, ApacheWithSettings, 'ApacheWithSettings', 1)  #189 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_9  #189 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #189 (line in Coconut source)
                        _coconut_match_set_name_settings = _coconut_match_temp_10[0]  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_1 = True  #189 (line in Coconut source)
            if _coconut_match_check_1:  #189 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #189 (line in Coconut source)
                write = _coconut_match_set_name_write  #189 (line in Coconut source)

                return _coconut_tail_call_of(_simple)(_coconut_partial(_apache_line, settings), settings.apacheRequestFilter, write)  #189 (line in Coconut source)

        if not _coconut_match_check_1:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #190 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_sentinel  #190 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #190 (line in Coconut source)
                colors = _coconut_sentinel  #190 (line in Coconut source)
                write = _coconut_sentinel  #190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #190 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Detailed):  #190 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Detailed and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Detailed, 'Detailed', 1)  #190 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_12  #190 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #190 (line in Coconut source)
                        _coconut_match_set_name_colors = _coconut_match_temp_13[0]  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_1 = True  #190 (line in Coconut source)
            if _coconut_match_check_1:  #190 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #190 (line in Coconut source)
                write = _coconut_match_set_name_write  #190 (line in Coconut source)

                return lambda app: _coconut_partial(_detailed, DetailedSettings(colors), write, app)  #190 (line in Coconut source)

        if not _coconut_match_check_1:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #191 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_sentinel  #191 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #191 (line in Coconut source)
                settings = _coconut_sentinel  #191 (line in Coconut source)
                write = _coconut_sentinel  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #191 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, DetailedWithSettings):  #191 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is DetailedWithSettings and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, DetailedWithSettings, 'DetailedWithSettings', 1)  #191 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_15  #191 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_settings = _coconut_match_temp_16[0]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_1 = True  #191 (line in Coconut source)
            if _coconut_match_check_1:  #191 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #191 (line in Coconut source)
                write = _coconut_match_set_name_write  #191 (line in Coconut source)

                return lambda app: _coconut_partial(_detailed, settings, write, app)  #191 (line in Coconut source)

        if not _coconut_match_check_1:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if TYPE_CHECKING:  #192 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #192 (line in Coconut source)
                _coconut_match_set_name_formatter = _coconut_sentinel  #192 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #192 (line in Coconut source)
                formatter = _coconut_sentinel  #192 (line in Coconut source)
                write = _coconut_sentinel  #192 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, CustomOutputFormat):  #192 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is CustomOutputFormat and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, CustomOutputFormat, 'CustomOutputFormat', 1)  #192 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_18  #192 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #192 (line in Coconut source)
                        _coconut_match_set_name_formatter = _coconut_match_temp_19[0]  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_1 = True  #192 (line in Coconut source)
            if _coconut_match_check_1:  #192 (line in Coconut source)
                formatter = _coconut_match_set_name_formatter  #192 (line in Coconut source)
                write = _coconut_match_set_name_write  #192 (line in Coconut source)

                return _coconut_tail_call_of(_simple)(formatter, const(True), write)  #192 (line in Coconut source)

        if not _coconut_match_check_1:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #193 (line in Coconut source)
                _coconut_match_set_name_formatter = _coconut_sentinel  #193 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #193 (line in Coconut source)
                formatter = _coconut_sentinel  #193 (line in Coconut source)
                write = _coconut_sentinel  #193 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #193 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, CustomOutputFormatWithDetails):  #193 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is CustomOutputFormatWithDetails and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, CustomOutputFormatWithDetails, 'CustomOutputFormatWithDetails', 1)  #193 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_21  #193 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #193 (line in Coconut source)
                        _coconut_match_set_name_formatter = _coconut_match_temp_22[0]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_1 = True  #193 (line in Coconut source)
            if _coconut_match_check_1:  #193 (line in Coconut source)
                formatter = _coconut_match_set_name_formatter  #193 (line in Coconut source)
                write = _coconut_match_set_name_write  #193 (line in Coconut source)

                return lambda app: _coconut_partial(_with_details, formatter, write, app)  #193 (line in Coconut source)



        if _coconut_match_check_1 is False:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _logger:', _coconut_match_args)  #186 (line in Coconut source)




def _simple(formatter: OutputFormatter, pred: _coconut.typing.Callable[[Request, Response], bool], write: _Write) -> Middleware:  #196 (line in Coconut source)
    return lambda app: lambda req, respond: app(req, lambda res:  #197 (line in Coconut source)
        ((bind)(  #199 (line in Coconut source)
        (write(formatter(_now(), req, responseStatus(res), contentLength(responseHeaders(res)))) if pred(req, res) else IO.__pure__(())),  #198 (line in Coconut source)
        (lambda _: respond(res)))))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple)  #196 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _now() -> str:  #203 (line in Coconut source)
    return _coconut_tail_call_of(_time.strftime)("%d/%b/%Y:%H:%M:%S %z")  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_now)  #203 (line in Coconut source)


if TYPE_CHECKING:  #206 (line in Coconut source)
    def _address(source: IPAddrSource, req: Request) -> str:  #206 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #206 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(source: IPAddrSource, req: Request) -> None:  #206 (line in Coconut source)
        if _coconut.isinstance(source, FromSocket) or _coconut.isinstance(source, FromHeader) or _coconut.isinstance(source, FromFallback):  #206 (line in Coconut source)
            pass  #206 (line in Coconut source)
        else:  #206 (line in Coconut source)
            _coconut.match_must_be_total(source)  #206 (line in Coconut source)

else:  #206 (line in Coconut source)
    @_coconut_match_params('1 source, req', {"source": 'IPAddrSource', "req": 'Request', "return": 'str'})  #206 (line in Coconut source)
    def _address(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        if TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #206 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #206 (line in Coconut source)
        if not _coconut_match_check_2:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #208 (line in Coconut source)
                req = _coconut_sentinel  #208 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #208 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, FromSocket):  #208 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is FromSocket and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, FromSocket, 'FromSocket', 0)  #208 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_24  #208 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_2 = True  #208 (line in Coconut source)
            if _coconut_match_check_2:  #208 (line in Coconut source)
                req = _coconut_match_set_name_req  #208 (line in Coconut source)

                return req.remoteHost.host  #208 (line in Coconut source)

        if not _coconut_match_check_2:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #209 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #209 (line in Coconut source)
                req = _coconut_sentinel  #209 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #209 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, FromHeader):  #209 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is FromHeader and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, FromHeader, 'FromHeader', 0)  #209 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_27  #209 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_2 = True  #209 (line in Coconut source)
            if _coconut_match_check_2:  #209 (line in Coconut source)
                req = _coconut_match_set_name_req  #209 (line in Coconut source)

                return (req.remoteHost.host if (__coconut_none_coalesce_0__ := _from_header(req)) is None else __coconut_none_coalesce_0__)  #209 (line in Coconut source)

        if not _coconut_match_check_2:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #210 (line in Coconut source)
            if TYPE_CHECKING:  #210 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #210 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #210 (line in Coconut source)
                req = _coconut_sentinel  #210 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #210 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, FromFallback):  #210 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is FromFallback and _coconut.len(_coconut_match_temp_29) == 0 else _coconut_match_data_fields(_coconut_match_temp_29, FromFallback, 'FromFallback', 0)  #210 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_30  #210 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_2 = True  #210 (line in Coconut source)
            if _coconut_match_check_2:  #210 (line in Coconut source)
                req = _coconut_match_set_name_req  #210 (line in Coconut source)

                return (req.remoteHost.host if (__coconut_none_coalesce_1__ := _from_header(req)) is None else __coconut_none_coalesce_1__)  #210 (line in Coconut source)



        if _coconut_match_check_2 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _address:', _coconut_match_args)  #206 (line in Coconut source)




def _from_header(req: Request) -> _coconut.typing.Optional[str]:  #213 (line in Coconut source)
    return next((value.split(b",")[0].strip().decode("latin-1") for name, value in req.requestHeaders if name in _ADDRESS_HEADERS), None)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_header)  #213 (line in Coconut source)


_ADDRESS_HEADERS = (mk(b"X-Real-IP"), mk(b"X-Forwarded-For"))  #217 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _text(s: bytes) -> str:  #220 (line in Coconut source)
    return _coconut_tail_call_of(s.decode)("utf-8", "replace")  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #220 (line in Coconut source)


def _apache_line(settings: ApacheSettings, now: str, req: Request, status: Status, size: Maybe[int]) -> str:  #223 (line in Coconut source)
    ip = _address(settings.apacheIPAddrSource, req)  #224 (line in Coconut source)
    user = maybe("-", _text, settings.apacheUserGetter(req))  #225 (line in Coconut source)
    first = "{_coconut_format_0} {_coconut_format_1} {_coconut_format_2}".format(_coconut_format_0=(_text(req.requestMethod)), _coconut_format_1=(_text(req.rawPathInfo)), _coconut_format_2=(req.httpVersion))  #226 (line in Coconut source)
    referer = maybe("", _text, req.requestHeaderReferer)  #227 (line in Coconut source)
    agent = maybe("", _text, req.requestHeaderUserAgent)  #228 (line in Coconut source)
    return '{_coconut_format_0} - {_coconut_format_1} [{_coconut_format_2}] "{_coconut_format_3}" {_coconut_format_4} {_coconut_format_5} "{_coconut_format_6}" "{_coconut_format_7}"\n'.format(_coconut_format_0=(ip), _coconut_format_1=(user), _coconut_format_2=(now), _coconut_format_3=(first), _coconut_format_4=(status.statusCode), _coconut_format_5=(maybe("-", str, size)), _coconut_format_6=(referer), _coconut_format_7=(agent))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apache_line)  #223 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def _body_again(req: Request, body: bytes) -> Request:  #232 (line in Coconut source)
    """A request whose body, which has been read, can be read again."""  #233 (line in Coconut source)
    ref = unIO(newIORef(body))  #234 (line in Coconut source)
    return _coconut_tail_call_of(setRequestBodyChunks)(atomicModifyIORef(ref, lambda left: (b"", left)), req)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_again)  #232 (line in Coconut source)


if TYPE_CHECKING:  #238 (line in Coconut source)
    _Respond: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[Response], IO[ResponseReceived]]'  #238 (line in Coconut source)
else:  #238 (line in Coconut source)
    _Respond = _coconut_type_alias('_Respond', '_coconut.typing.Callable[[Response], IO[ResponseReceived]]', _coconut.globals())  #238 (line in Coconut source)



@_coconut_tco  #241 (line in Coconut source)
def _since(started: int) -> NominalDiffTime:  #241 (line in Coconut source)
    return _coconut_tail_call_of(secondsToNominalDiffTime)(_fractions.Fraction((_time.perf_counter_ns() - started) // 1000, 10**6))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_since)  #241 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _with_details(  #245 (line in Coconut source)
    formatter: OutputFormatterWithDetails, write: _Write, app: Application, req: Request, respond: _Respond  #246 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #247 (line in Coconut source)
    return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(req), (lambda body: (bind)(IO(_time.perf_counter_ns), (lambda started: (  #248 (line in Coconut source)
        app(_body_again(req, body), lambda res: (bind)(respond(res), (lambda received:  #249 (line in Coconut source)
            ((bind)(  #252 (line in Coconut source)
            write(formatter(  #250 (line in Coconut source)
                _now(), req, responseStatus(res), contentLength(responseHeaders(res)), _since(started), body)),  #251 (line in Coconut source)
            (lambda _: IO.__pure__(received))))))))))))  #252 (line in Coconut source)


# For while something's being written:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_details)  #245 (line in Coconut source)


def _in_color(settings: DetailedSettings, color: Color, text: str) -> str:  #259 (line in Coconut source)
    return setSGRCode([SetColor(Foreground(), Dull(), color),]) + text + setSGRCode([Reset(),]) if settings.useColors else text  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_color)  #259 (line in Coconut source)


_METHOD_COLORS = {b"GET": Cyan(), b"HEAD": Cyan(), b"PUT": Green(), b"POST": Yellow(), b"DELETE": Red()}  #263 (line in Coconut source)

_STATUS_COLORS = {2: Green(), 3: Yellow(), 4: Red(), 5: Magenta()}  #265 (line in Coconut source)


def _is_short(req: Request) -> bool:  #268 (line in Coconut source)
    _coconut_case_match_to_0 = req.requestBodyLength  #269 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #270 (line in Coconut source)
    if TYPE_CHECKING:  #270 (line in Coconut source)
        _coconut_match_set_name_size = _coconut_sentinel  #270 (line in Coconut source)
        size = _coconut_sentinel  #270 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, KnownLength):  #270 (line in Coconut source)
        _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_0, KnownLength, 'KnownLength', 1)  #270 (line in Coconut source)
        if _coconut_match_temp_32 is not None:  #270 (line in Coconut source)
            _coconut_match_set_name_size = _coconut_match_temp_32[0]  #270 (line in Coconut source)
            _coconut_case_match_check_0 = True  #270 (line in Coconut source)
    if _coconut_case_match_check_0:  #270 (line in Coconut source)
        size = _coconut_match_set_name_size  #270 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #270 (line in Coconut source)
        return size <= 2048  #270 (line in Coconut source)
    return False  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_short)  #268 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _form_fields(req: Request, body: bytes) -> IO[_coconut.typing.Sequence[Param]]:  #274 (line in Coconut source)
    _coconut_case_match_to_1 = getRequestBodyType(req)  #275 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #276 (line in Coconut source)
    if TYPE_CHECKING:  #276 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #276 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #276 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  #276 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #276 (line in Coconut source)
            _coconut_case_match_check_1 = True  #276 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #276 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)([])  #276 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #277 (line in Coconut source)
        if TYPE_CHECKING:  #277 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #277 (line in Coconut source)
            _coconut_match_set_name_body_type = _coconut_sentinel  #277 (line in Coconut source)
            body_type = _coconut_sentinel  #277 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #277 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  #277 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #277 (line in Coconut source)
                _coconut_match_set_name_body_type = _coconut_match_temp_34[0]  #277 (line in Coconut source)
                _coconut_case_match_check_1 = True  #277 (line in Coconut source)
        if _coconut_case_match_check_1:  #277 (line in Coconut source)
            body_type = _coconut_match_set_name_body_type  #277 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #277 (line in Coconut source)
            @_coconut_tco  #281 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #281 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
                _coconut_match_check_3 = False  #281 (line in Coconut source)
                if TYPE_CHECKING:  #281 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_sentinel  #281 (line in Coconut source)
                    _coconut_match_set_name_files = _coconut_sentinel  #281 (line in Coconut source)
                    fields = _coconut_sentinel  #281 (line in Coconut source)
                    files = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
                if _coconut_match_args_len == 1:  #281 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #281 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2):  #281 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_35[0]  #281 (line in Coconut source)
                        _coconut_match_set_name_files = _coconut_match_temp_35[1]  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_3 = True  #281 (line in Coconut source)
                if _coconut_match_check_3:  #281 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #281 (line in Coconut source)
                    files = _coconut_match_set_name_files  #281 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #281 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`bind` (def ((fields, files)) => IO.__pure__([*fields, *((name, b"FILE: " + info.fileName) for name, info in files)]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #281 (line in Coconut source)
                if _coconut_match_check_3 is False:  #281 (line in Coconut source)
                    raise _coconut_FunctionMatchError('`bind` (def ((fields, files)) => IO.__pure__([*fields, *((name, b"FILE: " + info.fileName) for name, info in files)]))', _coconut_match_args)  #281 (line in Coconut source)
                return _coconut_tail_call_of(IO.__pure__)([*fields, *((name, b"FILE: " + info.fileName) for name, info in files)])  #281 (line in Coconut source)

            return _coconut_tail_call_of((bind))(  #279 (line in Coconut source)
                sinkRequestBodyEx(noLimitParseRequestBodyOptions, lbsBackEnd, body_type, _body_again(req, body).requestBody), (_coconut_lambda_0))  #278 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #275 (line in Coconut source)
        if TYPE_CHECKING:  #275 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #275 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing) or _coconut.isinstance(_coconut_case_match_to_1, Just):  #275 (line in Coconut source)
                _coconut.match_already_handled()  #275 (line in Coconut source)
            else:  #275 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #275 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #275 (line in Coconut source)

    raise _coconut_MatchError('match getRequestBodyType(req):', _coconut_case_match_to_1)  #275 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form_fields)  #274 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def _detailed(settings: DetailedSettings, write: _Write, app: Application, req: Request, respond: _Respond) -> IO[ResponseReceived]:  #283 (line in Coconut source)
    return _coconut_tail_call_of((bind))((consumeRequestBodyStrict(req) if _is_short(req) else IO.__pure__(b"")), (lambda body:  #284 (line in Coconut source)
        ((bind)(_form_fields(req, body), (lambda fields: _log_request(  #285 (line in Coconut source)
            settings, write, app, _body_again(req, body) if _is_short(req) else req, respond, _described(settings, req, body, fields)))))))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detailed)  #283 (line in Coconut source)


def _described(settings: DetailedSettings, req: Request, body: bytes, fields: _coconut.typing.Sequence[Param]) -> str:  #291 (line in Coconut source)
    """The lines about a request."""  #292 (line in Coconut source)
    title = lambda text: _in_color(settings, White(), text)  #293 (line in Coconut source)
    modify = maybe(Just, ident, settings.mModifyParams)  #294 (line in Coconut source)
    shown = [kept.x for kept in map(modify, fields) if (isinstance)(kept, Just)] or [  #295 (line in Coconut source)
        (name, maybe(b"", ident, value)) for name, value in req.queryString]  #296 (line in Coconut source)
# (if some fields are to be left out, the body would have them)
    has_body = body and (isinstance)(settings.mModifyParams, Nothing) and body.isascii()  #299 (line in Coconut source)
    return "".join([  #300 (line in Coconut source)
        _in_color(settings, _METHOD_COLORS.get(req.requestMethod, Magenta()), _text(req.requestMethod)),  #301 (line in Coconut source)
        " {_coconut_format_0}\n".format(_coconut_format_0=(_text(req.rawPathInfo))),  #302 (line in Coconut source)
        title("  Params: ") + show(shown) + "\n" if shown else "",  #303 (line in Coconut source)
        title("  Request Body: ") + _text(body) + "\n" if has_body else "",  #304 (line in Coconut source)
        title("  Accept: ") + maybe("", _text, lookup(hAccept, req.requestHeaders)) + "\n"])  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #291 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _log_request(  #309 (line in Coconut source)
    settings: DetailedSettings, write: _Write, app: Application, req: Request, respond: _Respond, described: str  #310 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #311 (line in Coconut source)
    started = _time.perf_counter_ns()  #312 (line in Coconut source)
    is_wanted = maybe(const(True), ident, settings.mFilterRequests)  #313 (line in Coconut source)
    @_coconut_tco  #314 (line in Coconut source)
    def answered(res: Response) -> IO[ResponseReceived]:  #314 (line in Coconut source)
        status = responseStatus(res)  #315 (line in Coconut source)
        color = _STATUS_COLORS.get(status.statusCode // 100, Blue())  #316 (line in Coconut source)
        text = _in_color(settings, color, "{_coconut_format_0} {_coconut_format_1}".format(_coconut_format_0=(status.statusCode), _coconut_format_1=(_text(status.statusMessage))))  #317 (line in Coconut source)
        about = "" if (isinstance)(res, ResponseRaw) else (  #318 (line in Coconut source)
            _in_color(settings, White(), "  Status: ") + "{_coconut_format_0} {_coconut_format_1}\n".format(_coconut_format_0=(text), _coconut_format_1=(show(_since(started)))))  #319 (line in Coconut source)
        logged = write(described + about) if is_wanted(req, res) else IO.__pure__(())  #321 (line in Coconut source)
        return _coconut_tail_call_of((bind))(logged, (lambda _: respond(res)))  #322 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(answered, None, {"Response": lambda: Response, "IO": lambda: IO, "ResponseReceived": lambda: ResponseReceived})  #314 (line in Coconut source)


    before = write("PRELOGGING REQUEST: " + described) if settings.mPrelogRequests else IO.__pure__(())  #323 (line in Coconut source)
    return _coconut_tail_call_of((bind))(before, (lambda _: app(req, answered)))  #324 (line in Coconut source)


#: logStdout :: Middleware
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log_request)  #309 (line in Coconut source)


logStdout: Middleware = unIO(mkRequestLogger(RequestLoggerSettings(outputFormat=Apache(FromSocket()))))  #328 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #328 (line in Coconut source)

#: logStdoutDev :: Middleware
logStdoutDev: Middleware = unIO(mkRequestLogger(defaultRequestLoggerSettings))  #331 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #331 (line in Coconut source)


__all__ = [  #334 (line in Coconut source)
    "IPAddrSource",  #335 (line in Coconut source)
    "ApacheSettings",  #336 (line in Coconut source)
    "defaultApacheSettings",  #337 (line in Coconut source)
    "setApacheIPAddrSource",  #338 (line in Coconut source)
    "setApacheRequestFilter",  #339 (line in Coconut source)
    "setApacheUserGetter",  #340 (line in Coconut source)
    "DetailedSettings",  #341 (line in Coconut source)
    "defaultDetailedSettings",  #342 (line in Coconut source)
    "OutputFormat",  #343 (line in Coconut source)
    "Destination",  #344 (line in Coconut source)
    "RequestLoggerSettings",  #345 (line in Coconut source)
    "defaultRequestLoggerSettings",  #346 (line in Coconut source)
    "mkRequestLogger",  #347 (line in Coconut source)
    "logStdout",  #348 (line in Coconut source)
    "logStdoutDev",  #349 (line in Coconut source)
    "OutputFormatter",  #350 (line in Coconut source)
    "OutputFormatterWithDetails",  #351 (line in Coconut source)
    "Callback",  #352 (line in Coconut source)
    "FromSocket",  #353 (line in Coconut source)
    "FromHeader",  #354 (line in Coconut source)
    "FromFallback",  #355 (line in Coconut source)
    "Apache",  #356 (line in Coconut source)
    "ApacheWithSettings",  #357 (line in Coconut source)
    "Detailed",  #358 (line in Coconut source)
    "DetailedWithSettings",  #359 (line in Coconut source)
    "CustomOutputFormat",  #360 (line in Coconut source)
    "CustomOutputFormatWithDetails",  #361 (line in Coconut source)
    "Handle",  #362 (line in Coconut source)
    "Callback_"]  #363 (line in Coconut source)
