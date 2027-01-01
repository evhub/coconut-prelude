#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5491ae9d

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Servant/API/ResponseHeaders.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.API.ResponseHeaders: results that have headers with them.

    page = QueryParam("from", int) / Get([JSON], WithHeaders([Header("X-Total", int)], Users))

    def getPage(start: Maybe[int]) -> Handler[Headers[Users]] = return_(addHeader(1000, users))

The names are in the API, and the values are given in the same order, from the
outside: addHeader(first, addHeader(second, result)).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.types import either  #14 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  #15 (line in Coconut source)
import prelude.Network.HTTP.Types.Header as _Header  #16 (line in Coconut source)
from prelude.Servant.API.Internal import HeaderOf  #17 (line in Coconut source)
from prelude.Web.HttpApiData import parseHeader  #18 (line in Coconut source)
from prelude.Web.HttpApiData import toHeader  #18 (line in Coconut source)


class _coconut_union_ResponseHeader(_coconut.union_base):  #21 (line in Coconut source)
    """
    data ResponseHeader sym a = Header a | MissingHeader | UndecodableHeader ByteString
    -- (Haskell's Header is HeaderValue here, since Header is part of an API)
    """  #25 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HeaderValue], _coconut.typing.Type[MissingHeader], _coconut.typing.Type[UndecodableHeader]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ResponseHeader]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('HeaderValue', 'MissingHeader', 'UndecodableHeader')  #21 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ResponseHeader = _coconut.class_named(_coconut_py_str('ResponseHeader'))(_coconut_union_ResponseHeader)  #21 (line in Coconut source)
class HeaderValue(_coconut_union_ResponseHeader, _coconut.NamedTuple("HeaderValue", [("value", 'T.Any')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('value',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        value: T.Any  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #26 (line in Coconut source)
class MissingHeader(_coconut_union_ResponseHeader, _coconut.collections.namedtuple("MissingHeader", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

class UndecodableHeader(_coconut_union_ResponseHeader, _coconut.NamedTuple("UndecodableHeader", [("bytes", 'bytes')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('bytes',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        bytes: bytes  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bytes,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bytes',))  #28 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    ResponseHeader: _coconut.typing.TypeAlias = HeaderValue | MissingHeader | UndecodableHeader  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_ResponseHeader.__union_variants__ = (HeaderValue, MissingHeader, UndecodableHeader)  #21 (line in Coconut source)
    _coconut_union_ResponseHeader.__union__ = _coconut_union_ResponseHeader  #21 (line in Coconut source)
    ResponseHeader = _coconut_union_ResponseHeader  #21 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_Headers(_coconut.typing.Tuple['_coconut_typevar_A_0', 'T.Tuple[ResponseHeader, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ('getResponse', 'getHeadersHList')  #31 (line in Coconut source)
        def __new__(cls, getResponse: '_coconut_typevar_A_0', getHeadersHList: 'T.Tuple[ResponseHeader, ...]'):  #31 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def getResponse(self) -> '_coconut_typevar_A_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def getHeadersHList(self) -> 'T.Tuple[ResponseHeader, ...]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_Headers(_coconut.NamedTuple("Headers", [("getResponse", '_coconut_typevar_A_0'), ("getHeadersHList", 'T.Tuple[ResponseHeader, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class Headers(_coconut_data_fields_Headers[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
    """
    data Headers ls a = Headers {getResponse :: a, getHeadersHList :: HList ls}
    """  #34 (line in Coconut source)

    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('getResponse', 'getHeadersHList')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        getResponse: _coconut_typevar_A_0  #31 (line in Coconut source)
        getHeadersHList: T.Tuple[ResponseHeader, ...]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getResponse, getHeadersHList,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    def __new__(cls, getResponse: _coconut_typevar_A_0, getHeadersHList: T.Tuple[ResponseHeader, ...]=()):  #31 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getResponse, getHeadersHList))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #31 (line in Coconut source)
        _field_defaults = {"getHeadersHList": __new__.__defaults__[0]}  #31 (line in Coconut source)

    def __fmap__(  #36 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Headers[_coconut_typevar_B_0]:  #37 (line in Coconut source)
        return Headers(  #36 (line in Coconut source)
            func(self.getResponse), self.getHeadersHList)  #37 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getResponse', 'getHeadersHList'))  #36 (line in Coconut source)

class HeadersOf(_coconut.NamedTuple("HeadersOf", [("headers", '_coconut.typing.Sequence[HeaderOf[T.Any, T.Any]]'), ("result", 'T.Any')])):  #41 (line in Coconut source)
    """What an API has for the type of some Headers."""  #42 (line in Coconut source)


    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('headers', 'result')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        headers: _coconut.typing.Sequence[HeaderOf[T.Any, T.Any]]  #41 (line in Coconut source)
        result: T.Any  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (headers, result,) = _coconut.data_field_getters(2)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('headers', 'result'))  #41 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #45 (line in Coconut source)

def WithHeaders(  #45 (line in Coconut source)
    headers: _coconut.typing.Sequence[HeaderOf[T.Any, T.Any]],  #46 (line in Coconut source)
    tp: T.Type[_coconut_typevar_A_1]  #47 (line in Coconut source)
    ) -> T.Type[Headers[_coconut_typevar_A_1]]:  #48 (line in Coconut source)
    """
    type Headers (ls :: [Type]) a
    -- the type of a result, in an API, that has these headers
    """  #52 (line in Coconut source)
    return T.cast(T.Any, HeadersOf(headers, tp))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(WithHeaders)  #45 (line in Coconut source)


def _with_header(header: ResponseHeader, x: T.Any) -> Headers[T.Any]:  #56 (line in Coconut source)
    return (Headers(x.getResponse, (header, *x.getHeadersHList))  #57 (line in Coconut source)
        if (_coconut.isinstance)(x, Headers)  #58 (line in Coconut source)
        else Headers(x, (header,)))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_header)  #56 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #64 (line in Coconut source)

@T.overload  #63 (line in Coconut source)
def addHeader(value: T.Any, x: Headers[_coconut_typevar_A_2]) -> Headers[_coconut_typevar_A_2]:  # pyright: ignore[reportOverlappingOverload]  #64 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #64 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #66 (line in Coconut source)

@T.overload  #65 (line in Coconut source)
def addHeader(value: T.Any, x: _coconut_typevar_A_3) -> Headers[_coconut_typevar_A_3]:  #66 (line in Coconut source)
    ...  #66 (line in Coconut source)



@_coconut_tco  #69 (line in Coconut source)
def addHeader(value: T.Any, x: T.Any) -> T.Any:  #69 (line in Coconut source)
    """
    addHeader :: AddHeader '[Optional, Strict] h v orig new => v -> orig -> new
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(_with_header)(HeaderValue(value), x)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHeader)  #69 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #77 (line in Coconut source)

@T.overload  #76 (line in Coconut source)
def noHeader(x: Headers[_coconut_typevar_A_4]) -> Headers[_coconut_typevar_A_4]:  # pyright: ignore[reportOverlappingOverload]  #77 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #77 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #79 (line in Coconut source)

@T.overload  #78 (line in Coconut source)
def noHeader(x: _coconut_typevar_A_5) -> Headers[_coconut_typevar_A_5]:  #79 (line in Coconut source)
    ...  #79 (line in Coconut source)



@_coconut_tco  #82 (line in Coconut source)
def noHeader(x: T.Any) -> T.Any:  #82 (line in Coconut source)
    """
    noHeader :: AddHeader '[Optional, Strict] h v orig new => orig -> new
    -- leaves one of the API's headers out
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_with_header)(MissingHeader(), x)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noHeader)  #82 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    def _render_header(name: str, header: ResponseHeader) -> T.List[_Header.Header]:  #90 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #90 (line in Coconut source)
            if _coconut.isinstance(header, HeaderValue) or _coconut.isinstance(header, UndecodableHeader) or _coconut.isinstance(header, MissingHeader):  #90 (line in Coconut source)
                pass  #90 (line in Coconut source)
            else:  #90 (line in Coconut source)
                _coconut.match_must_be_total(header)  #90 (line in Coconut source)
        if _coconut.isinstance(header, HeaderValue):  #92 (line in Coconut source)
            _coconut_case_x_0 = header.value  #92 (line in Coconut source)
            return [(_header_name(name), toHeader(_coconut_case_x_0)),]  #92 (line in Coconut source)
        if _coconut.isinstance(header, UndecodableHeader):  #93 (line in Coconut source)
            _coconut_case_x_1 = header.bytes  #93 (line in Coconut source)
            return [(_header_name(name), _coconut_case_x_1),]  #93 (line in Coconut source)
        if _coconut.isinstance(header, MissingHeader):  #94 (line in Coconut source)
            return []  #94 (line in Coconut source)


        raise _coconut.NotImplementedError  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    @_coconut_match_params('2 name, header', {"name": 'str', "header": 'ResponseHeader', "return": 'T.List[_Header.Header]'})  #90 (line in Coconut source)
    def _render_header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, HeaderValue):  #92 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is HeaderValue and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, HeaderValue, 'HeaderValue', 1)  #92 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                name = _coconut_match_set_name_name  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)

                return [(_header_name(name), toHeader(x)),]  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, UndecodableHeader):  #93 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is UndecodableHeader and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, UndecodableHeader, 'UndecodableHeader', 1)  #93 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                name = _coconut_match_set_name_name  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)

                return [(_header_name(name), x),]  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if _coconut_match_args_len == 2:  #94 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, MissingHeader):  #94 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is MissingHeader and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, MissingHeader, 'MissingHeader', 0)  #94 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)

                return []  #94 (line in Coconut source)



        if _coconut_match_check_0 is False:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_header', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




if TYPE_CHECKING:  #97 (line in Coconut source)
    def splitHeaders(tp: T.Any, x: T.Any) -> (_coconut.typing.Tuple[T.List[_Header.Header], T.Any, T.Any]):  #97 (line in Coconut source)
        """
    The headers to send with a result of a type in an API, and what's to go in
    the body, and its type.
    """  #97 (line in Coconut source)

        _coconut_case_item_0 = tp  #103 (line in Coconut source)
        _coconut_case_item_1 = x  #103 (line in Coconut source)
        if _coconut.bool():  #103 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, HeadersOf)  #103 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Headers)  #103 (line in Coconut source)
            _coconut_case_headers_0 = _coconut_case_item_0.headers  #103 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_0.result  #103 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_1.getResponse  #103 (line in Coconut source)
            values = _coconut_case_item_1.getHeadersHList  #103 (line in Coconut source)
            if len(_coconut_case_headers_0) == len(values):  #103 (line in Coconut source)
                return ([sent  #105 (line in Coconut source)
                        for header, value in zip(_coconut_case_headers_0, values)  #106 (line in Coconut source)
                        for sent in _render_header(header.headerName, value)]  #107 (line in Coconut source)
                    , _coconut_case_x_2, _coconut_case_tp_0)  #108 (line in Coconut source)
        if _coconut.isinstance(tp, HeadersOf):  #112 (line in Coconut source)
            _coconut_case_headers_1 = tp.headers  #112 (line in Coconut source)
            raise TypeError(  #113 (line in Coconut source)
                f"the API has {[header.headerName for header in _coconut_case_headers_1]} for the headers of this result, unlike {x}")  #114 (line in Coconut source)
        return ([], x, tp)  #116 (line in Coconut source)


else:  #97 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"tp": 'T.Any', "x": 'T.Any', "return": '(_coconut.typing.Tuple[T.List[_Header.Header], T.Any, T.Any])'})  #97 (line in Coconut source)
    def splitHeaders(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """
    The headers to send with a result of a type in an API, and what's to go in
    the body, and its type.
    """  #97 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
        if not _coconut_match_check_1:  #103 (line in Coconut source)
            if _coconut_match_args_len == 2:  #103 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #103 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #103 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_6, HeadersOf)) and (_coconut.isinstance(_coconut_match_temp_7, Headers)):  #103 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is HeadersOf and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, HeadersOf, 'HeadersOf', 2)  #103 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Headers and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, Headers, 'Headers', 2)  #103 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #103 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_8[0]  #103 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_8[1]  #103 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #103 (line in Coconut source)
                        _coconut_match_set_name_values = _coconut_match_temp_9[1]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #103 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #103 (line in Coconut source)
                x = _coconut_match_set_name_x  #103 (line in Coconut source)
                values = _coconut_match_set_name_values  #103 (line in Coconut source)
                if len(headers) == len(values):  #103 (line in Coconut source)

                    return ([sent  #105 (line in Coconut source)
                            for header, value in zip(headers, values)  #106 (line in Coconut source)
                            for sent in _render_header(header.headerName, value)],  #107 (line in Coconut source)
                        x,  #109 (line in Coconut source)
                        tp)  #110 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut_match_check_1 = False  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, HeadersOf):  #112 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is HeadersOf and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, HeadersOf, 'HeadersOf', 2)  #112 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #112 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_12[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)

                raise TypeError(  #113 (line in Coconut source)
                    f"the API has {[header.headerName for header in headers]} for the headers of this result, unlike {x}")  #114 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #116 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #116 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_13  #116 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)

                return ([], x, tp)  #116 (line in Coconut source)



        if _coconut_match_check_1 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def splitHeaders', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




if TYPE_CHECKING:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def _find_header(header: HeaderOf[T.Any, T.Any], values: _coconut.typing.Sequence[bytes]) -> ResponseHeader:  #119 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #121 (line in Coconut source)
        if _coconut.isinstance(values, _coconut.abc.Sequence) and not _coconut.isinstance(values, (_coconut.str, _coconut.bytes)) and _coconut.len(values) == 0:  #121 (line in Coconut source)
            return MissingHeader()  #121 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #122 (line in Coconut source)
        if _coconut.isinstance(values, _coconut.abc.Sequence) and not _coconut.isinstance(values, (_coconut.str, _coconut.bytes)) and _coconut.len(values) >= 1:  #122 (line in Coconut source)
            x = values[0]  # pyright: ignore[reportGeneralTypeIssues]  #122 (line in Coconut source)
            return either(  #122 (line in Coconut source)
                const(UndecodableHeader(x)), HeaderValue, parseHeader(header.headerType, x))  #123 (line in Coconut source)


        raise _coconut.NotImplementedError  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_match_params('2 header, values', {"header": 'HeaderOf[T.Any, T.Any]', "values": '_coconut.typing.Sequence[bytes]', "return": 'ResponseHeader'})  #119 (line in Coconut source)
    def _find_header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_2:  #121 (line in Coconut source)
            if not TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #121 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #121 (line in Coconut source)
                if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #121 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 0):  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_2 = True  #121 (line in Coconut source)
                if _coconut_match_check_2:  #121 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #121 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)

                    return MissingHeader()  #121 (line in Coconut source)

        if not _coconut_match_check_2:  #122 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #122 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("header" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_args[0]  #122 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #122 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) >= 1):  #122 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_2 = True  #122 (line in Coconut source)
                if _coconut_match_check_2:  #122 (line in Coconut source)
                    header = _coconut_match_set_name_header  #122 (line in Coconut source)
                    x = _coconut_match_set_name_x  #122 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #122 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(header, [x] + _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)

                    return _coconut_tail_call_of(either)(  #122 (line in Coconut source)
                        const(UndecodableHeader(x)), HeaderValue, parseHeader(header.headerType, x))  #123 (line in Coconut source)



        if _coconut_match_check_2 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _find_header', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




def buildHeadersTo(  #127 (line in Coconut source)
    headers: _coconut.typing.Sequence[HeaderOf[T.Any, T.Any]],  #128 (line in Coconut source)
    received: _coconut.typing.Sequence[_Header.Header]  #129 (line in Coconut source)
    ) -> T.Tuple[ResponseHeader, ...]:  #130 (line in Coconut source)
    """
    buildHeadersTo :: BuildHeadersTo hs => [Network.HTTP.Types.Header] -> HList hs
    -- what a client has got for the API's headers
    """  #134 (line in Coconut source)
    return tuple(  #135 (line in Coconut source)
        (_find_header(  #136 (line in Coconut source)
            h, [x for name, x in received if name == _header_name(h.headerName)])  #137 (line in Coconut source)
        for h in headers))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildHeadersTo)  #127 (line in Coconut source)


def lookupResponseHeader(i: int, x: Headers[T.Any]) -> ResponseHeader:  #143 (line in Coconut source)
    """
    lookupResponseHeader :: HasResponseHeader h a headers => Headers headers r -> ResponseHeader h a
    -- the i'th of the API's headers. (Haskell looks for one by name, which is
    --  in the type there.)
    """  #148 (line in Coconut source)
    return x.getHeadersHList[i]  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupResponseHeader)  #143 (line in Coconut source)


__all__ = [  #152 (line in Coconut source)
    "ResponseHeader",  #153 (line in Coconut source)
    "Headers",  #154 (line in Coconut source)
    "HeadersOf",  #155 (line in Coconut source)
    "WithHeaders",  #156 (line in Coconut source)
    "addHeader",  #157 (line in Coconut source)
    "noHeader",  #158 (line in Coconut source)
    "splitHeaders",  #159 (line in Coconut source)
    "buildHeadersTo",  #160 (line in Coconut source)
    "lookupResponseHeader",  #161 (line in Coconut source)
    "HeaderValue",  #162 (line in Coconut source)
    "MissingHeader",  #163 (line in Coconut source)
    "UndecodableHeader"]  #164 (line in Coconut source)
