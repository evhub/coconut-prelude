#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcaec4089

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/Network/Wai/Middleware/CombineHeaders.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Middleware.CombineHeaders (from the wai-extra package): makes one
header, with commas, of several that have the same name, for the headers that
say it's the same.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.Data.CaseInsensitive import mk  #9 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import HeaderName  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  #10 (line in Coconut source)
from prelude.Network.Wai import Application  #11 (line in Coconut source)
from prelude.Network.Wai import Middleware  #11 (line in Coconut source)
from prelude.Network.Wai import mapResponseHeaders  #11 (line in Coconut source)


class _coconut_union_HandleType(_coconut.union_base):  #14 (line in Coconut source)
    """
    data HandleType = Regular | KeepOnly ByteString
    """  #17 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Regular], _coconut.typing.Type[KeepOnly]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HandleType]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('Regular', 'KeepOnly')  #14 (line in Coconut source)
_coconut.class_named(_coconut_py_str('HandleType'))(_coconut_union_HandleType)  #14 (line in Coconut source)
class Regular(_coconut_union_HandleType, _coconut.collections.namedtuple("Regular", ()), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ()  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

class KeepOnly(_coconut_union_HandleType, _coconut.typing.NamedTuple("KeepOnly", [("value", 'bytes')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('value',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        value: bytes  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #19 (line in Coconut source)


#: regular :: HandleType
#: -- puts commas between them
if TYPE_CHECKING:  #14 (line in Coconut source)
    HandleType = Regular | KeepOnly  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_HandleType.__union_variants__ = (Regular, KeepOnly)  #14 (line in Coconut source)
    _coconut_union_HandleType.__union__ = _coconut_union_HandleType  #14 (line in Coconut source)
    HandleType = _coconut_union_HandleType  #14 (line in Coconut source)

regular: HandleType = Regular()  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)


def keepOnly(value: bytes) -> HandleType:  #27 (line in Coconut source)
    """
    keepOnly :: ByteString -> HandleType
    -- only this value, if it's one of them (such as *)
    """  #31 (line in Coconut source)
    return KeepOnly(value)  #32 (line in Coconut source)


#: type HeaderMap = Map HeaderName HandleType
if not TYPE_CHECKING: _coconut_lazy_annotate_def(keepOnly)  #27 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    HeaderMap = _coconut.TypeAliasType("HeaderMap", 'T.Mapping[HeaderName, HandleType]')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    HeaderMap = _coconut_type_alias('HeaderMap', 'T.Mapping[HeaderName, HandleType]', _coconut.globals())  #36 (line in Coconut source)



#: defaultHeaderMap :: HeaderMap
defaultHeaderMap: HeaderMap = frozendict({  #40 (line in Coconut source)
    **{mk(name): regular for name in [  #41 (line in Coconut source)
        b"Accept", b"Accept-CH", b"Accept-Charset", b"Accept-Encoding", b"Accept-Language", b"Accept-Post",  #42 (line in Coconut source)
        b"Access-Control-Allow-Headers", b"Access-Control-Allow-Methods", b"Access-Control-Expose-Headers",  #43 (line in Coconut source)
        b"Access-Control-Request-Headers", b"Allow", b"Cache-Control", b"Connection", b"Content-Encoding",  #44 (line in Coconut source)
        b"Content-Language", b"Digest", b"If-Match", b"Link", b"Permissions-Policy", b"TE", b"Trailer",  #45 (line in Coconut source)
        b"Transfer-Encoding", b"Upgrade", b"Via", b"Want-Digest"]},  #46 (line in Coconut source)
    **{mk(name): keepOnly(b"*") for name in [b"Clear-Site-Data", b"If-None-Match", b"Timing-Allow-Origin", b"Vary"]},  #48 (line in Coconut source)
    mk(b"Alt-Svc"): keepOnly(b"clear")})  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


class CombineSettings(_coconut.typing.NamedTuple("CombineSettings", [("combineHeaderMap", 'HeaderMap'), ("combineRequestHeaders", 'bool'), ("combineResponseHeaders", 'bool')])):  #53 (line in Coconut source)
    """
    data CombineSettings
    """  #60 (line in Coconut source)


#: defaultCombineSettings :: CombineSettings
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('combineHeaderMap', 'combineRequestHeaders', 'combineResponseHeaders')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        combineHeaderMap: HeaderMap  #53 (line in Coconut source)
        combineRequestHeaders: bool  #53 (line in Coconut source)
        combineResponseHeaders: bool  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (combineHeaderMap, combineRequestHeaders, combineResponseHeaders,) = _coconut.data_field_getters(3)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    def __new__(cls,  #53 (line in Coconut source)
        combineHeaderMap: HeaderMap=defaultHeaderMap,  #54 (line in Coconut source)
        combineRequestHeaders: bool=True,  #55 (line in Coconut source)
        combineResponseHeaders: bool=False):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (combineHeaderMap, combineRequestHeaders, combineResponseHeaders))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #53 (line in Coconut source)
        _field_defaults = {"combineHeaderMap": __new__.__defaults__[0], "combineRequestHeaders": __new__.__defaults__[1], "combineResponseHeaders": __new__.__defaults__[2]}  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('combineHeaderMap', 'combineRequestHeaders', 'combineResponseHeaders'))  #53 (line in Coconut source)

defaultCombineSettings: CombineSettings = CombineSettings()  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def setHeaderMap(headers: HeaderMap, settings: CombineSettings) -> CombineSettings:  #67 (line in Coconut source)
    """
    setHeaderMap :: HeaderMap -> CombineSettings -> CombineSettings
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(combineHeaderMap=headers)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHeaderMap)  #67 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def setRequestHeaders(does: bool, settings: CombineSettings) -> CombineSettings:  #74 (line in Coconut source)
    """
    setRequestHeaders :: Bool -> CombineSettings -> CombineSettings
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(combineRequestHeaders=does)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestHeaders)  #74 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def setResponseHeaders(does: bool, settings: CombineSettings) -> CombineSettings:  #81 (line in Coconut source)
    """
    setResponseHeaders :: Bool -> CombineSettings -> CombineSettings
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(combineResponseHeaders=does)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setResponseHeaders)  #81 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def setHeader(name: _coconut.typing.Union[HeaderName, bytes, str], handling: HandleType, settings: CombineSettings) -> CombineSettings:  #88 (line in Coconut source)
    """
    setHeader :: HeaderName -> HandleType -> CombineSettings -> CombineSettings
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(combineHeaderMap=frozendict({**settings.combineHeaderMap, _header_name(name): handling}))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHeader)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def removeHeader(name: _coconut.typing.Union[HeaderName, bytes, str], settings: CombineSettings) -> CombineSettings:  #95 (line in Coconut source)
    """
    removeHeader :: HeaderName -> CombineSettings -> CombineSettings
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(combineHeaderMap=frozendict({  #99 (line in Coconut source)
        other: handling for other, handling in settings.combineHeaderMap.items() if other != _header_name(name)}))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeHeader)  #95 (line in Coconut source)


def combineHeaders(settings: CombineSettings) -> Middleware:  #104 (line in Coconut source)
    """
    combineHeaders :: CombineSettings -> Middleware
    """  #107 (line in Coconut source)
    combine = _coconut_partial(_combined, settings.combineHeaderMap)  #108 (line in Coconut source)
    def combining(app: Application) -> Application:  #109 (line in Coconut source)
        return lambda req, respond: app(  #109 (line in Coconut source)
            req._replace(requestHeaders=combine(req.requestHeaders)) if settings.combineRequestHeaders else req,  #110 (line in Coconut source)
            _coconut_base_compose(_coconut_partial(mapResponseHeaders, combine), (respond, 0, False)) if settings.combineResponseHeaders else respond)  #111 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(combining, None, lambda: {"Application": lambda: Application})  #109 (line in Coconut source)


    return combining  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(combineHeaders)  #104 (line in Coconut source)


def _combined(handlings: HeaderMap, headers: _coconut.typing.Sequence[Header]) -> _coconut.typing.Sequence[Header]:  #116 (line in Coconut source)
    """The headers in order of their names, which are each there once if they can be."""  #117 (line in Coconut source)
    values: T.Mapping[HeaderName, _coconut.typing.Sequence[bytes]] = (collectby)(_coconut.operator.itemgetter((0)), headers, value_func=_coconut.operator.itemgetter((1)))  #118 (line in Coconut source)
    return [header for name in sorted(values) for header in _joined(name, handlings.get(name), values[name])]  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #116 (line in Coconut source)


if TYPE_CHECKING:  #122 (line in Coconut source)
    def _joined(name: HeaderName, handling: _coconut.typing.Optional[HandleType], values: _coconut.typing.Sequence[bytes]) -> _coconut.typing.Sequence[Header]:  #122 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    @_coconut_match_params('2 name, handling, values', {"name": 'HeaderName', "handling": '_coconut.typing.Optional[HandleType]', "values": '_coconut.typing.Sequence[bytes]', "return": '_coconut.typing.Sequence[Header]'})  #122 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #122 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #122 (line in Coconut source)
        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_sentinel  #124 (line in Coconut source)
                name = _coconut_sentinel  #124 (line in Coconut source)
                values = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("values" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                if _coconut_match_args[1] is None:  #124 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #124 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("values")  #124 (line in Coconut source)
                    _coconut_match_set_name_values = _coconut_match_temp_0  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                name = _coconut_match_set_name_name  #124 (line in Coconut source)
                values = _coconut_match_set_name_values  #124 (line in Coconut source)

                return [(name, value) for value in values]  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #125 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_sentinel  #125 (line in Coconut source)
                name = _coconut_sentinel  #125 (line in Coconut source)
                value = _coconut_sentinel  #125 (line in Coconut source)
                values = _coconut_sentinel  #125 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("values" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #125 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #125 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("values")  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, KeepOnly):  #125 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is KeepOnly and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, KeepOnly, 'KeepOnly', 1)  #125 (line in Coconut source)
                    _coconut_match_set_name_values = _coconut_match_temp_2  #125 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_3[0]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                name = _coconut_match_set_name_name  #125 (line in Coconut source)
                value = _coconut_match_set_name_value  #125 (line in Coconut source)
                values = _coconut_match_set_name_values  #125 (line in Coconut source)
                if value in values:  #125 (line in Coconut source)

                    return [(name, value),]  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut_match_check_0 = False  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #126 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #126 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_sentinel  #126 (line in Coconut source)
                name = _coconut_sentinel  #126 (line in Coconut source)
                values = _coconut_sentinel  #126 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("values" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("values")  #126 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_temp_4  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                name = _coconut_match_set_name_name  #126 (line in Coconut source)
                values = _coconut_match_set_name_values  #126 (line in Coconut source)

                return [(name, b", ".join((value.rstrip(b", \t") for value in values))),]  #126 (line in Coconut source)



        if _coconut_match_check_0 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined:', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)




__all__ = [  #129 (line in Coconut source)
    "HandleType",  #130 (line in Coconut source)
    "regular",  #131 (line in Coconut source)
    "keepOnly",  #132 (line in Coconut source)
    "defaultHeaderMap",  #133 (line in Coconut source)
    "CombineSettings",  #134 (line in Coconut source)
    "defaultCombineSettings",  #135 (line in Coconut source)
    "setHeaderMap",  #136 (line in Coconut source)
    "setRequestHeaders",  #137 (line in Coconut source)
    "setResponseHeaders",  #138 (line in Coconut source)
    "setHeader",  #139 (line in Coconut source)
    "removeHeader",  #140 (line in Coconut source)
    "combineHeaders",  #141 (line in Coconut source)
    "HeaderMap",  #142 (line in Coconut source)
    "Regular",  #143 (line in Coconut source)
    "KeepOnly"]  #144 (line in Coconut source)
