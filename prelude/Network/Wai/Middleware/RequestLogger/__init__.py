#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2b0ee71d

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../../prelude-source/Network/Wai/Middleware/RequestLogger/__init__.coco by the Coconut compiler; edit that file rather than this one.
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
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from prelude.Data.ByteString.Builder import Builder  #22 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #22 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #23 (line in Coconut source)
from prelude.Data.IORef import IORef  #24 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #24 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #24 (line in Coconut source)
from prelude.Data.IORef import newIORef  #24 (line in Coconut source)
from prelude.Data.IORef import readIORef  #24 (line in Coconut source)
from prelude.Data.List import lookup  #25 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #26 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #26 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #27 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAccept  #27 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #28 (line in Coconut source)
from prelude.Network.Wai import ResponseBuilder  #29 (line in Coconut source)
from prelude.Network.Wai import ResponseStream  #29 (line in Coconut source)
from prelude.Network.Wai import Application  #29 (line in Coconut source)
from prelude.Network.Wai import KnownLength  #29 (line in Coconut source)
from prelude.Network.Wai import Middleware  #29 (line in Coconut source)
from prelude.Network.Wai import Request  #29 (line in Coconut source)
from prelude.Network.Wai import Response  #29 (line in Coconut source)
from prelude.Network.Wai import ResponseRaw  #29 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #29 (line in Coconut source)
from prelude.Network.Wai import consumeRequestBodyStrict  #29 (line in Coconut source)
from prelude.Network.Wai import responseHeaders  #29 (line in Coconut source)
from prelude.Network.Wai import responseStatus  #29 (line in Coconut source)
from prelude.Network.Wai import setRequestBodyChunks  #29 (line in Coconut source)
from prelude.Network.Wai.Header import contentLength  #44 (line in Coconut source)
from prelude.Network.Wai.Parse import Param  #45 (line in Coconut source)
from prelude.Network.Wai.Parse import getRequestBodyType  #45 (line in Coconut source)
from prelude.Network.Wai.Parse import lbsBackEnd  #45 (line in Coconut source)
from prelude.Network.Wai.Parse import noLimitParseRequestBodyOptions  #45 (line in Coconut source)
from prelude.Network.Wai.Parse import sinkRequestBodyEx  #45 (line in Coconut source)
from prelude.System.Console.ANSI import Color  #52 (line in Coconut source)
from prelude.System.Console.ANSI import Cyan  #52 (line in Coconut source)
from prelude.System.Console.ANSI import Dull  #52 (line in Coconut source)
from prelude.System.Console.ANSI import Foreground  #52 (line in Coconut source)
from prelude.System.Console.ANSI import Green  #52 (line in Coconut source)
from prelude.System.Console.ANSI import Magenta  #52 (line in Coconut source)
from prelude.System.Console.ANSI import Red  #52 (line in Coconut source)
from prelude.System.Console.ANSI import Reset  #52 (line in Coconut source)
from prelude.System.Console.ANSI import SetColor  #52 (line in Coconut source)
from prelude.System.Console.ANSI import White  #52 (line in Coconut source)
from prelude.System.Console.ANSI import Yellow  #52 (line in Coconut source)
from prelude.System.Console.ANSI import Blue  #52 (line in Coconut source)
from prelude.System.Console.ANSI import setSGRCode  #52 (line in Coconut source)
import prelude.System.IO as _IO  #67 (line in Coconut source)


class _coconut_union_IPAddrSource(_coconut.union_base):  #70 (line in Coconut source)
    """
    data IPAddrSource = FromSocket | FromHeader | FromFallback
    -- where to get the client's address from: the connection, the X-Real-IP
    --  or X-Forwarded-For header, or whichever there is
    """  #75 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FromSocket], _coconut.typing.Type[FromHeader], _coconut.typing.Type[FromFallback]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IPAddrSource]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('FromSocket', 'FromHeader', 'FromFallback')  #70 (line in Coconut source)
_coconut.class_named(_coconut_py_str('IPAddrSource'))(_coconut_union_IPAddrSource)  #70 (line in Coconut source)
class FromSocket(_coconut_union_IPAddrSource, _coconut.collections.namedtuple("FromSocket", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

class FromHeader(_coconut_union_IPAddrSource, _coconut.collections.namedtuple("FromHeader", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

class FromFallback(_coconut_union_IPAddrSource, _coconut.collections.namedtuple("FromFallback", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)



if TYPE_CHECKING:  #70 (line in Coconut source)
    IPAddrSource = FromSocket | FromHeader | FromFallback  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_IPAddrSource.__union_variants__ = (FromSocket, FromHeader, FromFallback)  #70 (line in Coconut source)
    _coconut_union_IPAddrSource.__union__ = _coconut_union_IPAddrSource  #70 (line in Coconut source)
    IPAddrSource = _coconut_union_IPAddrSource  #70 (line in Coconut source)

class ApacheSettings(_coconut.typing.NamedTuple("ApacheSettings", [("apacheIPAddrSource", 'IPAddrSource'), ("apacheUserGetter", '_coconut.typing.Callable[[Request], Maybe[bytes]]'), ("apacheRequestFilter", '_coconut.typing.Callable[[Request, Response], bool]')])):  #81 (line in Coconut source)
    """
    data ApacheSettings
    """  #88 (line in Coconut source)


#: defaultApacheSettings :: ApacheSettings
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('apacheIPAddrSource', 'apacheUserGetter', 'apacheRequestFilter')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        apacheIPAddrSource: IPAddrSource  #81 (line in Coconut source)
        apacheUserGetter: _coconut.typing.Callable[[Request], Maybe[bytes]]  #81 (line in Coconut source)
        apacheRequestFilter: _coconut.typing.Callable[[Request, Response], bool]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (apacheIPAddrSource, apacheUserGetter, apacheRequestFilter,) = _coconut.data_field_getters(3)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    def __new__(cls,  #81 (line in Coconut source)
        apacheIPAddrSource: IPAddrSource=FromSocket(),  #82 (line in Coconut source)
        apacheUserGetter: _coconut.typing.Callable[[Request], Maybe[bytes]]=const(nothing),  #83 (line in Coconut source)
        apacheRequestFilter: _coconut.typing.Callable[[Request, Response], bool]=const(True)):  #84 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (apacheIPAddrSource, apacheUserGetter, apacheRequestFilter))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #81 (line in Coconut source)
        _field_defaults = {"apacheIPAddrSource": __new__.__defaults__[0], "apacheUserGetter": __new__.__defaults__[1], "apacheRequestFilter": __new__.__defaults__[2]}  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('apacheIPAddrSource', 'apacheUserGetter', 'apacheRequestFilter'))  #81 (line in Coconut source)

defaultApacheSettings: ApacheSettings = ApacheSettings()  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def setApacheIPAddrSource(source: IPAddrSource, settings: ApacheSettings) -> ApacheSettings:  #95 (line in Coconut source)
    """
    setApacheIPAddrSource :: IPAddrSource -> ApacheSettings -> ApacheSettings
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(apacheIPAddrSource=source)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setApacheIPAddrSource)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def setApacheRequestFilter(pred: _coconut.typing.Callable[[Request, Response], bool], settings: ApacheSettings) -> ApacheSettings:  #102 (line in Coconut source)
    """
    setApacheRequestFilter :: (Request -> Response -> Bool) -> ApacheSettings -> ApacheSettings
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(apacheRequestFilter=pred)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setApacheRequestFilter)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def setApacheUserGetter(getter: _coconut.typing.Callable[[Request], Maybe[bytes]], settings: ApacheSettings) -> ApacheSettings:  #109 (line in Coconut source)
    """
    setApacheUserGetter :: (Request -> Maybe ByteString) -> ApacheSettings -> ApacheSettings
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(apacheUserGetter=getter)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setApacheUserGetter)  #109 (line in Coconut source)


class DetailedSettings(_coconut.typing.NamedTuple("DetailedSettings", [("useColors", 'bool'), ("mModifyParams", 'Maybe[_coconut.typing.Callable[[Param], Maybe[Param]]]'), ("mFilterRequests", 'Maybe[_coconut.typing.Callable[[Request, Response], bool]]'), ("mPrelogRequests", 'bool')])):  #116 (line in Coconut source)
    """
    data DetailedSettings = DetailedSettings {
        useColors :: Bool, mModifyParams :: Maybe (Param -> Maybe Param),
        mFilterRequests :: Maybe (Request -> Response -> Bool), mPrelogRequests :: Bool
    }
    -- mModifyParams is for leaving out passwords, and so on
    """  #128 (line in Coconut source)


#: defaultDetailedSettings :: DetailedSettings
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('useColors', 'mModifyParams', 'mFilterRequests', 'mPrelogRequests')  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        useColors: bool  #116 (line in Coconut source)
        mModifyParams: Maybe[_coconut.typing.Callable[[Param], Maybe[Param]]]  #116 (line in Coconut source)
        mFilterRequests: Maybe[_coconut.typing.Callable[[Request, Response], bool]]  #116 (line in Coconut source)
        mPrelogRequests: bool  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (useColors, mModifyParams, mFilterRequests, mPrelogRequests,) = _coconut.data_field_getters(4)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    def __new__(cls,  #116 (line in Coconut source)
        useColors: bool=True,  #117 (line in Coconut source)
        mModifyParams: Maybe[_coconut.typing.Callable[[Param], Maybe[Param]]]=nothing,  #118 (line in Coconut source)
        mFilterRequests: Maybe[_coconut.typing.Callable[[Request, Response], bool]]=nothing,  #119 (line in Coconut source)
        mPrelogRequests: bool=False):  #120 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (useColors, mModifyParams, mFilterRequests, mPrelogRequests))  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #116 (line in Coconut source)
        _field_defaults = {"useColors": __new__.__defaults__[0], "mModifyParams": __new__.__defaults__[1], "mFilterRequests": __new__.__defaults__[2], "mPrelogRequests": __new__.__defaults__[3]}  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('useColors', 'mModifyParams', 'mFilterRequests', 'mPrelogRequests'))  #116 (line in Coconut source)

defaultDetailedSettings: DetailedSettings = DetailedSettings()  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)

#: type OutputFormatter = ZonedDate -> Request -> Status -> Maybe Integer -> LogStr
#: -- given the time, the request, the response's status, and its length
if TYPE_CHECKING:  #136 (line in Coconut source)
    OutputFormatter = _coconut.TypeAliasType("OutputFormatter", '_coconut.typing.Callable[[str, Request, Status, Maybe[int]], str]')  # type: _coconut.typing.TypeAlias  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    OutputFormatter = _coconut_type_alias('OutputFormatter', '_coconut.typing.Callable[[str, Request, Status, Maybe[int]], str]', _coconut.globals())  #136 (line in Coconut source)

#: type OutputFormatterWithDetails =
#: --  ZonedDate -> Request -> Status -> Maybe Integer -> NominalDiffTime -> [ByteString] -> Builder -> LogStr
#: -- given how long it took, the request's body, and the response's (unless it's
#: --  from a file) too
if TYPE_CHECKING:  #141 (line in Coconut source)
    OutputFormatterWithDetails = _coconut.TypeAliasType("OutputFormatterWithDetails", '_coconut.typing.Callable[[str, Request, Status, Maybe[int], NominalDiffTime, bytes, bytes], str]')  # type: _coconut.typing.TypeAlias  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    OutputFormatterWithDetails = _coconut_type_alias('OutputFormatterWithDetails', '_coconut.typing.Callable[[str, Request, Status, Maybe[int], NominalDiffTime, bytes, bytes], str]', _coconut.globals())  #141 (line in Coconut source)

#: type OutputFormatterWithDetailsAndHeaders =
#: --  ZonedDate -> Request -> Status -> Maybe Integer -> NominalDiffTime -> [ByteString] -> Builder -> [Header] -> LogStr
#: -- given the response's headers too
if TYPE_CHECKING:  #145 (line in Coconut source)
    OutputFormatterWithDetailsAndHeaders = _coconut.TypeAliasType("OutputFormatterWithDetailsAndHeaders", '(_coconut.typing.Callable[[str, Request, Status, Maybe[int], NominalDiffTime, bytes, bytes, _coconut.typing.Sequence[Header]], str])')  # type: _coconut.typing.TypeAlias  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    OutputFormatterWithDetailsAndHeaders = _coconut_type_alias('OutputFormatterWithDetailsAndHeaders', '(_coconut.typing.Callable[[str, Request, Status, Maybe[int], NominalDiffTime, bytes, bytes, _coconut.typing.Sequence[Header]], str])', _coconut.globals())  #145 (line in Coconut source)



class _coconut_union_OutputFormat(_coconut.union_base):  #150 (line in Coconut source)
    """
    data OutputFormat
        = Apache IPAddrSource | ApacheWithSettings ApacheSettings
        | Detailed Bool | DetailedWithSettings DetailedSettings
        | CustomOutputFormat OutputFormatter | CustomOutputFormatWithDetails OutputFormatterWithDetails
        | CustomOutputFormatWithDetailsAndHeaders OutputFormatterWithDetailsAndHeaders
    """  #157 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    if TYPE_CHECKING:  #150 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Apache], _coconut.typing.Type[ApacheWithSettings], _coconut.typing.Type[Detailed], _coconut.typing.Type[DetailedWithSettings], _coconut.typing.Type[CustomOutputFormat], _coconut.typing.Type[CustomOutputFormatWithDetails], _coconut.typing.Type[CustomOutputFormatWithDetailsAndHeaders]], ...]]'  #150 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OutputFormat]]'  #150 (line in Coconut source)
    else:  #150 (line in Coconut source)
        _coconut_union_variants = ('Apache', 'ApacheWithSettings', 'Detailed', 'DetailedWithSettings', 'CustomOutputFormat', 'CustomOutputFormatWithDetails', 'CustomOutputFormatWithDetailsAndHeaders')  #150 (line in Coconut source)
_coconut.class_named(_coconut_py_str('OutputFormat'))(_coconut_union_OutputFormat)  #150 (line in Coconut source)
class Apache(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("Apache", [("source", 'IPAddrSource')]), _coconut.union_variant):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('source',)  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        source: IPAddrSource  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source,) = _coconut.data_field_getters(1)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source',))  #158 (line in Coconut source)
class ApacheWithSettings(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("ApacheWithSettings", [("settings", 'ApacheSettings')]), _coconut.union_variant):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('settings',)  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        settings: ApacheSettings  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settings,) = _coconut.data_field_getters(1)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settings',))  #159 (line in Coconut source)
class Detailed(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("Detailed", [("colors", 'bool')]), _coconut.union_variant):  #160 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('colors',)  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        colors: bool  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (colors,) = _coconut.data_field_getters(1)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('colors',))  #160 (line in Coconut source)
class DetailedWithSettings(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("DetailedWithSettings", [("settings", 'DetailedSettings')]), _coconut.union_variant):  #161 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('settings',)  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        settings: DetailedSettings  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settings,) = _coconut.data_field_getters(1)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settings',))  #161 (line in Coconut source)
class CustomOutputFormat(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("CustomOutputFormat", [("formatter", 'OutputFormatter')]), _coconut.union_variant):  #162 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('formatter',)  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        formatter: OutputFormatter  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatter,) = _coconut.data_field_getters(1)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatter',))  #162 (line in Coconut source)
class CustomOutputFormatWithDetails(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("CustomOutputFormatWithDetails", [("formatter", 'OutputFormatterWithDetails')]), _coconut.union_variant):  #163 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('formatter',)  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        formatter: OutputFormatterWithDetails  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatter,) = _coconut.data_field_getters(1)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatter',))  #163 (line in Coconut source)
class CustomOutputFormatWithDetailsAndHeaders(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("CustomOutputFormatWithDetailsAndHeaders", [("formatter", 'OutputFormatterWithDetailsAndHeaders')]), _coconut.union_variant):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('formatter',)  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        formatter: OutputFormatterWithDetailsAndHeaders  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatter,) = _coconut.data_field_getters(1)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatter',))  #164 (line in Coconut source)


#: type Callback = LogStr -> IO ()
if TYPE_CHECKING:  #150 (line in Coconut source)
    OutputFormat = Apache | ApacheWithSettings | Detailed | DetailedWithSettings | CustomOutputFormat | CustomOutputFormatWithDetails | CustomOutputFormatWithDetailsAndHeaders  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    _coconut_union_OutputFormat.__union_variants__ = (Apache, ApacheWithSettings, Detailed, DetailedWithSettings, CustomOutputFormat, CustomOutputFormatWithDetails, CustomOutputFormatWithDetailsAndHeaders)  #150 (line in Coconut source)
    _coconut_union_OutputFormat.__union__ = _coconut_union_OutputFormat  #150 (line in Coconut source)
    OutputFormat = _coconut_union_OutputFormat  #150 (line in Coconut source)

if TYPE_CHECKING:  #168 (line in Coconut source)
    Callback = _coconut.TypeAliasType("Callback", '_coconut.typing.Callable[[str], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    Callback = _coconut_type_alias('Callback', '_coconut.typing.Callable[[str], IO[T.Any]]', _coconut.globals())  #168 (line in Coconut source)



class _coconut_union_Destination(_coconut.union_base):  #171 (line in Coconut source)
    """
    data Destination = Handle Handle | Callback Callback
    """  #174 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    if TYPE_CHECKING:  #171 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Handle], _coconut.typing.Type[Callback_]], ...]]'  #171 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Destination]]'  #171 (line in Coconut source)
    else:  #171 (line in Coconut source)
        _coconut_union_variants = ('Handle', 'Callback_')  #171 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Destination'))(_coconut_union_Destination)  #171 (line in Coconut source)
class Handle(_coconut_union_Destination, _coconut.typing.NamedTuple("Handle", [("handle", '_IO.Handle')]), _coconut.union_variant):  #175 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('handle',)  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        handle: _IO.Handle  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handle,) = _coconut.data_field_getters(1)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handle',))  #175 (line in Coconut source)
class Callback_(_coconut_union_Destination, _coconut.typing.NamedTuple("Callback_", [("func", 'Callback')]), _coconut.union_variant):  #176 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ('func',)  #176 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        func: Callback  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #176 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    Destination = Handle | Callback_  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    _coconut_union_Destination.__union_variants__ = (Handle, Callback_)  #171 (line in Coconut source)
    _coconut_union_Destination.__union__ = _coconut_union_Destination  #171 (line in Coconut source)
    Destination = _coconut_union_Destination  #171 (line in Coconut source)

class RequestLoggerSettings(_coconut.typing.NamedTuple("RequestLoggerSettings", [("outputFormat", 'OutputFormat'), ("autoFlush", 'bool'), ("destination", 'Destination')])):  #179 (line in Coconut source)
    """
    data RequestLoggerSettings = RequestLoggerSettings {outputFormat :: OutputFormat, autoFlush :: Bool, destination :: Destination}
    """  #186 (line in Coconut source)


#: defaultRequestLoggerSettings :: RequestLoggerSettings
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('outputFormat', 'autoFlush', 'destination')  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        outputFormat: OutputFormat  #179 (line in Coconut source)
        autoFlush: bool  #179 (line in Coconut source)
        destination: Destination  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outputFormat, autoFlush, destination,) = _coconut.data_field_getters(3)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)
    def __new__(cls,  #179 (line in Coconut source)
        outputFormat: OutputFormat=Detailed(True),  #180 (line in Coconut source)
        autoFlush: bool=True,  #181 (line in Coconut source)
        destination: Destination=Handle(_IO.stdout)):  #182 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outputFormat, autoFlush, destination))  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #179 (line in Coconut source)
        _field_defaults = {"outputFormat": __new__.__defaults__[0], "autoFlush": __new__.__defaults__[1], "destination": __new__.__defaults__[2]}  #179 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outputFormat', 'autoFlush', 'destination'))  #179 (line in Coconut source)

defaultRequestLoggerSettings: RequestLoggerSettings = RequestLoggerSettings()  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)


if TYPE_CHECKING:  #193 (line in Coconut source)
    def _writer(destination: Destination, flushes: bool) -> _coconut.typing.Callable[[str], IO[T.Any]]:  #193 (line in Coconut source)
        """How to write something to the destination, all at once."""  #193 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #193 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(destination: Destination, flushes: bool) -> None:  #193 (line in Coconut source)
        if _coconut.isinstance(destination, Callback_) or _coconut.isinstance(destination, Handle):  #193 (line in Coconut source)
            pass  #193 (line in Coconut source)
        else:  #193 (line in Coconut source)
            _coconut.match_must_be_total(destination)  #193 (line in Coconut source)

else:  #193 (line in Coconut source)
    @_coconut_match_params('1 destination, flushes', {"destination": 'Destination', "flushes": 'bool', "return": '_coconut.typing.Callable[[str], IO[T.Any]]'})  #193 (line in Coconut source)
    def _writer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)
        """How to write something to the destination, all at once."""  #193 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #193 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

        if TYPE_CHECKING:  #193 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #193 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
        if not _coconut_match_check_0:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #196 (line in Coconut source)
                func = _coconut_sentinel  #196 (line in Coconut source)
            if _coconut_match_args_len == 2:  #196 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Callback_):  #196 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Callback_ and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Callback_, 'Callback_', 1)  #196 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #196 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1[0]  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_0 = True  #196 (line in Coconut source)
            if _coconut_match_check_0:  #196 (line in Coconut source)
                func = _coconut_match_set_name_func  #196 (line in Coconut source)

                return func  #196 (line in Coconut source)

        if not _coconut_match_check_0:  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #197 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_match_set_name_flushes = _coconut_sentinel  #197 (line in Coconut source)
                handle = _coconut_sentinel  #197 (line in Coconut source)
                flushes = _coconut_sentinel  #197 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("flushes" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #197 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("flushes")  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Handle):  #197 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Handle and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Handle, 'Handle', 1)  #197 (line in Coconut source)
                    _coconut_match_set_name_flushes = _coconut_match_temp_3  #197 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #197 (line in Coconut source)
                        _coconut_match_set_name_handle = _coconut_match_temp_4[0]  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_0 = True  #197 (line in Coconut source)
            if _coconut_match_check_0:  #197 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #197 (line in Coconut source)
                flushes = _coconut_match_set_name_flushes  #197 (line in Coconut source)

                _coconut_where_lock_0 = _threading.Lock()  #199 (line in Coconut source)


                return lambda text: IO(lambda: _write_to(_coconut_where_lock_0, handle, text, flushes))  #198 (line in Coconut source)


        if _coconut_match_check_0 is False:  #193 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _writer:', _coconut_match_args, _coconut_match_kwargs)  #193 (line in Coconut source)




def _write_to(lock: T.Any, handle: _IO.Handle, text: str, flushes: bool) -> Unit:  #202 (line in Coconut source)
    with lock:  #203 (line in Coconut source)
        unIO(_IO.hPutStr(handle, text))  #204 (line in Coconut source)
        return unIO(_IO.hFlush(handle)) if flushes else ()  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_to)  #202 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def mkRequestLogger(settings: RequestLoggerSettings) -> IO[Middleware]:  #208 (line in Coconut source)
    """
    mkRequestLogger :: RequestLoggerSettings -> IO Middleware
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(_logger(settings.outputFormat, _writer(settings.destination, settings.autoFlush)))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkRequestLogger)  #208 (line in Coconut source)


if TYPE_CHECKING:  #215 (line in Coconut source)
    _Write = _coconut.TypeAliasType("_Write", '_coconut.typing.Callable[[str], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    _Write = _coconut_type_alias('_Write', '_coconut.typing.Callable[[str], IO[T.Any]]', _coconut.globals())  #215 (line in Coconut source)



if TYPE_CHECKING:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    def _logger(format: OutputFormat, write: _Write) -> Middleware:  #218 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #218 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(format: OutputFormat, write: _Write) -> None:  #218 (line in Coconut source)
        if _coconut.isinstance(format, Apache) or _coconut.isinstance(format, ApacheWithSettings) or _coconut.isinstance(format, Detailed) or _coconut.isinstance(format, DetailedWithSettings) or _coconut.isinstance(format, CustomOutputFormat) or _coconut.isinstance(format, CustomOutputFormatWithDetails) or _coconut.isinstance(format, CustomOutputFormatWithDetailsAndHeaders):  #218 (line in Coconut source)
            pass  #218 (line in Coconut source)
        else:  #218 (line in Coconut source)
            _coconut.match_must_be_total(format)  #218 (line in Coconut source)

else:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    @_coconut_match_params('1 format, write', {"format": 'OutputFormat', "write": '_Write', "return": 'Middleware'})  #219 (line in Coconut source)
    def _logger(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #218 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #218 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #218 (line in Coconut source)

        if TYPE_CHECKING:  #218 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #218 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #218 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #218 (line in Coconut source)
        if not _coconut_match_check_1:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #220 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #220 (line in Coconut source)
                source = _coconut_sentinel  #220 (line in Coconut source)
                write = _coconut_sentinel  #220 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #220 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #220 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Apache):  #220 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Apache and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Apache, 'Apache', 1)  #220 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_6  #220 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #220 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_7[0]  #220 (line in Coconut source)
                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                            _coconut_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)
                source = _coconut_match_set_name_source  #220 (line in Coconut source)
                write = _coconut_match_set_name_write  #220 (line in Coconut source)

                return _coconut_tail_call_of(_simple)(_coconut_partial(_apache_line, ApacheSettings(source)), const(True), write)  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #221 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_sentinel  #221 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #221 (line in Coconut source)
                settings = _coconut_sentinel  #221 (line in Coconut source)
                write = _coconut_sentinel  #221 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #221 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #221 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ApacheWithSettings):  #221 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ApacheWithSettings and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, ApacheWithSettings, 'ApacheWithSettings', 1)  #221 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_9  #221 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #221 (line in Coconut source)
                        _coconut_match_set_name_settings = _coconut_match_temp_10[0]  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_1 = True  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #221 (line in Coconut source)
                write = _coconut_match_set_name_write  #221 (line in Coconut source)

                return _coconut_tail_call_of(_simple)(_coconut_partial(_apache_line, settings), settings.apacheRequestFilter, write)  #221 (line in Coconut source)

        if not _coconut_match_check_1:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
            if TYPE_CHECKING:  #222 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #222 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_sentinel  #222 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #222 (line in Coconut source)
                colors = _coconut_sentinel  #222 (line in Coconut source)
                write = _coconut_sentinel  #222 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #222 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Detailed):  #222 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Detailed and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Detailed, 'Detailed', 1)  #222 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_12  #222 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #222 (line in Coconut source)
                        _coconut_match_set_name_colors = _coconut_match_temp_13[0]  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #222 (line in Coconut source)
                write = _coconut_match_set_name_write  #222 (line in Coconut source)

                return lambda app: _coconut_partial(_detailed, DetailedSettings(colors), write, app)  #222 (line in Coconut source)

        if not _coconut_match_check_1:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #223 (line in Coconut source)
            if TYPE_CHECKING:  #223 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #223 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_sentinel  #223 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #223 (line in Coconut source)
                settings = _coconut_sentinel  #223 (line in Coconut source)
                write = _coconut_sentinel  #223 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #223 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, DetailedWithSettings):  #223 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is DetailedWithSettings and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, DetailedWithSettings, 'DetailedWithSettings', 1)  #223 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_15  #223 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #223 (line in Coconut source)
                        _coconut_match_set_name_settings = _coconut_match_temp_16[0]  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_1 = True  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #223 (line in Coconut source)
                write = _coconut_match_set_name_write  #223 (line in Coconut source)

                return lambda app: _coconut_partial(_detailed, settings, write, app)  #223 (line in Coconut source)

        if not _coconut_match_check_1:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #224 (line in Coconut source)
                _coconut_match_set_name_formatter = _coconut_sentinel  #224 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #224 (line in Coconut source)
                formatter = _coconut_sentinel  #224 (line in Coconut source)
                write = _coconut_sentinel  #224 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, CustomOutputFormat):  #224 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is CustomOutputFormat and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, CustomOutputFormat, 'CustomOutputFormat', 1)  #224 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_18  #224 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_formatter = _coconut_match_temp_19[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_1 = True  #224 (line in Coconut source)
            if _coconut_match_check_1:  #224 (line in Coconut source)
                formatter = _coconut_match_set_name_formatter  #224 (line in Coconut source)
                write = _coconut_match_set_name_write  #224 (line in Coconut source)

                return _coconut_tail_call_of(_simple)(formatter, const(True), write)  #224 (line in Coconut source)

        if not _coconut_match_check_1:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
                _coconut_match_set_name_formatter = _coconut_sentinel  #225 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #225 (line in Coconut source)
                formatter = _coconut_sentinel  #225 (line in Coconut source)
                write = _coconut_sentinel  #225 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #225 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, CustomOutputFormatWithDetails):  #225 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is CustomOutputFormatWithDetails and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, CustomOutputFormatWithDetails, 'CustomOutputFormatWithDetails', 1)  #225 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_21  #225 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_formatter = _coconut_match_temp_22[0]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_1 = True  #225 (line in Coconut source)
            if _coconut_match_check_1:  #225 (line in Coconut source)
                formatter = _coconut_match_set_name_formatter  #225 (line in Coconut source)
                write = _coconut_match_set_name_write  #225 (line in Coconut source)

                return lambda app: _coconut_lambda_partial(_with_details,  #225 (line in Coconut source)
                    lambda *args: formatter(*args[:-1]), write, app)  #226 (line in Coconut source)

        if not _coconut_match_check_1:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
            if TYPE_CHECKING:  #228 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #228 (line in Coconut source)
                _coconut_match_set_name_formatter = _coconut_sentinel  #228 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #228 (line in Coconut source)
                formatter = _coconut_sentinel  #228 (line in Coconut source)
                write = _coconut_sentinel  #228 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #228 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, CustomOutputFormatWithDetailsAndHeaders):  #228 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is CustomOutputFormatWithDetailsAndHeaders and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, CustomOutputFormatWithDetailsAndHeaders, 'CustomOutputFormatWithDetailsAndHeaders', 1)  #228 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_24  #228 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #228 (line in Coconut source)
                        _coconut_match_set_name_formatter = _coconut_match_temp_25[0]  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_1 = True  #228 (line in Coconut source)
            if _coconut_match_check_1:  #228 (line in Coconut source)
                formatter = _coconut_match_set_name_formatter  #228 (line in Coconut source)
                write = _coconut_match_set_name_write  #228 (line in Coconut source)

                return lambda app: _coconut_partial(_with_details, formatter, write, app)  #228 (line in Coconut source)



        if _coconut_match_check_1 is False:  #218 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _logger:', _coconut_match_args, _coconut_match_kwargs)  #218 (line in Coconut source)




def _simple(formatter: OutputFormatter, pred: _coconut.typing.Callable[[Request, Response], bool], write: _Write) -> Middleware:  #231 (line in Coconut source)
    return lambda app: lambda req, respond: app(req, lambda res:  #232 (line in Coconut source)
        ((bind)((  #238 (line in Coconut source)
            write(formatter(_now(), req, responseStatus(res), contentLength(responseHeaders(res))))  #234 (line in Coconut source)
            if pred(req, res)  #235 (line in Coconut source)
            else IO.__pure__(())),  #236 (line in Coconut source)
        (lambda _: respond(res)))))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple)  #231 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _now() -> str:  #242 (line in Coconut source)
    return _coconut_tail_call_of(_time.strftime)("%d/%b/%Y:%H:%M:%S %z")  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_now)  #242 (line in Coconut source)


if TYPE_CHECKING:  #245 (line in Coconut source)
    def _address(source: IPAddrSource, req: Request) -> str:  #245 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #245 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(source: IPAddrSource, req: Request) -> None:  #245 (line in Coconut source)
        if _coconut.isinstance(source, FromSocket) or _coconut.isinstance(source, FromHeader) or _coconut.isinstance(source, FromFallback):  #245 (line in Coconut source)
            pass  #245 (line in Coconut source)
        else:  #245 (line in Coconut source)
            _coconut.match_must_be_total(source)  #245 (line in Coconut source)

else:  #245 (line in Coconut source)
    @_coconut_match_params('1 source, req', {"source": 'IPAddrSource', "req": 'Request', "return": 'str'})  #245 (line in Coconut source)
    def _address(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

        if TYPE_CHECKING:  #245 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #245 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #245 (line in Coconut source)
        if not _coconut_match_check_2:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #247 (line in Coconut source)
                req = _coconut_sentinel  #247 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #247 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, FromSocket):  #247 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is FromSocket and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, FromSocket, 'FromSocket', 0)  #247 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_27  #247 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_2 = True  #247 (line in Coconut source)
            if _coconut_match_check_2:  #247 (line in Coconut source)
                req = _coconut_match_set_name_req  #247 (line in Coconut source)

                return req.remoteHost.host  #247 (line in Coconut source)

        if not _coconut_match_check_2:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #248 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #248 (line in Coconut source)
                req = _coconut_sentinel  #248 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #248 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, FromHeader):  #248 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is FromHeader and _coconut.len(_coconut_match_temp_29) == 0 else _coconut_match_data_fields(_coconut_match_temp_29, FromHeader, 'FromHeader', 0)  #248 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_30  #248 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_2 = True  #248 (line in Coconut source)
            if _coconut_match_check_2:  #248 (line in Coconut source)
                req = _coconut_match_set_name_req  #248 (line in Coconut source)

                return (req.remoteHost.host if (__coconut_none_coalesce_0__ := _from_header(req)) is None else __coconut_none_coalesce_0__)  #248 (line in Coconut source)

        if not _coconut_match_check_2:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #249 (line in Coconut source)
            if TYPE_CHECKING:  #249 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #249 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #249 (line in Coconut source)
                req = _coconut_sentinel  #249 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #249 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, FromFallback):  #249 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is FromFallback and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, FromFallback, 'FromFallback', 0)  #249 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_33  #249 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_2 = True  #249 (line in Coconut source)
            if _coconut_match_check_2:  #249 (line in Coconut source)
                req = _coconut_match_set_name_req  #249 (line in Coconut source)

                return (req.remoteHost.host if (__coconut_none_coalesce_1__ := _from_header(req)) is None else __coconut_none_coalesce_1__)  #249 (line in Coconut source)



        if _coconut_match_check_2 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _address:', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)




def _from_header(req: Request) -> _coconut.typing.Optional[str]:  #252 (line in Coconut source)
    return next((  #253 (line in Coconut source)
            value.split(b",")[0].strip().decode("latin-1")  #255 (line in Coconut source)
            for name, value in req.requestHeaders  #256 (line in Coconut source)
            if name in _ADDRESS_HEADERS),  #257 (line in Coconut source)
        None)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_header)  #252 (line in Coconut source)


_ADDRESS_HEADERS = (mk(b"X-Real-IP"), mk(b"X-Forwarded-For"))  #263 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def _text(s: bytes) -> str:  #266 (line in Coconut source)
    return _coconut_tail_call_of(s.decode)("utf-8", "replace")  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #266 (line in Coconut source)


def _apache_line(settings: ApacheSettings, now: str, req: Request, status: Status, size: Maybe[int]) -> str:  #269 (line in Coconut source)
    ip = _address(settings.apacheIPAddrSource, req)  #270 (line in Coconut source)
    user = maybe("-", _text, settings.apacheUserGetter(req))  #271 (line in Coconut source)
    first = f"{_text(req.requestMethod)} {_text(req.rawPathInfo)} {req.httpVersion}"  #272 (line in Coconut source)
    referer = maybe("", _text, req.requestHeaderReferer)  #273 (line in Coconut source)
    agent = maybe("", _text, req.requestHeaderUserAgent)  #274 (line in Coconut source)
    return f'{ip} - {user} [{now}] "{first}" {status.statusCode} {maybe("-", str, size)} "{referer}" "{agent}"\n'  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apache_line)  #269 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _body_again(req: Request, body: bytes) -> Request:  #278 (line in Coconut source)
    """A request whose body, which has been read, can be read again."""  #279 (line in Coconut source)
    ref = unIO(newIORef(body))  #280 (line in Coconut source)
    return _coconut_tail_call_of(setRequestBodyChunks)(atomicModifyIORef(ref, lambda left: (b"", left)), req)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_again)  #278 (line in Coconut source)


if TYPE_CHECKING:  #284 (line in Coconut source)
    _Respond = _coconut.TypeAliasType("_Respond", '_coconut.typing.Callable[[Response], IO[ResponseReceived]]')  # type: _coconut.typing.TypeAlias  #284 (line in Coconut source)
else:  #284 (line in Coconut source)
    _Respond = _coconut_type_alias('_Respond', '_coconut.typing.Callable[[Response], IO[ResponseReceived]]', _coconut.globals())  #284 (line in Coconut source)



@_coconut_tco  #287 (line in Coconut source)
def _since(started: int) -> NominalDiffTime:  #287 (line in Coconut source)
    return _coconut_tail_call_of(secondsToNominalDiffTime)(_fractions.Fraction((_time.perf_counter_ns() - started) // 1000, 10**6))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_since)  #287 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def _with_details(  #291 (line in Coconut source)
    formatter: OutputFormatterWithDetailsAndHeaders, write: _Write, app: Application, req: Request, respond: _Respond  #292 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #293 (line in Coconut source)
    return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(req), (lambda body: (bind)(IO(_time.perf_counter_ns), (lambda started: (  #294 (line in Coconut source)
        app(_body_again(req, body), lambda res: (bind)(newIORef(b""), (lambda sent:  #295 (line in Coconut source)
            ((bind)(respond(_recorded(sent, res)), (lambda received: (bind)(readIORef(sent), (lambda response:  #296 (line in Coconut source)
                ((bind)(  #306 (line in Coconut source)
                write(formatter(  #297 (line in Coconut source)
                    _now(),  #298 (line in Coconut source)
                    req,  #299 (line in Coconut source)
                    responseStatus(res),  #300 (line in Coconut source)
                    contentLength(responseHeaders(res)),  #301 (line in Coconut source)
                    _since(started),  #302 (line in Coconut source)
                    body,  #303 (line in Coconut source)
                    response,  #304 (line in Coconut source)
                    responseHeaders(res))),  #305 (line in Coconut source)
                (lambda _: IO.__pure__(received)))))))))))))))))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_details)  #291 (line in Coconut source)


if TYPE_CHECKING:  #312 (line in Coconut source)
    @_coconut_tco  #312 (line in Coconut source)
    def _recorded(sent: IORef[bytes], res: Response) -> Response:  #312 (line in Coconut source)
        """The response, whose body is kept in the IORef too as it's sent."""  #312 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #312 (line in Coconut source)
else:  #312 (line in Coconut source)
    @_coconut_tco  #312 (line in Coconut source)
    @_coconut_match_params('0 sent, res', {"sent": 'IORef[bytes]', "res": 'Response', "return": 'Response'})  #313 (line in Coconut source)
    def _recorded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #312 (line in Coconut source)
        """The response, whose body is kept in the IORef too as it's sent."""  #312 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #312 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #312 (line in Coconut source)

        if TYPE_CHECKING:  #312 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #312 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #312 (line in Coconut source)
        if not _coconut_match_check_3:  #315 (line in Coconut source)
            if TYPE_CHECKING:  #315 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_sentinel  #315 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #315 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_sentinel  #315 (line in Coconut source)
                _coconut_match_set_name_builder = _coconut_sentinel  #315 (line in Coconut source)
                sent = _coconut_sentinel  #315 (line in Coconut source)
                status = _coconut_sentinel  #315 (line in Coconut source)
                headers = _coconut_sentinel  #315 (line in Coconut source)
                builder = _coconut_sentinel  #315 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("sent" not in _coconut_match_kwargs):  #315 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_match_args[0]  #315 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, ResponseBuilder):  #315 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, ResponseBuilder, 'ResponseBuilder', 3)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #315 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_36[0]  #315 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_36[1]  #315 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_36[2]  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_3 = True  #315 (line in Coconut source)
            if _coconut_match_check_3:  #315 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #315 (line in Coconut source)
                status = _coconut_match_set_name_status  #315 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #315 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #315 (line in Coconut source)

                return _coconut_tail_call_of(_recorded)(sent, ResponseStream(status, headers, lambda write, _: write(builder)))  #316 (line in Coconut source)

        if not _coconut_match_check_3:  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #317 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_sentinel  #317 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #317 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_sentinel  #317 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #317 (line in Coconut source)
                sent = _coconut_sentinel  #317 (line in Coconut source)
                status = _coconut_sentinel  #317 (line in Coconut source)
                headers = _coconut_sentinel  #317 (line in Coconut source)
                body = _coconut_sentinel  #317 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("sent" not in _coconut_match_kwargs):  #317 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_match_args[0]  #317 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #317 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, ResponseStream):  #317 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, ResponseStream, 'ResponseStream', 3)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #317 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_38[0]  #317 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_38[1]  #317 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_38[2]  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_3 = True  #317 (line in Coconut source)
            if _coconut_match_check_3:  #317 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #317 (line in Coconut source)
                status = _coconut_match_set_name_status  #317 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #317 (line in Coconut source)
                body = _coconut_match_set_name_body  #317 (line in Coconut source)

                return _coconut_tail_call_of(ResponseStream)(status, headers, lambda write, flush: body(  #317 (line in Coconut source)
                    lambda piece: (bind)(modifyIORef(sent, (_coconut_complex_partial(_coconut.operator.add, {1: _as_bytes(piece)}, 2, ()))), (lambda _: write(piece))), flush))  #318 (line in Coconut source)

        if not _coconut_match_check_3:  #320 (line in Coconut source)
            if TYPE_CHECKING:  #320 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #320 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_sentinel  #320 (line in Coconut source)
                res = _coconut_sentinel  #320 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #320 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #320 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_39  #320 (line in Coconut source)
                if not _coconut_match_kwargs:  #320 (line in Coconut source)
                    _coconut_match_check_3 = True  #320 (line in Coconut source)
            if _coconut_match_check_3:  #320 (line in Coconut source)
                res = _coconut_match_set_name_res  #320 (line in Coconut source)

                return res  #320 (line in Coconut source)



        if _coconut_match_check_3 is False:  #312 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recorded:', _coconut_match_args, _coconut_match_kwargs)  #312 (line in Coconut source)




@_coconut_tco  #323 (line in Coconut source)
def _as_bytes(piece: _coconut.typing.Union[Builder, bytes]) -> bytes:  #323 (line in Coconut source)
    if (isinstance)(piece, bytes):  #323 (line in Coconut source)
        return piece  #323 (line in Coconut source)
    return _coconut_tail_call_of(toLazyByteString)(piece)  #323 (line in Coconut source)


# For while something's being written:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_bytes)  #323 (line in Coconut source)


def _in_color(settings: DetailedSettings, color: Color, text: str) -> str:  #329 (line in Coconut source)
    return setSGRCode([SetColor(Foreground(), Dull(), color),]) + text + setSGRCode([Reset(),]) if settings.useColors else text  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_color)  #329 (line in Coconut source)


_METHOD_COLORS = {b"GET": Cyan(), b"HEAD": Cyan(), b"PUT": Green(), b"POST": Yellow(), b"DELETE": Red()}  #333 (line in Coconut source)

_STATUS_COLORS = {2: Green(), 3: Yellow(), 4: Red(), 5: Magenta()}  #335 (line in Coconut source)


def _is_short(req: Request) -> bool:  #338 (line in Coconut source)
    _coconut_case_match_to_0 = req.requestBodyLength  #339 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #340 (line in Coconut source)
    if TYPE_CHECKING:  #340 (line in Coconut source)
        _coconut_match_set_name_size = _coconut_sentinel  #340 (line in Coconut source)
        size = _coconut_sentinel  #340 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, KnownLength):  #340 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_0, KnownLength, 'KnownLength', 1)  # type: _coconut_matched_fields  #340 (line in Coconut source)
        if _coconut_match_temp_40 is not None:  #340 (line in Coconut source)
            _coconut_match_set_name_size = _coconut_match_temp_40[0]  #340 (line in Coconut source)
            _coconut_case_match_check_0 = True  #340 (line in Coconut source)
    if _coconut_case_match_check_0:  #340 (line in Coconut source)
        size = _coconut_match_set_name_size  #340 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #340 (line in Coconut source)
        return size <= 2048  #340 (line in Coconut source)
    return False  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_short)  #338 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def _form_fields(req: Request, body: bytes) -> IO[_coconut.typing.Sequence[Param]]:  #344 (line in Coconut source)
    _coconut_case_match_to_1 = getRequestBodyType(req)  #345 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #346 (line in Coconut source)
    if TYPE_CHECKING:  #346 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #346 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #346 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #346 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #346 (line in Coconut source)
            _coconut_case_match_check_1 = True  #346 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #346 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)([])  #346 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #347 (line in Coconut source)
        if TYPE_CHECKING:  #347 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #347 (line in Coconut source)
            _coconut_match_set_name_body_type = _coconut_sentinel  #347 (line in Coconut source)
            body_type = _coconut_sentinel  #347 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #347 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #347 (line in Coconut source)
                _coconut_match_set_name_body_type = _coconut_match_temp_42[0]  #347 (line in Coconut source)
                _coconut_case_match_check_1 = True  #347 (line in Coconut source)
        if _coconut_case_match_check_1:  #347 (line in Coconut source)
            body_type = _coconut_match_set_name_body_type  #347 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #347 (line in Coconut source)
            @_coconut_tco  #351 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #351 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #351 (line in Coconut source)
                _coconut_match_check_4 = False  #351 (line in Coconut source)
                if TYPE_CHECKING:  #351 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_sentinel  #351 (line in Coconut source)
                    _coconut_match_set_name_files = _coconut_sentinel  #351 (line in Coconut source)
                    fields = _coconut_sentinel  #351 (line in Coconut source)
                    files = _coconut_sentinel  #351 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #351 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #351 (line in Coconut source)
                if _coconut_match_args_len == 1:  #351 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #351 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_43) == 2):  #351 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_43[0]  #351 (line in Coconut source)
                        _coconut_match_set_name_files = _coconut_match_temp_43[1]  #351 (line in Coconut source)
                        if not _coconut_match_kwargs:  #351 (line in Coconut source)
                            _coconut_match_check_4 = True  #351 (line in Coconut source)
                if _coconut_match_check_4:  #351 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #351 (line in Coconut source)
                    files = _coconut_match_set_name_files  #351 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #351 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`bind` (def ((fields, files)) => IO.__pure__([*fields, *((name, b"FILE: " + info.fileName) for name, info in files)]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)
                if _coconut_match_check_4 is False:  #351 (line in Coconut source)
                    raise _coconut_FunctionMatchError('`bind` (def ((fields, files)) => IO.__pure__([*fields, *((name, b"FILE: " + info.fileName) for name, info in files)]))', _coconut_match_args, _coconut_match_kwargs)  #351 (line in Coconut source)
                return _coconut_tail_call_of(IO.__pure__)([*fields, *((name, b"FILE: " + info.fileName) for name, info in files)])  #351 (line in Coconut source)

            return _coconut_tail_call_of((bind))(  #349 (line in Coconut source)
                sinkRequestBodyEx(noLimitParseRequestBodyOptions, lbsBackEnd, body_type, _body_again(req, body).requestBody), (_coconut_lambda_0))  #348 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #345 (line in Coconut source)
        if TYPE_CHECKING:  #345 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #345 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #345 (line in Coconut source)
                _coconut.match_already_handled()  #345 (line in Coconut source)
            else:  #345 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #345 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #345 (line in Coconut source)

    raise _coconut_MatchError('match getRequestBodyType(req):', _coconut_case_match_to_1)  #345 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form_fields)  #344 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def _detailed(  #353 (line in Coconut source)
    settings: DetailedSettings, write: _Write, app: Application, req: Request, respond: _Respond  #354 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #355 (line in Coconut source)
    return _coconut_tail_call_of((bind))((consumeRequestBodyStrict(req) if _is_short(req) else IO.__pure__(b"")), (lambda body:  #356 (line in Coconut source)
        ((bind)(_form_fields(req, body), (lambda fields: _log_request(  #357 (line in Coconut source)
            settings,  #358 (line in Coconut source)
            write,  #359 (line in Coconut source)
            app,  #360 (line in Coconut source)
            _body_again(req, body) if _is_short(req) else req,  #361 (line in Coconut source)
            respond,  #362 (line in Coconut source)
            _described(settings, req, body, fields)))))))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detailed)  #353 (line in Coconut source)


def _described(settings: DetailedSettings, req: Request, body: bytes, fields: _coconut.typing.Sequence[Param]) -> str:  #368 (line in Coconut source)
    """The lines about a request."""  #369 (line in Coconut source)
    title = lambda text: _in_color(settings, White(), text)  #370 (line in Coconut source)
    modify = maybe(Just, ident, settings.mModifyParams)  #371 (line in Coconut source)
    shown = [kept.x for kept in map(modify, fields) if (isinstance)(kept, Just)] or [  #372 (line in Coconut source)
        (name, maybe(b"", ident, value)) for name, value in req.queryString]  #373 (line in Coconut source)
# (if some fields are to be left out, the body would have them)
    has_body = body and (isinstance)(settings.mModifyParams, Nothing) and body.isascii()  #376 (line in Coconut source)
    return "".join([  #377 (line in Coconut source)
        _in_color(settings, _METHOD_COLORS.get(req.requestMethod, Magenta()), _text(req.requestMethod)),  #378 (line in Coconut source)
        f" {_text(req.rawPathInfo)}\n",  #379 (line in Coconut source)
        title("  Params: ") + show(shown) + "\n" if shown else "",  #380 (line in Coconut source)
        title("  Request Body: ") + _text(body) + "\n" if has_body else "",  #381 (line in Coconut source)
        title("  Accept: ") + maybe("", _text, lookup(hAccept, req.requestHeaders)) + "\n"])  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #368 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def _log_request(  #386 (line in Coconut source)
    settings: DetailedSettings, write: _Write, app: Application, req: Request, respond: _Respond, described: str  #387 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #388 (line in Coconut source)
    started = _time.perf_counter_ns()  #389 (line in Coconut source)
    is_wanted = maybe(const(True), ident, settings.mFilterRequests)  #390 (line in Coconut source)

    @_coconut_tco  #392 (line in Coconut source)
    def answered(res: Response) -> IO[ResponseReceived]:  #392 (line in Coconut source)
        status = responseStatus(res)  #393 (line in Coconut source)
        color = _STATUS_COLORS.get(status.statusCode // 100, Blue())  #394 (line in Coconut source)
        text = _in_color(settings, color, f"{status.statusCode} {_text(status.statusMessage)}")  #395 (line in Coconut source)
        about = "" if (isinstance)(res, ResponseRaw) else (  #396 (line in Coconut source)
            _in_color(settings, White(), "  Status: ") + f"{text} {show(_since(started))}\n")  #397 (line in Coconut source)
        logged = write(described + about) if is_wanted(req, res) else IO.__pure__(())  #399 (line in Coconut source)
        return _coconut_tail_call_of((bind))(logged, (lambda _: respond(res)))  #400 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(answered, None, lambda: {"Response": lambda: Response, "IO": lambda: IO, "ResponseReceived": lambda: ResponseReceived})  #392 (line in Coconut source)


    before = write("PRELOGGING REQUEST: " + described) if settings.mPrelogRequests else IO.__pure__(())  #402 (line in Coconut source)
    return _coconut_tail_call_of((bind))(before, (lambda _: app(req, answered)))  #403 (line in Coconut source)


#: logStdout :: Middleware
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log_request)  #386 (line in Coconut source)


logStdout: Middleware = unIO(mkRequestLogger(RequestLoggerSettings(outputFormat=Apache(FromSocket()))))  #407 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #407 (line in Coconut source)

#: logStdoutDev :: Middleware
logStdoutDev: Middleware = unIO(mkRequestLogger(defaultRequestLoggerSettings))  #410 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #410 (line in Coconut source)


__all__ = [  #413 (line in Coconut source)
    "IPAddrSource",  #414 (line in Coconut source)
    "ApacheSettings",  #415 (line in Coconut source)
    "defaultApacheSettings",  #416 (line in Coconut source)
    "setApacheIPAddrSource",  #417 (line in Coconut source)
    "setApacheRequestFilter",  #418 (line in Coconut source)
    "setApacheUserGetter",  #419 (line in Coconut source)
    "DetailedSettings",  #420 (line in Coconut source)
    "defaultDetailedSettings",  #421 (line in Coconut source)
    "OutputFormat",  #422 (line in Coconut source)
    "Destination",  #423 (line in Coconut source)
    "RequestLoggerSettings",  #424 (line in Coconut source)
    "defaultRequestLoggerSettings",  #425 (line in Coconut source)
    "mkRequestLogger",  #426 (line in Coconut source)
    "logStdout",  #427 (line in Coconut source)
    "logStdoutDev",  #428 (line in Coconut source)
    "OutputFormatter",  #429 (line in Coconut source)
    "OutputFormatterWithDetails",  #430 (line in Coconut source)
    "OutputFormatterWithDetailsAndHeaders",  #431 (line in Coconut source)
    "Callback",  #432 (line in Coconut source)
    "FromSocket",  #433 (line in Coconut source)
    "FromHeader",  #434 (line in Coconut source)
    "FromFallback",  #435 (line in Coconut source)
    "Apache",  #436 (line in Coconut source)
    "ApacheWithSettings",  #437 (line in Coconut source)
    "Detailed",  #438 (line in Coconut source)
    "DetailedWithSettings",  #439 (line in Coconut source)
    "CustomOutputFormat",  #440 (line in Coconut source)
    "CustomOutputFormatWithDetails",  #441 (line in Coconut source)
    "CustomOutputFormatWithDetailsAndHeaders",  #442 (line in Coconut source)
    "Handle",  #443 (line in Coconut source)
    "Callback_"]  #444 (line in Coconut source)
