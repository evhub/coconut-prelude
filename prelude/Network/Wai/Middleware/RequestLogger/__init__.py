#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xadf8c670

# Compiled with Coconut version 3.4.0-post_dev39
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
def setApacheIPAddrSource(  #95 (line in Coconut source)
    source: IPAddrSource,  #96 (line in Coconut source)
    settings: ApacheSettings  #97 (line in Coconut source)
    ) -> ApacheSettings:  #98 (line in Coconut source)
    """
    setApacheIPAddrSource :: IPAddrSource -> ApacheSettings -> ApacheSettings
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(apacheIPAddrSource=source)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setApacheIPAddrSource)  #95 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def setApacheRequestFilter(  #105 (line in Coconut source)
    pred: _coconut.typing.Callable[[Request, Response], bool],  #106 (line in Coconut source)
    settings: ApacheSettings  #107 (line in Coconut source)
    ) -> ApacheSettings:  #108 (line in Coconut source)
    """
    setApacheRequestFilter :: (Request -> Response -> Bool) -> ApacheSettings -> ApacheSettings
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(apacheRequestFilter=pred)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setApacheRequestFilter)  #105 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def setApacheUserGetter(  #115 (line in Coconut source)
    getter: _coconut.typing.Callable[[Request], Maybe[bytes]],  #116 (line in Coconut source)
    settings: ApacheSettings  #117 (line in Coconut source)
    ) -> ApacheSettings:  #118 (line in Coconut source)
    """
    setApacheUserGetter :: (Request -> Maybe ByteString) -> ApacheSettings -> ApacheSettings
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(apacheUserGetter=getter)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setApacheUserGetter)  #115 (line in Coconut source)


class DetailedSettings(_coconut.typing.NamedTuple("DetailedSettings", [("useColors", 'bool'), ("mModifyParams", 'Maybe[_coconut.typing.Callable[[Param], Maybe[Param]]]'), ("mFilterRequests", 'Maybe[_coconut.typing.Callable[[Request, Response], bool]]'), ("mPrelogRequests", 'bool')])):  #125 (line in Coconut source)
    """
    data DetailedSettings = DetailedSettings {
        useColors :: Bool, mModifyParams :: Maybe (Param -> Maybe Param),
        mFilterRequests :: Maybe (Request -> Response -> Bool), mPrelogRequests :: Bool
    }
    -- mModifyParams is for leaving out passwords, and so on
    """  #137 (line in Coconut source)


#: defaultDetailedSettings :: DetailedSettings
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ('useColors', 'mModifyParams', 'mFilterRequests', 'mPrelogRequests')  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        useColors: bool  #125 (line in Coconut source)
        mModifyParams: Maybe[_coconut.typing.Callable[[Param], Maybe[Param]]]  #125 (line in Coconut source)
        mFilterRequests: Maybe[_coconut.typing.Callable[[Request, Response], bool]]  #125 (line in Coconut source)
        mPrelogRequests: bool  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (useColors, mModifyParams, mFilterRequests, mPrelogRequests,) = _coconut.data_field_getters(4)  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)
    def __new__(cls,  #125 (line in Coconut source)
        useColors: bool=True,  #126 (line in Coconut source)
        mModifyParams: Maybe[_coconut.typing.Callable[[Param], Maybe[Param]]]=nothing,  #127 (line in Coconut source)
        mFilterRequests: Maybe[_coconut.typing.Callable[[Request, Response], bool]]=nothing,  #128 (line in Coconut source)
        mPrelogRequests: bool=False):  #129 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (useColors, mModifyParams, mFilterRequests, mPrelogRequests))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #125 (line in Coconut source)
        _field_defaults = {"useColors": __new__.__defaults__[0], "mModifyParams": __new__.__defaults__[1], "mFilterRequests": __new__.__defaults__[2], "mPrelogRequests": __new__.__defaults__[3]}  #125 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('useColors', 'mModifyParams', 'mFilterRequests', 'mPrelogRequests'))  #125 (line in Coconut source)

defaultDetailedSettings: DetailedSettings = DetailedSettings()  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)

#: type OutputFormatter = ZonedDate -> Request -> Status -> Maybe Integer -> LogStr
#: -- given the time, the request, the response's status, and its length
if TYPE_CHECKING:  #145 (line in Coconut source)
    OutputFormatter = _coconut.TypeAliasType("OutputFormatter", '_coconut.typing.Callable[[str, Request, Status, Maybe[int]], str]')  # type: _coconut.typing.TypeAlias  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    OutputFormatter = _coconut_type_alias('OutputFormatter', '_coconut.typing.Callable[[str, Request, Status, Maybe[int]], str]', _coconut.globals())  #145 (line in Coconut source)

#: type OutputFormatterWithDetails =
#: --  ZonedDate -> Request -> Status -> Maybe Integer -> NominalDiffTime -> [ByteString] -> Builder -> LogStr
#: -- given how long it took, the request's body, and the response's (unless it's
#: --  from a file) too
if TYPE_CHECKING:  #150 (line in Coconut source)
    OutputFormatterWithDetails = _coconut.TypeAliasType("OutputFormatterWithDetails", '(_coconut.typing.Callable[[str, Request, Status, Maybe[int], NominalDiffTime, bytes, bytes], str])')  # type: _coconut.typing.TypeAlias  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    OutputFormatterWithDetails = _coconut_type_alias('OutputFormatterWithDetails', '(_coconut.typing.Callable[[str, Request, Status, Maybe[int], NominalDiffTime, bytes, bytes], str])', _coconut.globals())  #150 (line in Coconut source)

#: type OutputFormatterWithDetailsAndHeaders =
#: --  ZonedDate -> Request -> Status -> Maybe Integer -> NominalDiffTime -> [ByteString] -> Builder -> [Header] -> LogStr
#: -- given the response's headers too
if TYPE_CHECKING:  #156 (line in Coconut source)
    OutputFormatterWithDetailsAndHeaders = _coconut.TypeAliasType("OutputFormatterWithDetailsAndHeaders", '(_coconut.typing.Callable[[str, Request, Status, Maybe[int], NominalDiffTime, bytes, bytes, _coconut.typing.Sequence[Header]], str])')  # type: _coconut.typing.TypeAlias  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    OutputFormatterWithDetailsAndHeaders = _coconut_type_alias('OutputFormatterWithDetailsAndHeaders', '(_coconut.typing.Callable[[str, Request, Status, Maybe[int], NominalDiffTime, bytes, bytes, _coconut.typing.Sequence[Header]], str])', _coconut.globals())  #156 (line in Coconut source)



class _coconut_union_OutputFormat(_coconut.union_base):  #161 (line in Coconut source)
    """
    data OutputFormat
        = Apache IPAddrSource | ApacheWithSettings ApacheSettings
        | Detailed Bool | DetailedWithSettings DetailedSettings
        | CustomOutputFormat OutputFormatter | CustomOutputFormatWithDetails OutputFormatterWithDetails
        | CustomOutputFormatWithDetailsAndHeaders OutputFormatterWithDetailsAndHeaders
    """  #168 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    if TYPE_CHECKING:  #161 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Apache], _coconut.typing.Type[ApacheWithSettings], _coconut.typing.Type[Detailed], _coconut.typing.Type[DetailedWithSettings], _coconut.typing.Type[CustomOutputFormat], _coconut.typing.Type[CustomOutputFormatWithDetails], _coconut.typing.Type[CustomOutputFormatWithDetailsAndHeaders]], ...]]'  #161 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OutputFormat]]'  #161 (line in Coconut source)
    else:  #161 (line in Coconut source)
        _coconut_union_variants = ('Apache', 'ApacheWithSettings', 'Detailed', 'DetailedWithSettings', 'CustomOutputFormat', 'CustomOutputFormatWithDetails', 'CustomOutputFormatWithDetailsAndHeaders')  #161 (line in Coconut source)
_coconut.class_named(_coconut_py_str('OutputFormat'))(_coconut_union_OutputFormat)  #161 (line in Coconut source)
class Apache(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("Apache", [("source", 'IPAddrSource')]), _coconut.union_variant):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('source',)  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        source: IPAddrSource  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source,) = _coconut.data_field_getters(1)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source',))  #169 (line in Coconut source)
class ApacheWithSettings(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("ApacheWithSettings", [("settings", 'ApacheSettings')]), _coconut.union_variant):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('settings',)  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        settings: ApacheSettings  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settings,) = _coconut.data_field_getters(1)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settings',))  #170 (line in Coconut source)
class Detailed(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("Detailed", [("colors", 'bool')]), _coconut.union_variant):  #171 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('colors',)  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        colors: bool  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (colors,) = _coconut.data_field_getters(1)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('colors',))  #171 (line in Coconut source)
class DetailedWithSettings(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("DetailedWithSettings", [("settings", 'DetailedSettings')]), _coconut.union_variant):  #172 (line in Coconut source)
    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('settings',)  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        settings: DetailedSettings  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settings,) = _coconut.data_field_getters(1)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settings',))  #172 (line in Coconut source)
class CustomOutputFormat(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("CustomOutputFormat", [("formatter", 'OutputFormatter')]), _coconut.union_variant):  #173 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('formatter',)  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        formatter: OutputFormatter  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatter,) = _coconut.data_field_getters(1)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatter',))  #173 (line in Coconut source)
class CustomOutputFormatWithDetails(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("CustomOutputFormatWithDetails", [("formatter", 'OutputFormatterWithDetails')]), _coconut.union_variant):  #174 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('formatter',)  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        formatter: OutputFormatterWithDetails  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatter,) = _coconut.data_field_getters(1)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatter',))  #174 (line in Coconut source)
class CustomOutputFormatWithDetailsAndHeaders(_coconut_union_OutputFormat, _coconut.typing.NamedTuple("CustomOutputFormatWithDetailsAndHeaders", [("formatter", 'OutputFormatterWithDetailsAndHeaders')]), _coconut.union_variant):  #175 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('formatter',)  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        formatter: OutputFormatterWithDetailsAndHeaders  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatter,) = _coconut.data_field_getters(1)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatter',))  #175 (line in Coconut source)


#: type Callback = LogStr -> IO ()
if TYPE_CHECKING:  #161 (line in Coconut source)
    OutputFormat = Apache | ApacheWithSettings | Detailed | DetailedWithSettings | CustomOutputFormat | CustomOutputFormatWithDetails | CustomOutputFormatWithDetailsAndHeaders  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    _coconut_union_OutputFormat.__union_variants__ = (Apache, ApacheWithSettings, Detailed, DetailedWithSettings, CustomOutputFormat, CustomOutputFormatWithDetails, CustomOutputFormatWithDetailsAndHeaders)  #161 (line in Coconut source)
    _coconut_union_OutputFormat.__union__ = _coconut_union_OutputFormat  #161 (line in Coconut source)
    OutputFormat = _coconut_union_OutputFormat  #161 (line in Coconut source)

if TYPE_CHECKING:  #181 (line in Coconut source)
    Callback = _coconut.TypeAliasType("Callback", '_coconut.typing.Callable[[str], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #181 (line in Coconut source)
else:  #181 (line in Coconut source)
    Callback = _coconut_type_alias('Callback', '_coconut.typing.Callable[[str], IO[T.Any]]', _coconut.globals())  #181 (line in Coconut source)



class _coconut_union_Destination(_coconut.union_base):  #184 (line in Coconut source)
    """
    data Destination = Handle Handle | Callback Callback
    """  #187 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    if TYPE_CHECKING:  #184 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Handle], _coconut.typing.Type[Callback_]], ...]]'  #184 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Destination]]'  #184 (line in Coconut source)
    else:  #184 (line in Coconut source)
        _coconut_union_variants = ('Handle', 'Callback_')  #184 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Destination'))(_coconut_union_Destination)  #184 (line in Coconut source)
class Handle(_coconut_union_Destination, _coconut.typing.NamedTuple("Handle", [("handle", '_IO.Handle')]), _coconut.union_variant):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('handle',)  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        handle: _IO.Handle  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handle,) = _coconut.data_field_getters(1)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handle',))  #188 (line in Coconut source)
class Callback_(_coconut_union_Destination, _coconut.typing.NamedTuple("Callback_", [("func", 'Callback')]), _coconut.union_variant):  #189 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ('func',)  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        func: Callback  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #189 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    Destination = Handle | Callback_  #184 (line in Coconut source)
else:  #184 (line in Coconut source)
    _coconut_union_Destination.__union_variants__ = (Handle, Callback_)  #184 (line in Coconut source)
    _coconut_union_Destination.__union__ = _coconut_union_Destination  #184 (line in Coconut source)
    Destination = _coconut_union_Destination  #184 (line in Coconut source)

class RequestLoggerSettings(_coconut.typing.NamedTuple("RequestLoggerSettings", [("outputFormat", 'OutputFormat'), ("autoFlush", 'bool'), ("destination", 'Destination')])):  #192 (line in Coconut source)
    """
    data RequestLoggerSettings = RequestLoggerSettings {outputFormat :: OutputFormat, autoFlush :: Bool, destination :: Destination}
    """  #199 (line in Coconut source)


#: defaultRequestLoggerSettings :: RequestLoggerSettings
    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ('outputFormat', 'autoFlush', 'destination')  #192 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        outputFormat: OutputFormat  #192 (line in Coconut source)
        autoFlush: bool  #192 (line in Coconut source)
        destination: Destination  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #192 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outputFormat, autoFlush, destination,) = _coconut.data_field_getters(3)  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)
    def __new__(cls,  #192 (line in Coconut source)
        outputFormat: OutputFormat=Detailed(True),  #193 (line in Coconut source)
        autoFlush: bool=True,  #194 (line in Coconut source)
        destination: Destination=Handle(_IO.stdout)):  #195 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outputFormat, autoFlush, destination))  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #192 (line in Coconut source)
        _field_defaults = {"outputFormat": __new__.__defaults__[0], "autoFlush": __new__.__defaults__[1], "destination": __new__.__defaults__[2]}  #192 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outputFormat', 'autoFlush', 'destination'))  #192 (line in Coconut source)

defaultRequestLoggerSettings: RequestLoggerSettings = RequestLoggerSettings()  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)


if TYPE_CHECKING:  #206 (line in Coconut source)
    def _writer(destination: Destination, flushes: bool) -> _coconut.typing.Callable[[str], IO[T.Any]]:  #206 (line in Coconut source)
        """How to write something to the destination, all at once."""  #206 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #206 (line in Coconut source)
            if _coconut.isinstance(destination, Callback_) or _coconut.isinstance(destination, Handle):  #206 (line in Coconut source)
                pass  #206 (line in Coconut source)
            else:  #206 (line in Coconut source)
                _coconut.match_must_be_total(destination)  #206 (line in Coconut source)
        if _coconut.isinstance(destination, Callback_):  #209 (line in Coconut source)
            func = destination.func  #209 (line in Coconut source)
            return func  #209 (line in Coconut source)
        if _coconut.isinstance(destination, Handle):  #210 (line in Coconut source)
            handle = destination.handle  #210 (line in Coconut source)
            _coconut_where_lock_0 = _threading.Lock()  #212 (line in Coconut source)


            return lambda text: IO(lambda: _write_to(_coconut_where_lock_0, handle, text, flushes))  #211 (line in Coconut source)

        raise _coconut.NotImplementedError  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    @_coconut_match_params('1 destination, flushes', {"destination": 'Destination', "flushes": 'bool', "return": '_coconut.typing.Callable[[str], IO[T.Any]]'})  #206 (line in Coconut source)
    def _writer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)
        """How to write something to the destination, all at once."""  #206 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        if not _coconut_match_check_0:  #209 (line in Coconut source)
            if _coconut_match_args_len == 2:  #209 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Callback_):  #209 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Callback_ and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Callback_, 'Callback_', 1)  #209 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1[0]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_0 = True  #209 (line in Coconut source)
            if _coconut_match_check_0:  #209 (line in Coconut source)
                func = _coconut_match_set_name_func  #209 (line in Coconut source)

                return func  #209 (line in Coconut source)

        if not _coconut_match_check_0:  #210 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("flushes" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #210 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("flushes")  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Handle):  #210 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Handle and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Handle, 'Handle', 1)  #210 (line in Coconut source)
                    _coconut_match_set_name_flushes = _coconut_match_temp_3  #210 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #210 (line in Coconut source)
                        _coconut_match_set_name_handle = _coconut_match_temp_4[0]  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_0 = True  #210 (line in Coconut source)
            if _coconut_match_check_0:  #210 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #210 (line in Coconut source)
                flushes = _coconut_match_set_name_flushes  #210 (line in Coconut source)

                _coconut_where_lock_0 = _threading.Lock()  #212 (line in Coconut source)


                return lambda text: IO(lambda: _write_to(_coconut_where_lock_0, handle, text, flushes))  #211 (line in Coconut source)


        if _coconut_match_check_0 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _writer:', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)




def _write_to(lock: T.Any, handle: _IO.Handle, text: str, flushes: bool) -> Unit:  #215 (line in Coconut source)
    with lock:  #216 (line in Coconut source)
        unIO(_IO.hPutStr(handle, text))  #217 (line in Coconut source)
        return unIO(_IO.hFlush(handle)) if flushes else ()  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_to)  #215 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def mkRequestLogger(settings: RequestLoggerSettings) -> IO[Middleware]:  #221 (line in Coconut source)
    """
    mkRequestLogger :: RequestLoggerSettings -> IO Middleware
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(  #225 (line in Coconut source)
        _logger(settings.outputFormat, _writer(settings.destination, settings.autoFlush)))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkRequestLogger)  #221 (line in Coconut source)


if TYPE_CHECKING:  #230 (line in Coconut source)
    _Write = _coconut.TypeAliasType("_Write", '_coconut.typing.Callable[[str], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #230 (line in Coconut source)
else:  #230 (line in Coconut source)
    _Write = _coconut_type_alias('_Write', '_coconut.typing.Callable[[str], IO[T.Any]]', _coconut.globals())  #230 (line in Coconut source)



if TYPE_CHECKING:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    def _logger(format: OutputFormat, write: _Write) -> Middleware:  #233 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #233 (line in Coconut source)
            if _coconut.isinstance(format, Apache) or _coconut.isinstance(format, ApacheWithSettings) or _coconut.isinstance(format, Detailed) or _coconut.isinstance(format, DetailedWithSettings) or _coconut.isinstance(format, CustomOutputFormat) or _coconut.isinstance(format, CustomOutputFormatWithDetails) or _coconut.isinstance(format, CustomOutputFormatWithDetailsAndHeaders):  #233 (line in Coconut source)
                pass  #233 (line in Coconut source)
            else:  #233 (line in Coconut source)
                _coconut.match_must_be_total(format)  #233 (line in Coconut source)
        if _coconut.isinstance(format, Apache):  #235 (line in Coconut source)
            source = format.source  #235 (line in Coconut source)
            return _simple(  #235 (line in Coconut source)
                _coconut_partial(_apache_line, ApacheSettings(source)), const(True), write)  #236 (line in Coconut source)
        if _coconut.isinstance(format, ApacheWithSettings):  #238 (line in Coconut source)
            _coconut_case_settings_0 = format.settings  #238 (line in Coconut source)
            return _simple(  #238 (line in Coconut source)
                _coconut_partial(_apache_line, _coconut_case_settings_0), _coconut_case_settings_0.apacheRequestFilter, write)  #239 (line in Coconut source)
        if _coconut.isinstance(format, Detailed):  #241 (line in Coconut source)
            colors = format.colors  #241 (line in Coconut source)
            return lambda app: _coconut_partial(_detailed,  #241 (line in Coconut source)
                DetailedSettings(colors), write, app)  #242 (line in Coconut source)
        if _coconut.isinstance(format, DetailedWithSettings):  #244 (line in Coconut source)
            _coconut_case_settings_1 = format.settings  #244 (line in Coconut source)
            return lambda app: _coconut_partial(_detailed, _coconut_case_settings_1, write, app)  #244 (line in Coconut source)
        if _coconut.isinstance(format, CustomOutputFormat):  #245 (line in Coconut source)
            _coconut_case_formatter_0 = format.formatter  #245 (line in Coconut source)
            return _simple(_coconut_case_formatter_0, const(True), write)  #245 (line in Coconut source)
        if _coconut.isinstance(format, CustomOutputFormatWithDetails):  #246 (line in Coconut source)
            _coconut_case_formatter_1 = format.formatter  #246 (line in Coconut source)
            return lambda app: _coconut_lambda_partial(_with_details,  #246 (line in Coconut source)
                lambda *args: _coconut_case_formatter_1(*args[:-1]), write, app)  #247 (line in Coconut source)
        if _coconut.isinstance(format, CustomOutputFormatWithDetailsAndHeaders):  #250 (line in Coconut source)
            _coconut_case_formatter_2 = format.formatter  #252 (line in Coconut source)
            return lambda app: _coconut_partial(_with_details, _coconut_case_formatter_2, write, app)  #252 (line in Coconut source)


        raise _coconut.NotImplementedError  #233 (line in Coconut source)
else:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    @_coconut_match_params('1 format, write', {"format": 'OutputFormat', "write": '_Write', "return": 'Middleware'})  #234 (line in Coconut source)
    def _logger(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #233 (line in Coconut source)
        if not _coconut_match_check_1:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #235 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Apache):  #235 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Apache and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Apache, 'Apache', 1)  #235 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_6  #235 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #235 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_7[0]  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_1 = True  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                source = _coconut_match_set_name_source  #235 (line in Coconut source)
                write = _coconut_match_set_name_write  #235 (line in Coconut source)

                return _coconut_tail_call_of(_simple)(_coconut_partial(  #235 (line in Coconut source)
                    _apache_line, ApacheSettings(source)), const(True), write)  #236 (line in Coconut source)

        if not _coconut_match_check_1:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #238 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ApacheWithSettings):  #238 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ApacheWithSettings and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, ApacheWithSettings, 'ApacheWithSettings', 1)  #238 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_9  #238 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #238 (line in Coconut source)
                        _coconut_match_set_name_settings = _coconut_match_temp_10[0]  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_1 = True  #238 (line in Coconut source)
            if _coconut_match_check_1:  #238 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #238 (line in Coconut source)
                write = _coconut_match_set_name_write  #238 (line in Coconut source)

                return _coconut_tail_call_of(_simple)(_coconut_partial(  #238 (line in Coconut source)
                    _apache_line, settings), settings.apacheRequestFilter, write)  #239 (line in Coconut source)

        if not _coconut_match_check_1:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #241 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Detailed):  #241 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Detailed and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Detailed, 'Detailed', 1)  #241 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_12  #241 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #241 (line in Coconut source)
                        _coconut_match_set_name_colors = _coconut_match_temp_13[0]  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_1 = True  #241 (line in Coconut source)
            if _coconut_match_check_1:  #241 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #241 (line in Coconut source)
                write = _coconut_match_set_name_write  #241 (line in Coconut source)

                return lambda app: _coconut_partial(_detailed,  #241 (line in Coconut source)
                    DetailedSettings(colors), write, app)  #242 (line in Coconut source)

        if not _coconut_match_check_1:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #244 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #244 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, DetailedWithSettings):  #244 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is DetailedWithSettings and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, DetailedWithSettings, 'DetailedWithSettings', 1)  #244 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_15  #244 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #244 (line in Coconut source)
                        _coconut_match_set_name_settings = _coconut_match_temp_16[0]  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_1 = True  #244 (line in Coconut source)
            if _coconut_match_check_1:  #244 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #244 (line in Coconut source)
                write = _coconut_match_set_name_write  #244 (line in Coconut source)

                return lambda app: _coconut_partial(_detailed, settings, write, app)  #244 (line in Coconut source)

        if not _coconut_match_check_1:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #245 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #245 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, CustomOutputFormat):  #245 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is CustomOutputFormat and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, CustomOutputFormat, 'CustomOutputFormat', 1)  #245 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_18  #245 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #245 (line in Coconut source)
                        _coconut_match_set_name_formatter = _coconut_match_temp_19[0]  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_1 = True  #245 (line in Coconut source)
            if _coconut_match_check_1:  #245 (line in Coconut source)
                formatter = _coconut_match_set_name_formatter  #245 (line in Coconut source)
                write = _coconut_match_set_name_write  #245 (line in Coconut source)

                return _coconut_tail_call_of(_simple)(formatter, const(True), write)  #245 (line in Coconut source)

        if not _coconut_match_check_1:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #246 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, CustomOutputFormatWithDetails):  #246 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is CustomOutputFormatWithDetails and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, CustomOutputFormatWithDetails, 'CustomOutputFormatWithDetails', 1)  #246 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_21  #246 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #246 (line in Coconut source)
                        _coconut_match_set_name_formatter = _coconut_match_temp_22[0]  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_1 = True  #246 (line in Coconut source)
            if _coconut_match_check_1:  #246 (line in Coconut source)
                formatter = _coconut_match_set_name_formatter  #246 (line in Coconut source)
                write = _coconut_match_set_name_write  #246 (line in Coconut source)

                return lambda app: _coconut_lambda_partial(_with_details,  #246 (line in Coconut source)
                    lambda *args: formatter(*args[:-1]), write, app)  #247 (line in Coconut source)

        if not _coconut_match_check_1:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("write" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #249 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("write")  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, CustomOutputFormatWithDetailsAndHeaders):  #249 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is CustomOutputFormatWithDetailsAndHeaders and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, CustomOutputFormatWithDetailsAndHeaders, 'CustomOutputFormatWithDetailsAndHeaders', 1)  #249 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_24  #249 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #249 (line in Coconut source)
                        _coconut_match_set_name_formatter = _coconut_match_temp_25[0]  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_1 = True  #249 (line in Coconut source)
            if _coconut_match_check_1:  #249 (line in Coconut source)
                formatter = _coconut_match_set_name_formatter  #249 (line in Coconut source)
                write = _coconut_match_set_name_write  #249 (line in Coconut source)

                return lambda app: _coconut_partial(_with_details, formatter, write, app)  #252 (line in Coconut source)



        if _coconut_match_check_1 is False:  #233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _logger:', _coconut_match_args, _coconut_match_kwargs)  #233 (line in Coconut source)




def _simple(  #255 (line in Coconut source)
    formatter: OutputFormatter,  #256 (line in Coconut source)
    pred: _coconut.typing.Callable[[Request, Response], bool],  #257 (line in Coconut source)
    write: _Write  #258 (line in Coconut source)
    ) -> Middleware:  #259 (line in Coconut source)
    return lambda app: lambda req, respond: app(req, lambda res:  #260 (line in Coconut source)
        ((bind)((  #270 (line in Coconut source)
            write(  #262 (line in Coconut source)
                formatter(  #263 (line in Coconut source)
                    _now(), req, responseStatus(res), contentLength(responseHeaders(res))))  #264 (line in Coconut source)
            if pred(req, res)  #267 (line in Coconut source)
            else IO.__pure__(())),  #268 (line in Coconut source)
        (lambda _: respond(res)))))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple)  #255 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _now() -> str:  #274 (line in Coconut source)
    return _coconut_tail_call_of(_time.strftime)("%d/%b/%Y:%H:%M:%S %z")  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_now)  #274 (line in Coconut source)


if TYPE_CHECKING:  #277 (line in Coconut source)
    def _address(source: IPAddrSource, req: Request) -> str:  #277 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #277 (line in Coconut source)
            if _coconut.isinstance(source, FromSocket) or _coconut.isinstance(source, FromHeader) or _coconut.isinstance(source, FromFallback):  #277 (line in Coconut source)
                pass  #277 (line in Coconut source)
            else:  #277 (line in Coconut source)
                _coconut.match_must_be_total(source)  #277 (line in Coconut source)
        if _coconut.isinstance(source, FromSocket):  #279 (line in Coconut source)
            return req.remoteHost.host  #279 (line in Coconut source)
        if _coconut.isinstance(source, FromHeader):  #280 (line in Coconut source)
            return (req.remoteHost.host if (__coconut_none_coalesce_0__ := _from_header(req)) is None else __coconut_none_coalesce_0__)  #280 (line in Coconut source)
        if _coconut.isinstance(source, FromFallback):  #281 (line in Coconut source)
            return (req.remoteHost.host if (__coconut_none_coalesce_1__ := _from_header(req)) is None else __coconut_none_coalesce_1__)  #281 (line in Coconut source)


        raise _coconut.NotImplementedError  #277 (line in Coconut source)
else:  #277 (line in Coconut source)
    @_coconut_match_params('1 source, req', {"source": 'IPAddrSource', "req": 'Request', "return": 'str'})  #277 (line in Coconut source)
    def _address(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #277 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #277 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #277 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #277 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #277 (line in Coconut source)
        if not _coconut_match_check_2:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #279 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, FromSocket):  #279 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is FromSocket and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, FromSocket, 'FromSocket', 0)  #279 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_27  #279 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_2 = True  #279 (line in Coconut source)
            if _coconut_match_check_2:  #279 (line in Coconut source)
                req = _coconut_match_set_name_req  #279 (line in Coconut source)

                return req.remoteHost.host  #279 (line in Coconut source)

        if not _coconut_match_check_2:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #280 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, FromHeader):  #280 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is FromHeader and _coconut.len(_coconut_match_temp_29) == 0 else _coconut_match_data_fields(_coconut_match_temp_29, FromHeader, 'FromHeader', 0)  #280 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_30  #280 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_2 = True  #280 (line in Coconut source)
            if _coconut_match_check_2:  #280 (line in Coconut source)
                req = _coconut_match_set_name_req  #280 (line in Coconut source)

                return (req.remoteHost.host if (__coconut_none_coalesce_0__ := _from_header(req)) is None else __coconut_none_coalesce_0__)  #280 (line in Coconut source)

        if not _coconut_match_check_2:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #281 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, FromFallback):  #281 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is FromFallback and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, FromFallback, 'FromFallback', 0)  #281 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_33  #281 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_2 = True  #281 (line in Coconut source)
            if _coconut_match_check_2:  #281 (line in Coconut source)
                req = _coconut_match_set_name_req  #281 (line in Coconut source)

                return (req.remoteHost.host if (__coconut_none_coalesce_1__ := _from_header(req)) is None else __coconut_none_coalesce_1__)  #281 (line in Coconut source)



        if _coconut_match_check_2 is False:  #277 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _address:', _coconut_match_args, _coconut_match_kwargs)  #277 (line in Coconut source)




def _from_header(req: Request) -> _coconut.typing.Optional[str]:  #284 (line in Coconut source)
    return next((  #285 (line in Coconut source)
            value.split(b",")[0].strip().decode("latin-1")  #287 (line in Coconut source)
            for name, value in req.requestHeaders  #288 (line in Coconut source)
            if name in _ADDRESS_HEADERS),  #289 (line in Coconut source)
        None)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_header)  #284 (line in Coconut source)


_ADDRESS_HEADERS = (mk(b"X-Real-IP"), mk(b"X-Forwarded-For"))  #295 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _text(s: bytes) -> str:  #298 (line in Coconut source)
    return _coconut_tail_call_of(s.decode)("utf-8", "replace")  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #298 (line in Coconut source)


def _apache_line(  #301 (line in Coconut source)
    settings: ApacheSettings,  #302 (line in Coconut source)
    now: str,  #303 (line in Coconut source)
    req: Request,  #304 (line in Coconut source)
    status: Status,  #305 (line in Coconut source)
    size: Maybe[int]  #306 (line in Coconut source)
    ) -> str:  #307 (line in Coconut source)
    ip = _address(settings.apacheIPAddrSource, req)  #308 (line in Coconut source)
    user = maybe("-", _text, settings.apacheUserGetter(req))  #309 (line in Coconut source)
    first = f"{_text(req.requestMethod)} {_text(req.rawPathInfo)} {req.httpVersion}"  #310 (line in Coconut source)
    referer = maybe("", _text, req.requestHeaderReferer)  #311 (line in Coconut source)
    agent = maybe("", _text, req.requestHeaderUserAgent)  #312 (line in Coconut source)
    return f'{ip} - {user} [{now}] "{first}" {status.statusCode} {maybe("-", str, size)} "{referer}" "{agent}"\n'  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apache_line)  #301 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def _body_again(req: Request, body: bytes) -> Request:  #316 (line in Coconut source)
    """A request whose body, which has been read, can be read again."""  #317 (line in Coconut source)
    ref = unIO(newIORef(body))  #318 (line in Coconut source)
    return _coconut_tail_call_of(setRequestBodyChunks)(atomicModifyIORef(ref, lambda left: (b"", left)), req)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_again)  #316 (line in Coconut source)


if TYPE_CHECKING:  #322 (line in Coconut source)
    _Respond = _coconut.TypeAliasType("_Respond", '_coconut.typing.Callable[[Response], IO[ResponseReceived]]')  # type: _coconut.typing.TypeAlias  #322 (line in Coconut source)
else:  #322 (line in Coconut source)
    _Respond = _coconut_type_alias('_Respond', '_coconut.typing.Callable[[Response], IO[ResponseReceived]]', _coconut.globals())  #322 (line in Coconut source)



@_coconut_tco  #325 (line in Coconut source)
def _since(started: int) -> NominalDiffTime:  #325 (line in Coconut source)
    return _coconut_tail_call_of(secondsToNominalDiffTime)(  #326 (line in Coconut source)
        _fractions.Fraction((_time.perf_counter_ns() - started) // 1000, 10**6))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_since)  #325 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _with_details(  #331 (line in Coconut source)
    formatter: OutputFormatterWithDetailsAndHeaders,  #332 (line in Coconut source)
    write: _Write,  #333 (line in Coconut source)
    app: Application,  #334 (line in Coconut source)
    req: Request,  #335 (line in Coconut source)
    respond: _Respond  #336 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #337 (line in Coconut source)
    return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(req), (lambda body: (bind)(IO(_time.perf_counter_ns), (lambda started: (  #338 (line in Coconut source)
        app(_body_again(req, body), lambda res: (bind)(newIORef(b""), (lambda sent:  #339 (line in Coconut source)
            ((bind)(respond(_recorded(sent, res)), (lambda received: (bind)(readIORef(sent), (lambda response:  #340 (line in Coconut source)
                ((bind)(  #350 (line in Coconut source)
                write(formatter(  #341 (line in Coconut source)
                    _now(),  #342 (line in Coconut source)
                    req,  #343 (line in Coconut source)
                    responseStatus(res),  #344 (line in Coconut source)
                    contentLength(responseHeaders(res)),  #345 (line in Coconut source)
                    _since(started),  #346 (line in Coconut source)
                    body,  #347 (line in Coconut source)
                    response,  #348 (line in Coconut source)
                    responseHeaders(res))),  #349 (line in Coconut source)
                (lambda _: IO.__pure__(received)))))))))))))))))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_details)  #331 (line in Coconut source)


if TYPE_CHECKING:  #356 (line in Coconut source)
    @_coconut_tco  #356 (line in Coconut source)
    def _recorded(sent: IORef[bytes], res: Response) -> Response:  #356 (line in Coconut source)
        """The response, whose body is kept in the IORef too as it's sent."""  #356 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ResponseBuilder, 'ResponseBuilder', 3)  # type: _coconut_matched_fields  #359 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ResponseStream, 'ResponseStream', 3)  # type: _coconut_matched_fields  #361 (line in Coconut source)
        if _coconut.isinstance(res, ResponseBuilder):  #359 (line in Coconut source)
            _coconut_case_status_0 = _coconut.fields_of(ResponseBuilder)(res)[0]  #359 (line in Coconut source)
            _coconut_case_headers_0 = _coconut.fields_of(ResponseBuilder)(res)[1]  #359 (line in Coconut source)
            builder = _coconut.fields_of(ResponseBuilder)(res)[2]  #359 (line in Coconut source)
            return _recorded(sent, ResponseStream(_coconut_case_status_0, _coconut_case_headers_0, lambda write, _: write(builder)))  #360 (line in Coconut source)
        if _coconut.isinstance(res, ResponseStream):  #361 (line in Coconut source)
            _coconut_case_status_1 = _coconut.fields_of(ResponseStream)(res)[0]  #361 (line in Coconut source)
            _coconut_case_headers_1 = _coconut.fields_of(ResponseStream)(res)[1]  #361 (line in Coconut source)
            body = _coconut.fields_of(ResponseStream)(res)[2]  #361 (line in Coconut source)
            return ResponseStream(_coconut_case_status_1, _coconut_case_headers_1, lambda write, flush: body(  #361 (line in Coconut source)
                lambda piece: (bind)(modifyIORef(sent, (_coconut_complex_partial(_coconut.operator.add, {1: _as_bytes(piece)}, 2, ()))), (lambda _: write(piece))),  #362 (line in Coconut source)
                flush))  #363 (line in Coconut source)
        return res  #365 (line in Coconut source)


else:  #356 (line in Coconut source)
    @_coconut_tco  #356 (line in Coconut source)
    @_coconut_match_params('0 sent, res', {"sent": 'IORef[bytes]', "res": 'Response', "return": 'Response'})  #357 (line in Coconut source)
    def _recorded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #356 (line in Coconut source)
        """The response, whose body is kept in the IORef too as it's sent."""  #356 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #356 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #356 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #356 (line in Coconut source)
        if not _coconut_match_check_3:  #359 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("sent" not in _coconut_match_kwargs):  #359 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_match_args[0]  #359 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #359 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, ResponseBuilder):  #359 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, ResponseBuilder, 'ResponseBuilder', 3)  # type: _coconut_matched_fields  #359 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #359 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_36[0]  #359 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_36[1]  #359 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_36[2]  #359 (line in Coconut source)
                        if not _coconut_match_kwargs:  #359 (line in Coconut source)
                            _coconut_match_check_3 = True  #359 (line in Coconut source)
            if _coconut_match_check_3:  #359 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #359 (line in Coconut source)
                status = _coconut_match_set_name_status  #359 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #359 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #359 (line in Coconut source)

                return _coconut_tail_call_of(_recorded)(sent, ResponseStream(status, headers, lambda write, _: write(builder)))  #360 (line in Coconut source)

        if not _coconut_match_check_3:  #361 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("sent" not in _coconut_match_kwargs):  #361 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_match_args[0]  #361 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, ResponseStream):  #361 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, ResponseStream, 'ResponseStream', 3)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #361 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_38[0]  #361 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_38[1]  #361 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_38[2]  #361 (line in Coconut source)
                        if not _coconut_match_kwargs:  #361 (line in Coconut source)
                            _coconut_match_check_3 = True  #361 (line in Coconut source)
            if _coconut_match_check_3:  #361 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #361 (line in Coconut source)
                status = _coconut_match_set_name_status  #361 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #361 (line in Coconut source)
                body = _coconut_match_set_name_body  #361 (line in Coconut source)

                return _coconut_tail_call_of(ResponseStream)(status, headers, lambda write, flush: body(  #361 (line in Coconut source)
                    lambda piece: (bind)(modifyIORef(sent, (_coconut_complex_partial(_coconut.operator.add, {1: _as_bytes(piece)}, 2, ()))), (lambda _: write(piece))),  #362 (line in Coconut source)
                    flush))  #363 (line in Coconut source)

        if not _coconut_match_check_3:  #365 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #365 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_39  #365 (line in Coconut source)
                if not _coconut_match_kwargs:  #365 (line in Coconut source)
                    _coconut_match_check_3 = True  #365 (line in Coconut source)
            if _coconut_match_check_3:  #365 (line in Coconut source)
                res = _coconut_match_set_name_res  #365 (line in Coconut source)

                return res  #365 (line in Coconut source)



        if _coconut_match_check_3 is False:  #356 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recorded:', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)




@_coconut_tco  #368 (line in Coconut source)
def _as_bytes(piece: _coconut.typing.Union[Builder, bytes]) -> bytes:  #368 (line in Coconut source)
    if (isinstance)(piece, bytes):  #369 (line in Coconut source)
        return piece  #369 (line in Coconut source)
    return _coconut_tail_call_of(toLazyByteString)(piece)  #369 (line in Coconut source)


# For while something's being written:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_bytes)  #368 (line in Coconut source)


def _in_color(settings: DetailedSettings, color: Color, text: str) -> str:  #376 (line in Coconut source)
    return (  #377 (line in Coconut source)
        setSGRCode([SetColor(Foreground(), Dull(), color),])  #378 (line in Coconut source)
        + text  #379 (line in Coconut source)
        + setSGRCode([Reset(),])  #380 (line in Coconut source)
        if settings.useColors  #381 (line in Coconut source)
        else text)  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_color)  #376 (line in Coconut source)


_METHOD_COLORS = {  #386 (line in Coconut source)
    b"GET": Cyan(), b"HEAD": Cyan(), b"PUT": Green(), b"POST": Yellow(), b"DELETE": Red()}  #387 (line in Coconut source)

_STATUS_COLORS = {2: Green(), 3: Yellow(), 4: Red(), 5: Magenta()}  #390 (line in Coconut source)


def _is_short(req: Request) -> bool:  #393 (line in Coconut source)
    _coconut_case_match_to_0 = req.requestBodyLength  #394 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #395 (line in Coconut source)
    if TYPE_CHECKING:  #395 (line in Coconut source)
        _coconut_match_set_name_size = _coconut_sentinel  #395 (line in Coconut source)
        size = _coconut_sentinel  #395 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, KnownLength):  #395 (line in Coconut source)
        _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_0, KnownLength, 'KnownLength', 1)  # type: _coconut_matched_fields  #395 (line in Coconut source)
        if _coconut_match_temp_40 is not None:  #395 (line in Coconut source)
            _coconut_match_set_name_size = _coconut_match_temp_40[0]  #395 (line in Coconut source)
            _coconut_case_match_check_0 = True  #395 (line in Coconut source)
    if _coconut_case_match_check_0:  #395 (line in Coconut source)
        size = _coconut_match_set_name_size  #395 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #395 (line in Coconut source)
        return size <= 2048  #395 (line in Coconut source)
    return False  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_short)  #393 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def _form_fields(req: Request, body: bytes) -> IO[_coconut.typing.Sequence[Param]]:  #399 (line in Coconut source)
    _coconut_case_match_to_1 = getRequestBodyType(req)  #400 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #401 (line in Coconut source)
    if TYPE_CHECKING:  #401 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #401 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #401 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #401 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #401 (line in Coconut source)
            _coconut_case_match_check_1 = True  #401 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #401 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)([])  #401 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #402 (line in Coconut source)
        if TYPE_CHECKING:  #402 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #402 (line in Coconut source)
            _coconut_match_set_name_body_type = _coconut_sentinel  #402 (line in Coconut source)
            body_type = _coconut_sentinel  #402 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #402 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #402 (line in Coconut source)
                _coconut_match_set_name_body_type = _coconut_match_temp_42[0]  #402 (line in Coconut source)
                _coconut_case_match_check_1 = True  #402 (line in Coconut source)
        if _coconut_case_match_check_1:  #402 (line in Coconut source)
            body_type = _coconut_match_set_name_body_type  #402 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #402 (line in Coconut source)
            @_coconut_tco  #406 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #406 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #406 (line in Coconut source)
                _coconut_match_check_4 = False  #406 (line in Coconut source)
                if TYPE_CHECKING:  #406 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_sentinel  #406 (line in Coconut source)
                    _coconut_match_set_name_files = _coconut_sentinel  #406 (line in Coconut source)
                    fields = _coconut_sentinel  #406 (line in Coconut source)
                    files = _coconut_sentinel  #406 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #406 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #406 (line in Coconut source)
                if _coconut_match_args_len == 1:  #406 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #406 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_43) == 2):  #406 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_43[0]  #406 (line in Coconut source)
                        _coconut_match_set_name_files = _coconut_match_temp_43[1]  #406 (line in Coconut source)
                        if not _coconut_match_kwargs:  #406 (line in Coconut source)
                            _coconut_match_check_4 = True  #406 (line in Coconut source)
                if _coconut_match_check_4:  #406 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #406 (line in Coconut source)
                    files = _coconut_match_set_name_files  #406 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #406 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`bind` (def ((fields, files)) => IO.__pure__([*fields, *((name, b"FILE: " + info.fileName) for name, info in files)]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #406 (line in Coconut source)
                if _coconut_match_check_4 is False:  #406 (line in Coconut source)
                    raise _coconut_FunctionMatchError('`bind` (def ((fields, files)) => IO.__pure__([*fields, *((name, b"FILE: " + info.fileName) for name, info in files)]))', _coconut_match_args, _coconut_match_kwargs)  #406 (line in Coconut source)
                return _coconut_tail_call_of(IO.__pure__)([*fields, *((name, b"FILE: " + info.fileName) for name, info in files)])  #406 (line in Coconut source)

            return _coconut_tail_call_of((bind))(  #404 (line in Coconut source)
                sinkRequestBodyEx(noLimitParseRequestBodyOptions, lbsBackEnd, body_type, _body_again(req, body).requestBody), (_coconut_lambda_0))  #403 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #400 (line in Coconut source)
        if TYPE_CHECKING:  #400 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #400 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #400 (line in Coconut source)
                _coconut.match_already_handled()  #400 (line in Coconut source)
            else:  #400 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #400 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #400 (line in Coconut source)

    raise _coconut_MatchError('match getRequestBodyType(req):', _coconut_case_match_to_1)  #400 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form_fields)  #399 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def _detailed(  #408 (line in Coconut source)
    settings: DetailedSettings,  #409 (line in Coconut source)
    write: _Write,  #410 (line in Coconut source)
    app: Application,  #411 (line in Coconut source)
    req: Request,  #412 (line in Coconut source)
    respond: _Respond  #413 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #414 (line in Coconut source)
    return _coconut_tail_call_of((bind))((consumeRequestBodyStrict(req) if _is_short(req) else IO.__pure__(b"")), (lambda body:  #415 (line in Coconut source)
        ((bind)(_form_fields(req, body), (lambda fields: _log_request(  #416 (line in Coconut source)
            settings,  #417 (line in Coconut source)
            write,  #418 (line in Coconut source)
            app,  #419 (line in Coconut source)
            _body_again(req, body) if _is_short(req) else req,  #420 (line in Coconut source)
            respond,  #421 (line in Coconut source)
            _described(settings, req, body, fields)))))))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detailed)  #408 (line in Coconut source)


def _described(  #427 (line in Coconut source)
    settings: DetailedSettings,  #428 (line in Coconut source)
    req: Request,  #429 (line in Coconut source)
    body: bytes,  #430 (line in Coconut source)
    fields: _coconut.typing.Sequence[Param]  #431 (line in Coconut source)
    ) -> str:  #432 (line in Coconut source)
    """The lines about a request."""  #433 (line in Coconut source)
    title = lambda text: _in_color(settings, White(), text)  #434 (line in Coconut source)
    modify = maybe(Just, ident, settings.mModifyParams)  #435 (line in Coconut source)
    shown = [kept.x for kept in map(modify, fields) if (isinstance)(kept, Just)] or [  #436 (line in Coconut source)
        (name, maybe(b"", ident, value)) for name, value in req.queryString]  #437 (line in Coconut source)
# (if some fields are to be left out, the body would have them)
    has_body = body and (isinstance)(settings.mModifyParams, Nothing) and body.isascii()  #440 (line in Coconut source)
    return "".join([  #441 (line in Coconut source)
        _in_color(  #442 (line in Coconut source)
            settings,  #443 (line in Coconut source)
            _METHOD_COLORS.get(req.requestMethod, Magenta()),  #444 (line in Coconut source)
            _text(req.requestMethod)),  #445 (line in Coconut source)
        f" {_text(req.rawPathInfo)}\n",  #447 (line in Coconut source)
        title("  Params: ") + show(shown) + "\n" if shown else "",  #448 (line in Coconut source)
        title("  Request Body: ") + _text(body) + "\n" if has_body else "",  #449 (line in Coconut source)
        title("  Accept: ") + maybe(  #450 (line in Coconut source)
            "", _text, lookup(hAccept, req.requestHeaders)  #451 (line in Coconut source)
        ) + "\n"])  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #427 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def _log_request(  #456 (line in Coconut source)
    settings: DetailedSettings,  #457 (line in Coconut source)
    write: _Write,  #458 (line in Coconut source)
    app: Application,  #459 (line in Coconut source)
    req: Request,  #460 (line in Coconut source)
    respond: _Respond,  #461 (line in Coconut source)
    described: str  #462 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #463 (line in Coconut source)
    started = _time.perf_counter_ns()  #464 (line in Coconut source)
    is_wanted = maybe(const(True), ident, settings.mFilterRequests)  #465 (line in Coconut source)

    @_coconut_tco  #467 (line in Coconut source)
    def answered(res: Response) -> IO[ResponseReceived]:  #467 (line in Coconut source)
        status = responseStatus(res)  #468 (line in Coconut source)
        color = _STATUS_COLORS.get(status.statusCode // 100, Blue())  #469 (line in Coconut source)
        text = _in_color(  #470 (line in Coconut source)
            settings, color, f"{status.statusCode} {_text(status.statusMessage)}")  #471 (line in Coconut source)
        about = "" if (isinstance)(res, ResponseRaw) else (  #473 (line in Coconut source)
            _in_color(settings, White(), "  Status: ")  #474 (line in Coconut source)
            + f"{text} {show(_since(started))}\n")  #475 (line in Coconut source)
        logged = write(described + about) if is_wanted(req, res) else IO.__pure__(())  #477 (line in Coconut source)
        return _coconut_tail_call_of((bind))(logged, (lambda _: respond(res)))  #478 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(answered, None, lambda: {"Response": lambda: Response, "IO": lambda: IO, "ResponseReceived": lambda: ResponseReceived})  #467 (line in Coconut source)


    before = (  #480 (line in Coconut source)
        write("PRELOGGING REQUEST: " + described)  #481 (line in Coconut source)
        if settings.mPrelogRequests  #482 (line in Coconut source)
        else IO.__pure__(()))  #483 (line in Coconut source)
    return _coconut_tail_call_of((bind))(before, (lambda _: app(req, answered)))  #485 (line in Coconut source)


#: logStdout :: Middleware
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log_request)  #456 (line in Coconut source)


logStdout: Middleware = unIO(  #489 (line in Coconut source)
    mkRequestLogger(RequestLoggerSettings(outputFormat=Apache(FromSocket()))))  #490 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #489 (line in Coconut source)

#: logStdoutDev :: Middleware
logStdoutDev: Middleware = unIO(mkRequestLogger(defaultRequestLoggerSettings))  #494 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #494 (line in Coconut source)


__all__ = [  #497 (line in Coconut source)
    "IPAddrSource",  #498 (line in Coconut source)
    "ApacheSettings",  #499 (line in Coconut source)
    "defaultApacheSettings",  #500 (line in Coconut source)
    "setApacheIPAddrSource",  #501 (line in Coconut source)
    "setApacheRequestFilter",  #502 (line in Coconut source)
    "setApacheUserGetter",  #503 (line in Coconut source)
    "DetailedSettings",  #504 (line in Coconut source)
    "defaultDetailedSettings",  #505 (line in Coconut source)
    "OutputFormat",  #506 (line in Coconut source)
    "Destination",  #507 (line in Coconut source)
    "RequestLoggerSettings",  #508 (line in Coconut source)
    "defaultRequestLoggerSettings",  #509 (line in Coconut source)
    "mkRequestLogger",  #510 (line in Coconut source)
    "logStdout",  #511 (line in Coconut source)
    "logStdoutDev",  #512 (line in Coconut source)
    "OutputFormatter",  #513 (line in Coconut source)
    "OutputFormatterWithDetails",  #514 (line in Coconut source)
    "OutputFormatterWithDetailsAndHeaders",  #515 (line in Coconut source)
    "Callback",  #516 (line in Coconut source)
    "FromSocket",  #517 (line in Coconut source)
    "FromHeader",  #518 (line in Coconut source)
    "FromFallback",  #519 (line in Coconut source)
    "Apache",  #520 (line in Coconut source)
    "ApacheWithSettings",  #521 (line in Coconut source)
    "Detailed",  #522 (line in Coconut source)
    "DetailedWithSettings",  #523 (line in Coconut source)
    "CustomOutputFormat",  #524 (line in Coconut source)
    "CustomOutputFormatWithDetails",  #525 (line in Coconut source)
    "CustomOutputFormatWithDetailsAndHeaders",  #526 (line in Coconut source)
    "Handle",  #527 (line in Coconut source)
    "Callback_"]  #528 (line in Coconut source)
