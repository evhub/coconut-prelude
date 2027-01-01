#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff8ee67a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Colonnade/Encode.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Colonnade.Encode: what Colonnade's tables are made of, and functions that turn
rows and headers into whatever a kind of output needs, such as HTML.

A row is made by rowMonoidal or rowMonadic from a Colonnade and a value, and a header by
headerMonoidal or headerMonadic, or for a Cornice, by headersMonoidal from what annotate gives.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.foldable import foldMap  #11 (line in Coconut source)
from prelude.base.foldable import mapM  #11 (line in Coconut source)
from prelude.base.foldable import mapM_  #11 (line in Coconut source)
from prelude.base.foldable import toList  #11 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Monad import foldM  #13 (line in Coconut source)


# Headers:


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #26 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_fields_Headed(_coconut.typing.Tuple['_coconut_typevar_C_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0]):  #19 (line in Coconut source)
        __match_args__ = ('getHeaded',)  #19 (line in Coconut source)
        def __new__(cls, getHeaded: '_coconut_typevar_C_0'):  #19 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def getHeaded(self) -> '_coconut_typevar_C_0':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    class _coconut_data_fields_Headed(_coconut.NamedTuple("Headed", [("getHeaded", '_coconut_typevar_C_0')]), _coconut.typing.Generic[_coconut_typevar_C_0]):  #19 (line in Coconut source)
        __slots__ = ()  #19 (line in Coconut source)
class Headed(_coconut_data_fields_Headed[_coconut_typevar_C_0], _coconut.typing.Generic[_coconut_typevar_C_0]):  #19 (line in Coconut source)
    """
    newtype Headed a = Headed {getHeaded :: a}
    -- a column's header
    """  #23 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('getHeaded',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        getHeaded: _coconut_typevar_C_0  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getHeaded,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_C_0], _coconut_typevar_D_0]) -> Headed[_coconut_typevar_D_0]:  #24 (line in Coconut source)
        return Headed(func(self.getHeaded))  #24 (line in Coconut source)

    @staticmethod  #25 (line in Coconut source)
    def __pure__(x: _coconut_typevar_D_1) -> Headed[_coconut_typevar_D_1]:  #26 (line in Coconut source)
        return Headed(x)  #26 (line in Coconut source)

    def __ap__(self, other: T.Any) -> Headed[T.Any]:  # type: ignore  #27 (line in Coconut source)
        return Headed(self.getHeaded(other.getHeaded))  # type: ignore  #27 (line in Coconut source)

    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_C_0]:  #28 (line in Coconut source)
        return (self.getHeaded,)  #28 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getHeaded',))  #28 (line in Coconut source)

class Headless(_coconut.collections.namedtuple("Headless", ())):  #31 (line in Coconut source)
    """
    data Headless a = Headless
    -- instead of a header, in a table that has none
    """  #35 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Headless:  #36 (line in Coconut source)
        return self  #36 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Headless:  #37 (line in Coconut source)
        return self  #37 (line in Coconut source)

    @staticmethod  #38 (line in Coconut source)
    def __pure__(x: T.Any) -> Headless:  #39 (line in Coconut source)
        return Headless()  #39 (line in Coconut source)

    def __ap__(self, other: Headless) -> Headless:  #40 (line in Coconut source)
        return self  #40 (line in Coconut source)

    def __toList__(self) -> _coconut.typing.Sequence[T.Any]:  #41 (line in Coconut source)
        return ()  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #41 (line in Coconut source)

_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_D_2 = _coconut.typing.TypeVar("_coconut_typevar_D_2", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #44 (line in Coconut source)
    class _coconut_data_fields_Sized(_coconut.typing.Tuple['T.Any', '_coconut.typing.Union[Headed[_coconut_typevar_C_1], Headless]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_1]):  #44 (line in Coconut source)
        __match_args__ = ('sizedSize', 'sizedContent')  #44 (line in Coconut source)
        def __new__(cls, sizedSize: 'T.Any', sizedContent: '_coconut.typing.Union[Headed[_coconut_typevar_C_1], Headless]'):  #44 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def sizedSize(self) -> 'T.Any':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def sizedContent(self) -> '_coconut.typing.Union[Headed[_coconut_typevar_C_1], Headless]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    class _coconut_data_fields_Sized(_coconut.NamedTuple("Sized", [("sizedSize", 'T.Any'), ("sizedContent", '_coconut.typing.Union[Headed[_coconut_typevar_C_1], Headless]')]), _coconut.typing.Generic[_coconut_typevar_C_1]):  #44 (line in Coconut source)
        __slots__ = ()  #44 (line in Coconut source)
class Sized(_coconut_data_fields_Sized[_coconut_typevar_C_1], _coconut.typing.Generic[_coconut_typevar_C_1]):  #44 (line in Coconut source)
    """
    data Sized sz f a = Sized {sizedSize :: sz, sizedContent :: f a}
    -- a header, and how wide its column is
    """  #48 (line in Coconut source)

    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('sizedSize', 'sizedContent')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        sizedSize: T.Any  #44 (line in Coconut source)
        sizedContent: _coconut.typing.Union[Headed[_coconut_typevar_C_1], Headless]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sizedSize, sizedContent,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_C_1], _coconut_typevar_D_2]) -> Sized[_coconut_typevar_D_2]:  #50 (line in Coconut source)
        return Sized(self.sizedSize, self.sizedContent.__fmap__(func))  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_C_1]:  #53 (line in Coconut source)
        return _coconut_tail_call_of(self.sizedContent.__toList__)()  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sizedSize', 'sizedContent'))  #53 (line in Coconut source)

_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #56 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    Header = _coconut.TypeAliasType("Header", '_coconut.typing.Union[Headed[_coconut_typevar_C_2], Headless, Sized[_coconut_typevar_C_2]]', type_params=(_coconut_typevar_C_2,))  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    Header = _coconut_type_alias('Header', '_coconut.typing.Union[Headed[_coconut_typevar_C_2], Headless, Sized[_coconut_typevar_C_2]]', _coconut.globals(), None, None, (_coconut_typevar_C_2,))  #56 (line in Coconut source)



if TYPE_CHECKING:  #59 (line in Coconut source)
    def _size_of(head: Header[T.Any]) -> Maybe[int]:  #59 (line in Coconut source)

        if _coconut.isinstance(head, Sized):  #61 (line in Coconut source)
            size = head.sizedSize  #61 (line in Coconut source)
            return size  #61 (line in Coconut source)
        return nothing  #62 (line in Coconut source)


# Columns:


else:  #59 (line in Coconut source)
    @_coconut_match_params('1 head', {"head": 'Header[T.Any]', "return": 'Maybe[int]'})  #59 (line in Coconut source)
    def _size_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #59 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Sized):  #61 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Sized and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Sized, 'Sized', 2)  #61 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_1[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                size = _coconut_match_set_name_size  #61 (line in Coconut source)

                return size  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)

                return nothing  #62 (line in Coconut source)






        if _coconut_match_check_0 is False:  #59 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _size_of', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #68 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #68 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_D_3 = _coconut.typing.TypeVar("_coconut_typevar_D_3", infer_variance=True)  #73 (line in Coconut source)
if TYPE_CHECKING:  #68 (line in Coconut source)
    class _coconut_data_fields_OneColonnade(_coconut.typing.Tuple['Header[_coconut_typevar_C_3]', '_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_3]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_C_3]):  #68 (line in Coconut source)
        __match_args__ = ('oneColonnadeHead', 'oneColonnadeEncode')  #68 (line in Coconut source)
        def __new__(cls, oneColonnadeHead: 'Header[_coconut_typevar_C_3]', oneColonnadeEncode: '_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_3]'):  #68 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def oneColonnadeHead(self) -> 'Header[_coconut_typevar_C_3]':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def oneColonnadeEncode(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_3]':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    class _coconut_data_fields_OneColonnade(_coconut.NamedTuple("OneColonnade", [("oneColonnadeHead", 'Header[_coconut_typevar_C_3]'), ("oneColonnadeEncode", '_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_3]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_C_3]):  #68 (line in Coconut source)
        __slots__ = ()  #68 (line in Coconut source)
class OneColonnade(_coconut_data_fields_OneColonnade[_coconut_typevar_A_0, _coconut_typevar_C_3], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_C_3]):  #68 (line in Coconut source)
    """
    data OneColonnade h a c = OneColonnade {oneColonnadeHead :: h c, oneColonnadeEncode :: a -> c}
    """  #71 (line in Coconut source)

    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('oneColonnadeHead', 'oneColonnadeEncode')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        oneColonnadeHead: Header[_coconut_typevar_C_3]  #68 (line in Coconut source)
        oneColonnadeEncode: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_3]  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (oneColonnadeHead, oneColonnadeEncode,) = _coconut.data_field_getters(2)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_A_0], g: _coconut.typing.Callable[[_coconut_typevar_C_3], _coconut_typevar_D_3]) -> OneColonnade[_coconut_typevar_B_0, _coconut_typevar_D_3]:  #73 (line in Coconut source)
        return OneColonnade(  #74 (line in Coconut source)
            self.oneColonnadeHead.__fmap__(g), _coconut_base_compose(f, (self.oneColonnadeEncode, 0, False), (g, 0, False)))  #75 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('oneColonnadeHead', 'oneColonnadeEncode'))  #74 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_D_4 = _coconut.typing.TypeVar("_coconut_typevar_D_4", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_D_5 = _coconut.typing.TypeVar("_coconut_typevar_D_5", infer_variance=True)  #94 (line in Coconut source)
if TYPE_CHECKING:  #79 (line in Coconut source)
    class _coconut_data_fields_Colonnade(_coconut.typing.Tuple['T.Tuple[OneColonnade[_coconut_typevar_A_1, _coconut_typevar_C_4], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_C_4]):  #79 (line in Coconut source)
        __match_args__ = ('getColonnade',)  #79 (line in Coconut source)
        def __new__(cls, getColonnade: 'T.Tuple[OneColonnade[_coconut_typevar_A_1, _coconut_typevar_C_4], ...]'):  #79 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #79 (line in Coconut source)
        @_coconut.property  #79 (line in Coconut source)
        def getColonnade(self) -> 'T.Tuple[OneColonnade[_coconut_typevar_A_1, _coconut_typevar_C_4], ...]':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    class _coconut_data_fields_Colonnade(_coconut.NamedTuple("Colonnade", [("getColonnade", 'T.Tuple[OneColonnade[_coconut_typevar_A_1, _coconut_typevar_C_4], ...]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_C_4]):  #79 (line in Coconut source)
        __slots__ = ()  #79 (line in Coconut source)
class Colonnade(_coconut_data_fields_Colonnade[_coconut_typevar_A_1, _coconut_typevar_C_4], _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_C_4]):  #79 (line in Coconut source)
    """
    newtype Colonnade h a c = Colonnade {getColonnade :: Vector (OneColonnade h a c)}
    -- the columns of a table whose rows are made from an a, and whose cells hold a c. It's a
    -- Monoid that puts columns next to each other, a Functor, and a Profunctor
    """  #84 (line in Coconut source)

    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('getColonnade',)  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        getColonnade: T.Tuple[OneColonnade[_coconut_typevar_A_1, _coconut_typevar_C_4], ...]  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getColonnade,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)

    def __mappend__(self, other: Colonnade[T.Any, T.Any]) -> Colonnade[_coconut_typevar_A_1, _coconut_typevar_C_4]:  #86 (line in Coconut source)
        return Colonnade((*self.getColonnade, *other.getColonnade))  #87 (line in Coconut source)


    @staticmethod  #89 (line in Coconut source)
    def __mempty__() -> Colonnade[T.Any, T.Any]:  #90 (line in Coconut source)
        return Colonnade(())  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_C_4], _coconut_typevar_D_4]) -> Colonnade[_coconut_typevar_A_1, _coconut_typevar_D_4]:  #92 (line in Coconut source)
        return _coconut_tail_call_of(self.__dimap__)(ident, func)  #92 (line in Coconut source)


    def __dimap__(self, f: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_A_1], g: _coconut.typing.Callable[[_coconut_typevar_C_4], _coconut_typevar_D_5]) -> Colonnade[_coconut_typevar_B_1, _coconut_typevar_D_5]:  #94 (line in Coconut source)
        return Colonnade(tuple((column.__dimap__(f, g) for column in self.getColonnade)))  #95 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getColonnade',))  #95 (line in Coconut source)

def _cells(colonnade: Colonnade[T.Any, T.Any], x: T.Any) -> T.List[T.Any]:  #98 (line in Coconut source)
    return [column.oneColonnadeEncode(x) for column in colonnade.getColonnade]  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cells)  #98 (line in Coconut source)


def _headers(colonnade: Colonnade[T.Any, T.Any]) -> T.List[T.Any]:  #102 (line in Coconut source)
    return [  #103 (line in Coconut source)
        h  #104 (line in Coconut source)
        for column in colonnade.getColonnade  #105 (line in Coconut source)
        for h in column.oneColonnadeHead.__toList__()]  #106 (line in Coconut source)


# Rows:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers)  #102 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_D_6 = _coconut.typing.TypeVar("_coconut_typevar_D_6", infer_variance=True)  #113 (line in Coconut source)

def row(func: _coconut.typing.Callable[[_coconut_typevar_C_5], _coconut_typevar_D_6], colonnade: Colonnade[_coconut_typevar_A_2, _coconut_typevar_C_5], x: _coconut_typevar_A_2) -> T.List[_coconut_typevar_D_6]:  #113 (line in Coconut source)
    """
    row :: (c1 -> c2) -> Colonnade f a c1 -> a -> Vector c2
    """  #116 (line in Coconut source)
    return list(map(func, _cells(colonnade, x)))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(row)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def rowMonadic(  #120 (line in Coconut source)
    colonnade: Colonnade[T.Any, T.Any],  #121 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #122 (line in Coconut source)
    x: T.Any  #123 (line in Coconut source)
    ) -> T.Any:  #124 (line in Coconut source)
    """
    rowMonadic :: (Monad m, Monoid b) => Colonnade f a c -> (c -> m b) -> a -> m b
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(mapM(func, _cells(colonnade, x)).__fmap__)(_coconut_partial(foldMap, ident))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowMonadic)  #120 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def rowMonadic_(  #131 (line in Coconut source)
    colonnade: Colonnade[T.Any, T.Any],  #132 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #133 (line in Coconut source)
    x: T.Any  #134 (line in Coconut source)
    ) -> T.Any:  #135 (line in Coconut source)
    """
    rowMonadic_ :: Monad m => Colonnade f a c -> (c -> m b) -> a -> m ()
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, _cells(colonnade, x))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowMonadic_)  #131 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def rowMonadicWith(  #142 (line in Coconut source)
    start: T.Any,  #143 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #144 (line in Coconut source)
    colonnade: Colonnade[T.Any, T.Any],  #145 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #146 (line in Coconut source)
    x: T.Any  #147 (line in Coconut source)
    ) -> T.Any:  #148 (line in Coconut source)
    """
    rowMonadicWith ::
        Monad m => b -> (b -> b -> b) -> Colonnade f a c -> (c -> m b) -> a -> m b
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(  #153 (line in Coconut source)
        lambda total, cell: func(cell).__fmap__(_coconut_partial(combine, total)),  #154 (line in Coconut source)
        start,  #155 (line in Coconut source)
        _cells(colonnade, x))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowMonadicWith)  #142 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def rowMonoidal(  #160 (line in Coconut source)
    colonnade: Colonnade[T.Any, T.Any],  #161 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #162 (line in Coconut source)
    x: T.Any  #163 (line in Coconut source)
    ) -> T.Any:  #164 (line in Coconut source)
    """
    rowMonoidal :: Monoid m => Colonnade h a c -> (c -> m) -> a -> m
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(func, _cells(colonnade, x))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowMonoidal)  #160 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def rowMonoidalHeader(  #171 (line in Coconut source)
    colonnade: Colonnade[T.Any, T.Any],  #172 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #173 (line in Coconut source)
    x: T.Any  #174 (line in Coconut source)
    ) -> T.Any:  #175 (line in Coconut source)
    """
    rowMonoidalHeader :: Monoid m => Colonnade h a c -> (h c -> c -> m) -> a -> m
    -- also with each cell's header
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(  #180 (line in Coconut source)
        lambda column: func(column.oneColonnadeHead, column.oneColonnadeEncode(x)),  #181 (line in Coconut source)
        colonnade.getColonnade)  #182 (line in Coconut source)


# Headers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowMonoidalHeader)  #171 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #189 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #189 (line in Coconut source)
_coconut_typevar_D_7 = _coconut.typing.TypeVar("_coconut_typevar_D_7", infer_variance=True)  #189 (line in Coconut source)

def header(func: _coconut.typing.Callable[[_coconut_typevar_C_6], _coconut_typevar_D_7], colonnade: Colonnade[_coconut_typevar_A_3, _coconut_typevar_C_6]) -> T.List[_coconut_typevar_D_7]:  #189 (line in Coconut source)
    """
    header :: (c1 -> c2) -> Colonnade Headed a c1 -> Vector c2
    """  #192 (line in Coconut source)
    return (  #193 (line in Coconut source)
        (list)(  #197 (line in Coconut source)
        (map)(func,  #196 (line in Coconut source)
        (_headers)(colonnade))))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #189 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def headerMonadic(colonnade: Colonnade[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #201 (line in Coconut source)
    """
    headerMonadic :: (Monad m, Monoid b) => Colonnade Headed a c -> (c -> m b) -> m b
    -- (this is headerMonadicGeneral too, which works for Headless columns: their header is mempty)
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(mapM(func, _headers(colonnade)).__fmap__)(_coconut_partial(foldMap, ident))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerMonadic)  #201 (line in Coconut source)


headerMonadicGeneral = headerMonadic  #209 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def headerMonadic_(colonnade: Colonnade[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #212 (line in Coconut source)
    """
    headerMonadic_ :: Monad m => Colonnade Headed a c -> (c -> m b) -> m ()
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, _headers(colonnade))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerMonadic_)  #212 (line in Coconut source)


headerMonadicGeneral_ = headerMonadic_  #219 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def headerMonoidalGeneral(  #222 (line in Coconut source)
    colonnade: Colonnade[T.Any, T.Any],  #223 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #224 (line in Coconut source)
    ) -> T.Any:  #225 (line in Coconut source)
    """
    headerMonoidalGeneral :: (Monoid m, Foldable h) => Colonnade h a c -> (c -> m) -> m
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(func, _headers(colonnade))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerMonoidalGeneral)  #222 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def headerMonoidalFull(  #232 (line in Coconut source)
    colonnade: Colonnade[T.Any, T.Any],  #233 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #234 (line in Coconut source)
    ) -> T.Any:  #235 (line in Coconut source)
    """
    headerMonoidalFull :: Monoid m => Colonnade h a c -> (h c -> m) -> m
    -- from the whole headers: a Headed, Headless, or Sized
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.oneColonnadeHead) if TYPE_CHECKING else _coconut.operator.attrgetter("oneColonnadeHead")), (func, 0, False)), colonnade.getColonnade)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerMonoidalFull)  #232 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def bothMonadic_(  #243 (line in Coconut source)
    colonnade: Colonnade[T.Any, T.Any],  #244 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #245 (line in Coconut source)
    x: T.Any  #246 (line in Coconut source)
    ) -> T.Any:  #247 (line in Coconut source)
    """
    bothMonadic_ :: Monad m => Colonnade Headed a c -> (c -> c -> m b) -> a -> m ()
    -- from each header and its cell
    """  #251 (line in Coconut source)
    if TYPE_CHECKING:  #252 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(over, cell)) for [over, cell] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #253 (line in Coconut source)
    else:  #252 (line in Coconut source)
        @_coconut_tco  #252 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #252 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_match_set_name_over = _coconut.unmatched  #252 (line in Coconut source)
                _coconut_match_set_name_cell = _coconut.unmatched  #252 (line in Coconut source)
                over = _coconut.unmatched  #253 (line in Coconut source)
                cell = _coconut.unmatched  #253 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #253 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #252 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((over, cell))', _coconut_match_args, _coconut_match_kwargs)  #252 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #252 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #252 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((over, cell))', _coconut_match_args, _coconut_match_kwargs)  #252 (line in Coconut source)
            _coconut_match_set_name_over = _coconut_match_temp_2[0]  #252 (line in Coconut source)
            _coconut_match_set_name_cell = _coconut_match_temp_2[1]  #252 (line in Coconut source)
            if _coconut_match_kwargs:  #252 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((over, cell))', _coconut_match_args, _coconut_match_kwargs)  #252 (line in Coconut source)
            over = _coconut_match_set_name_over  #252 (line in Coconut source)
            cell = _coconut_match_set_name_cell  #252 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #252 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((over, cell))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #252 (line in Coconut source)
            return _coconut_tail_call_of(func)(over, cell)  #253 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)(  #252 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(func(over, cell)) for [over, cell] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #253 (line in Coconut source)
        zip(_headers(colonnade), _cells(colonnade, x)))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bothMonadic_)  #243 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #258 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #258 (line in Coconut source)

def sizeColumns(  #258 (line in Coconut source)
    toSize: _coconut.typing.Callable[[_coconut_typevar_C_7], int],  #259 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_A_4],  #260 (line in Coconut source)
    colonnade: Colonnade[_coconut_typevar_A_4, _coconut_typevar_C_7]  #261 (line in Coconut source)
    ) -> Colonnade[_coconut_typevar_A_4, _coconut_typevar_C_7]:  #262 (line in Coconut source)
    """
    sizeColumns ::
        (Foldable f, Foldable h) =>
            (c -> Int) -> f a -> Colonnade h a c -> Colonnade (Sized (Maybe Int) h) a c
    -- with headers that know the size of the greatest cell of their column (or of the header)
    """  #268 (line in Coconut source)
    rows = [row(toSize, colonnade, x) for x in xs]  #269 (line in Coconut source)
    sizes = [  #270 (line in Coconut source)
        max(0, *map(toSize, column.oneColonnadeHead.__toList__()), *map(_coconut.operator.itemgetter((i)), rows))  #271 (line in Coconut source)
        for i, column in enumerate(colonnade.getColonnade)]  #272 (line in Coconut source)
    return Colonnade(tuple(  #274 (line in Coconut source)
        (column._replace(  #275 (line in Coconut source)
            oneColonnadeHead=Sized(Just(size), T.cast(T.Any, column.oneColonnadeHead)))  #276 (line in Coconut source)
        for column, size in zip(colonnade.getColonnade, sizes))))  #278 (line in Coconut source)


# Headers over several columns:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizeColumns)  #258 (line in Coconut source)


_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #285 (line in Coconut source)
if TYPE_CHECKING:  #285 (line in Coconut source)
    class _coconut_data_fields_OneCornice(_coconut.typing.Tuple['_coconut_typevar_C_8', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_8]):  #285 (line in Coconut source)
        __match_args__ = ('oneCorniceHead', 'oneCorniceBody')  #285 (line in Coconut source)
        def __new__(cls, oneCorniceHead: '_coconut_typevar_C_8', oneCorniceBody: 'T.Any'):  #285 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #285 (line in Coconut source)
        @_coconut.property  #285 (line in Coconut source)
        def oneCorniceHead(self) -> '_coconut_typevar_C_8':  #285 (line in Coconut source)
            raise _coconut.NotImplementedError()  #285 (line in Coconut source)
        @_coconut.property  #285 (line in Coconut source)
        def oneCorniceBody(self) -> 'T.Any':  #285 (line in Coconut source)
            raise _coconut.NotImplementedError()  #285 (line in Coconut source)
else:  #285 (line in Coconut source)
    class _coconut_data_fields_OneCornice(_coconut.NamedTuple("OneCornice", [("oneCorniceHead", '_coconut_typevar_C_8'), ("oneCorniceBody", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_C_8]):  #285 (line in Coconut source)
        __slots__ = ()  #285 (line in Coconut source)
class OneCornice(_coconut_data_fields_OneCornice[_coconut_typevar_C_8], _coconut.typing.Generic[_coconut_typevar_C_8]):  #285 (line in Coconut source)
    """
    data OneCornice k p a c = OneCornice {oneCorniceHead :: c, oneCorniceBody :: k p a c}
    -- a header over a Cornice, or over an AnnotatedCornice
    """  #289 (line in Coconut source)


    __slots__ = ()  #285 (line in Coconut source)
    _coconut_is_data = True  #285 (line in Coconut source)
    __match_args__ = ('oneCorniceHead', 'oneCorniceBody')  #285 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #285 (line in Coconut source)
    def __eq__(self, other):  #285 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #285 (line in Coconut source)
    def __hash__(self):  #285 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #285 (line in Coconut source)
    if not TYPE_CHECKING:  #285 (line in Coconut source)
        oneCorniceHead: _coconut_typevar_C_8  #285 (line in Coconut source)
        oneCorniceBody: T.Any  #285 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #285 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #285 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #285 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #285 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #285 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #285 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (oneCorniceHead, oneCorniceBody,) = _coconut.data_field_getters(2)  #285 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #285 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('oneCorniceHead', 'oneCorniceBody'))  #285 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #292 (line in Coconut source)
_coconut_typevar_C_9 = _coconut.typing.TypeVar("_coconut_typevar_C_9", infer_variance=True)  #292 (line in Coconut source)
_coconut_typevar_D_8 = _coconut.typing.TypeVar("_coconut_typevar_D_8", infer_variance=True)  #317 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #321 (line in Coconut source)
_coconut_typevar_D_9 = _coconut.typing.TypeVar("_coconut_typevar_D_9", infer_variance=True)  #321 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Cornice: 'Cornice[_coconut.typing.Any, _coconut.typing.Any]'  #292 (line in Coconut source)
class _coconut_union_Cornice(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_5, _coconut_typevar_C_9]):  #292 (line in Coconut source)
    """
    data Cornice h p a c where
        CorniceBase :: Colonnade h a c -> Cornice h Base a c
        CorniceCap :: Vector (OneCornice (Cornice h) p a c) -> Cornice h (Cap p) a c
    -- columns with headers over groups of them. Each column has the same number of headers,
    -- which its type says in Haskell, and which is checked here when two are put together
    """  #299 (line in Coconut source)
    __slots__ = ()  #292 (line in Coconut source)
    if TYPE_CHECKING:  #292 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Cornice[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #292 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Cornice[_coconut.typing.Any, _coconut.typing.Any]]]'  #292 (line in Coconut source)
    else:  #292 (line in Coconut source)
        _coconut_union_variants = ('CorniceBase', 'CorniceCap')  #292 (line in Coconut source)

    if TYPE_CHECKING:  #304 (line in Coconut source)
        @_coconut_tco  #304 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[CorniceBase[_coconut_typevar_A_5, _coconut_typevar_C_9], CorniceCap[_coconut_typevar_A_5, _coconut_typevar_C_9]], other: Cornice[_coconut_typevar_A_5, _coconut_typevar_C_9]) -> Cornice[_coconut_typevar_A_5, _coconut_typevar_C_9]:  # pyright: ignore[reportGeneralTypeIssues]  #304 (line in Coconut source)

            if _coconut.isinstance(self, CorniceBase) and _coconut.isinstance(self.getCorniceBase, Colonnade) and _coconut.isinstance(self.getCorniceBase.getColonnade, _coconut.abc.Sequence) and not _coconut.isinstance(self.getCorniceBase.getColonnade, (_coconut.str, _coconut.bytes)) and _coconut.len(self.getCorniceBase.getColonnade) == 0 and _coconut.bool():  #306 (line in Coconut source)
                return other  #306 (line in Coconut source)
            if _coconut.isinstance(self, CorniceCap) and _coconut.isinstance(self.getCorniceCap, _coconut.abc.Sequence) and not _coconut.isinstance(self.getCorniceCap, (_coconut.str, _coconut.bytes)) and _coconut.len(self.getCorniceCap) == 0 and _coconut.bool():  #307 (line in Coconut source)
                return other  #307 (line in Coconut source)
            if _coconut.isinstance(other, CorniceBase) and _coconut.isinstance(other.getCorniceBase, Colonnade) and _coconut.isinstance(other.getCorniceBase.getColonnade, _coconut.abc.Sequence) and not _coconut.isinstance(other.getCorniceBase.getColonnade, (_coconut.str, _coconut.bytes)) and _coconut.len(other.getCorniceBase.getColonnade) == 0 and _coconut.bool():  #308 (line in Coconut source)
                _coconut_case_x_0 = self  #308 (line in Coconut source)
                return _coconut_case_x_0  #308 (line in Coconut source)
            if _coconut.isinstance(other, CorniceCap) and _coconut.isinstance(other.getCorniceCap, _coconut.abc.Sequence) and not _coconut.isinstance(other.getCorniceCap, (_coconut.str, _coconut.bytes)) and _coconut.len(other.getCorniceCap) == 0 and _coconut.bool():  #309 (line in Coconut source)
                _coconut_case_x_1 = self  #309 (line in Coconut source)
                return _coconut_case_x_1  #309 (line in Coconut source)
            _coconut_case_x_2 = self  #310 (line in Coconut source)
            y = other  #310 (line in Coconut source)
            return _joined(_coconut_case_x_2, y) if _depth(_coconut_case_x_2) == _depth(y) else error(  #310 (line in Coconut source)
                "Cornice: the columns have different numbers of headers")  #311 (line in Coconut source)

    else:  #304 (line in Coconut source)
        @_coconut_tco  #304 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'Cornice[_coconut_typevar_A_5, _coconut_typevar_C_9]', "return": 'Cornice[_coconut_typevar_A_5, _coconut_typevar_C_9]'}, classdict=_coconut.locals())  #304 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #304 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #304 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #304 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #304 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #304 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #304 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #304 (line in Coconut source)
            if not _coconut_match_check_1:  #306 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #306 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #306 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #306 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, CorniceBase):  #306 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is CorniceBase and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, CorniceBase, 'CorniceBase', 1)  #306 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_4  #306 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #306 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #306 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, Colonnade):  #306 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Colonnade and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Colonnade, 'Colonnade', 1)  #306 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #306 (line in Coconut source)
                                    _coconut_match_temp_8 = _coconut_match_temp_7[0]  #306 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 0):  #306 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                                            _coconut_match_check_1 = True  #306 (line in Coconut source)
                if _coconut_match_check_1:  #306 (line in Coconut source)
                    other = _coconut_match_set_name_other  #306 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #306 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(CorniceBase(Colonnade(())), other)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #306 (line in Coconut source)

                    return other  #306 (line in Coconut source)

            if not _coconut_match_check_1:  #307 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #307 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #307 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #307 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, CorniceCap):  #307 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is CorniceCap and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, CorniceCap, 'CorniceCap', 1)  #307 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_10  #307 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #307 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11[0]  #307 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 0):  #307 (line in Coconut source)
                                if not _coconut_match_kwargs:  #307 (line in Coconut source)
                                    _coconut_match_check_1 = True  #307 (line in Coconut source)
                if _coconut_match_check_1:  #307 (line in Coconut source)
                    other = _coconut_match_set_name_other  #307 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #307 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(CorniceCap(()), other)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #307 (line in Coconut source)

                    return other  #307 (line in Coconut source)

            if not _coconut_match_check_1:  #308 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #308 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #308 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #308 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #308 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, CorniceBase):  #308 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is CorniceBase and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, CorniceBase, 'CorniceBase', 1)  #308 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #308 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[0]  #308 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_15, Colonnade):  #308 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Colonnade and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, Colonnade, 'Colonnade', 1)  #308 (line in Coconut source)
                                if _coconut_match_temp_16 is not None:  #308 (line in Coconut source)
                                    _coconut_match_temp_17 = _coconut_match_temp_16[0]  #308 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 0):  #308 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                                            _coconut_match_check_1 = True  #308 (line in Coconut source)
                if _coconut_match_check_1:  #308 (line in Coconut source)
                    x = _coconut_match_set_name_x  #308 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #308 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, CorniceBase(Colonnade(())))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)

                    return x  #308 (line in Coconut source)

            if not _coconut_match_check_1:  #309 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #309 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #309 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #309 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #309 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, CorniceCap):  #309 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is CorniceCap and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, CorniceCap, 'CorniceCap', 1)  #309 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #309 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #309 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 0):  #309 (line in Coconut source)
                                if not _coconut_match_kwargs:  #309 (line in Coconut source)
                                    _coconut_match_check_1 = True  #309 (line in Coconut source)
                if _coconut_match_check_1:  #309 (line in Coconut source)
                    x = _coconut_match_set_name_x  #309 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #309 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, CorniceCap(()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #309 (line in Coconut source)

                    return x  #309 (line in Coconut source)

            if not _coconut_match_check_1:  #310 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #310 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #310 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #310 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21  #310 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_22  #310 (line in Coconut source)
                    if not _coconut_match_kwargs:  #310 (line in Coconut source)
                        _coconut_match_check_1 = True  #310 (line in Coconut source)
                if _coconut_match_check_1:  #310 (line in Coconut source)
                    x = _coconut_match_set_name_x  #310 (line in Coconut source)
                    y = _coconut_match_set_name_y  #310 (line in Coconut source)

                    if _depth(x) == _depth(y):  #310 (line in Coconut source)
                        return _coconut_tail_call_of(_joined)(x, y)  #310 (line in Coconut source)
                    return _coconut_tail_call_of(error)(  #310 (line in Coconut source)
                        "Cornice: the columns have different numbers of headers")  #311 (line in Coconut source)


            if _coconut_match_check_1 is False:  #304 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)




    @staticmethod  #314 (line in Coconut source)
    def __mempty__() -> Cornice[T.Any, T.Any]:  #315 (line in Coconut source)
        return CorniceCap(())  #315 (line in Coconut source)


    @_coconut_tco  #317 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[CorniceBase[_coconut_typevar_A_5, _coconut_typevar_C_9], CorniceCap[_coconut_typevar_A_5, _coconut_typevar_C_9]], func: _coconut.typing.Callable[[_coconut_typevar_C_9], _coconut_typevar_D_8]) -> Cornice[_coconut_typevar_A_5, _coconut_typevar_D_8]:  # pyright: ignore[reportGeneralTypeIssues]  #317 (line in Coconut source)
        return _coconut_tail_call_of(self.__dimap__)(  #317 (line in Coconut source)
            ident, func)  #318 (line in Coconut source)


    def __dimap__(self: _coconut.typing.Union[CorniceBase[_coconut_typevar_A_5, _coconut_typevar_C_9], CorniceCap[_coconut_typevar_A_5, _coconut_typevar_C_9]], f: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_A_5], g: _coconut.typing.Callable[[_coconut_typevar_C_9], _coconut_typevar_D_9]) -> Cornice[_coconut_typevar_B_2, _coconut_typevar_D_9]:  # pyright: ignore[reportGeneralTypeIssues]  #321 (line in Coconut source)
        _coconut_case_match_to_0 = self  #321 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #322 (line in Coconut source)
        if TYPE_CHECKING:  #322 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #322 (line in Coconut source)
            _coconut_match_set_name_colonnade = _coconut.unmatched  #322 (line in Coconut source)
            colonnade = _coconut.unmatched  #322 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, CorniceBase):  #322 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is CorniceBase and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, CorniceBase, 'CorniceBase', 1)  #322 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #322 (line in Coconut source)
                _coconut_match_set_name_colonnade = _coconut_match_temp_23[0]  #322 (line in Coconut source)
                _coconut_case_match_check_0 = True  #322 (line in Coconut source)
        if _coconut_case_match_check_0:  #322 (line in Coconut source)
            colonnade = _coconut_match_set_name_colonnade  #322 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #322 (line in Coconut source)
            return CorniceBase(colonnade.__dimap__(f, g))  #322 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #323 (line in Coconut source)
            if TYPE_CHECKING:  #323 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #323 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut.unmatched  #323 (line in Coconut source)
                parts = _coconut.unmatched  #323 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, CorniceCap):  #323 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is CorniceCap and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, CorniceCap, 'CorniceCap', 1)  #323 (line in Coconut source)
                if _coconut_match_temp_24 is not None:  #323 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_24[0]  #323 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #323 (line in Coconut source)
            if _coconut_case_match_check_0:  #323 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #323 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #323 (line in Coconut source)
                return CorniceCap(tuple(  #323 (line in Coconut source)
                    (OneCornice(g(part.oneCorniceHead), part.oneCorniceBody.__dimap__(f, g))  #324 (line in Coconut source)
                    for part in parts)))  #325 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #321 (line in Coconut source)
            if TYPE_CHECKING:  #321 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, CorniceBase) or _coconut.isinstance(_coconut_case_match_to_0, CorniceCap):  #321 (line in Coconut source)
                    _coconut.match_already_handled()  #321 (line in Coconut source)
                else:  #321 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #321 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #321 (line in Coconut source)

        raise _coconut_MatchError('def __dimap__[B, D](self, f: B -> A, g: C -> D) -> Cornice[B, D] = match self:', _coconut_case_match_to_0)  #321 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #292 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Cornice = _coconut.class_named(_coconut_py_str('Cornice'))(_coconut_union_Cornice)  #292 (line in Coconut source)
if TYPE_CHECKING:  #300 (line in Coconut source)
    class _coconut_data_fields_CorniceBase(_coconut.typing.Tuple['Colonnade[_coconut_typevar_A_5, _coconut_typevar_C_9]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5, _coconut_typevar_C_9]):  #300 (line in Coconut source)
        __match_args__ = ('getCorniceBase',)  #300 (line in Coconut source)
        def __new__(cls, getCorniceBase: 'Colonnade[_coconut_typevar_A_5, _coconut_typevar_C_9]'):  #300 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #300 (line in Coconut source)
        @_coconut.property  #300 (line in Coconut source)
        def getCorniceBase(self) -> 'Colonnade[_coconut_typevar_A_5, _coconut_typevar_C_9]':  #300 (line in Coconut source)
            raise _coconut.NotImplementedError()  #300 (line in Coconut source)
else:  #300 (line in Coconut source)
    class _coconut_data_fields_CorniceBase(_coconut.NamedTuple("CorniceBase", [("getCorniceBase", 'Colonnade[_coconut_typevar_A_5, _coconut_typevar_C_9]')]), _coconut.typing.Generic[_coconut_typevar_A_5, _coconut_typevar_C_9]):  #300 (line in Coconut source)
        __slots__ = ()  #300 (line in Coconut source)
class CorniceBase(_coconut_union_Cornice[_coconut_typevar_A_5, _coconut_typevar_C_9], _coconut_data_fields_CorniceBase[_coconut_typevar_A_5, _coconut_typevar_C_9], _coconut.union_variant):  #300 (line in Coconut source)
    __slots__ = ()  #300 (line in Coconut source)
    _coconut_is_data = True  #300 (line in Coconut source)
    __match_args__ = ('getCorniceBase',)  #300 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #300 (line in Coconut source)
    def __eq__(self, other):  #300 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #300 (line in Coconut source)
    def __hash__(self):  #300 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #300 (line in Coconut source)
    if not TYPE_CHECKING:  #300 (line in Coconut source)
        getCorniceBase: Colonnade[_coconut_typevar_A_5, _coconut_typevar_C_9]  #300 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #300 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #300 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #300 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #300 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #300 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #300 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getCorniceBase,) = _coconut.data_field_getters(1)  #300 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #300 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getCorniceBase',))  #300 (line in Coconut source)
if TYPE_CHECKING:  #301 (line in Coconut source)
    class _coconut_data_fields_CorniceCap(_coconut.typing.Tuple['T.Tuple[OneCornice[_coconut_typevar_C_9], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5, _coconut_typevar_C_9]):  #301 (line in Coconut source)
        __match_args__ = ('getCorniceCap',)  #301 (line in Coconut source)
        def __new__(cls, getCorniceCap: 'T.Tuple[OneCornice[_coconut_typevar_C_9], ...]') -> 'CorniceCap[_coconut.typing.Any, _coconut_typevar_C_9]':  #301 (line in Coconut source)
            raise _coconut.NotImplementedError()  #301 (line in Coconut source)
        @_coconut.property  #301 (line in Coconut source)
        def getCorniceCap(self) -> 'T.Tuple[OneCornice[_coconut_typevar_C_9], ...]':  #301 (line in Coconut source)
            raise _coconut.NotImplementedError()  #301 (line in Coconut source)
else:  #301 (line in Coconut source)
    class _coconut_data_fields_CorniceCap(_coconut.NamedTuple("CorniceCap", [("getCorniceCap", 'T.Tuple[OneCornice[_coconut_typevar_C_9], ...]')]), _coconut.typing.Generic[_coconut_typevar_A_5, _coconut_typevar_C_9]):  #301 (line in Coconut source)
        __slots__ = ()  #301 (line in Coconut source)
class CorniceCap(_coconut_union_Cornice[_coconut_typevar_A_5, _coconut_typevar_C_9], _coconut_data_fields_CorniceCap[_coconut_typevar_A_5, _coconut_typevar_C_9], _coconut.union_variant):  #301 (line in Coconut source)
    __slots__ = ()  #301 (line in Coconut source)
    _coconut_is_data = True  #301 (line in Coconut source)
    __match_args__ = ('getCorniceCap',)  #301 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #301 (line in Coconut source)
    def __eq__(self, other):  #301 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #301 (line in Coconut source)
    def __hash__(self):  #301 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #301 (line in Coconut source)
    if not TYPE_CHECKING:  #301 (line in Coconut source)
        getCorniceCap: T.Tuple[OneCornice[_coconut_typevar_C_9], ...]  #301 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #301 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #301 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #301 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #301 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #301 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #301 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getCorniceCap,) = _coconut.data_field_getters(1)  #301 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #301 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getCorniceCap',))  #301 (line in Coconut source)

if TYPE_CHECKING:  #292 (line in Coconut source)
    Cornice: _coconut.typing.TypeAlias = _coconut.typing.Union[CorniceBase[_coconut_typevar_A_5, _coconut_typevar_C_9], CorniceCap[_coconut_typevar_A_5, _coconut_typevar_C_9]]  #292 (line in Coconut source)
else:  #292 (line in Coconut source)
    _coconut_union_Cornice.__union_variants__ = (CorniceBase, CorniceCap)  #292 (line in Coconut source)
    _coconut_union_Cornice.__union__ = _coconut_union_Cornice  #292 (line in Coconut source)
    Cornice = _coconut_union_Cornice  #292 (line in Coconut source)

if TYPE_CHECKING:  #329 (line in Coconut source)
    def _joined(x: Cornice[T.Any, T.Any], y: Cornice[T.Any, T.Any]) -> Cornice[T.Any, T.Any]:  #329 (line in Coconut source)

        _coconut_case_item_0 = x  #331 (line in Coconut source)
        _coconut_case_item_1 = y  #331 (line in Coconut source)
        if _coconut.bool():  #331 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, CorniceBase)  #331 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, CorniceBase)  #331 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_item_0.getCorniceBase  #331 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_1.getCorniceBase  #331 (line in Coconut source)
            return CorniceBase(_coconut_case_x_3.__mappend__(_coconut_case_y_0))  #331 (line in Coconut source)
        _coconut_case_item_2 = x  #332 (line in Coconut source)
        _coconut_case_item_3 = y  #332 (line in Coconut source)
        if _coconut.bool():  #332 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, CorniceCap)  #332 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, CorniceCap)  #332 (line in Coconut source)
            xs = _coconut_case_item_2.getCorniceCap  #332 (line in Coconut source)
            ys = _coconut_case_item_3.getCorniceCap  #332 (line in Coconut source)
            return CorniceCap((*xs, *ys))  #332 (line in Coconut source)
        return x  #333 (line in Coconut source)


else:  #329 (line in Coconut source)
    @_coconut_match_params('2 x, y', {"x": 'Cornice[T.Any, T.Any]', "y": 'Cornice[T.Any, T.Any]', "return": 'Cornice[T.Any, T.Any]'})  #329 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #329 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #329 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #329 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #329 (line in Coconut source)
        if not _coconut_match_check_2:  #331 (line in Coconut source)
            if _coconut_match_args_len == 2:  #331 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #331 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #331 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_25, CorniceBase)) and (_coconut.isinstance(_coconut_match_temp_26, CorniceBase)):  #331 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is CorniceBase and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, CorniceBase, 'CorniceBase', 1)  #331 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is CorniceBase and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, CorniceBase, 'CorniceBase', 1)  #331 (line in Coconut source)
                    if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_28 is not None):  #331 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #331 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_28[0]  #331 (line in Coconut source)
                        if not _coconut_match_kwargs:  #331 (line in Coconut source)
                            _coconut_match_check_2 = True  #331 (line in Coconut source)
            if _coconut_match_check_2:  #331 (line in Coconut source)
                x = _coconut_match_set_name_x  #331 (line in Coconut source)
                y = _coconut_match_set_name_y  #331 (line in Coconut source)

                return CorniceBase(x.__mappend__(y))  #331 (line in Coconut source)

        if not _coconut_match_check_2:  #332 (line in Coconut source)
            if _coconut_match_args_len == 2:  #332 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #332 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #332 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_29, CorniceCap)) and (_coconut.isinstance(_coconut_match_temp_30, CorniceCap)):  #332 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is CorniceCap and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, CorniceCap, 'CorniceCap', 1)  #332 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is CorniceCap and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, CorniceCap, 'CorniceCap', 1)  #332 (line in Coconut source)
                    if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_32 is not None):  #332 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_31[0]  #332 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_32[0]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_2 = True  #332 (line in Coconut source)
            if _coconut_match_check_2:  #332 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #332 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #332 (line in Coconut source)

                return CorniceCap((*xs, *ys))  #332 (line in Coconut source)

        if not _coconut_match_check_2:  #333 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #333 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_2 = True  #333 (line in Coconut source)
            if _coconut_match_check_2:  #333 (line in Coconut source)
                x = _coconut_match_set_name_x  #333 (line in Coconut source)

                return x  #333 (line in Coconut source)



        if _coconut_match_check_2 is False:  #329 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined', _coconut_match_args, _coconut_match_kwargs)  #329 (line in Coconut source)




def _depth(cornice: Cornice[T.Any, T.Any]) -> int:  #336 (line in Coconut source)
    _coconut_case_match_to_1 = cornice  #336 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #337 (line in Coconut source)
    if TYPE_CHECKING:  #337 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #337 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, CorniceBase):  #337 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is CorniceBase and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, CorniceBase, 'CorniceBase', 1)  #337 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #337 (line in Coconut source)
            _coconut_case_match_check_1 = True  #337 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #337 (line in Coconut source)
        return 0  #337 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #338 (line in Coconut source)
        if not TYPE_CHECKING:  #338 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, CorniceCap)  #338 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #338 (line in Coconut source)
            if TYPE_CHECKING:  #338 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #338 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, CorniceCap)):  #338 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is CorniceCap and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, CorniceCap, 'CorniceCap', 1)  #338 (line in Coconut source)
                if _coconut_match_temp_34 is not None:  #338 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34[0]  #338 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 0):  #338 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #338 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #338 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case CorniceCap(())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #338 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #338 (line in Coconut source)
            return 1  #338 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #339 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #339 (line in Coconut source)
            if TYPE_CHECKING:  #339 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #339 (line in Coconut source)
                _coconut_match_set_name_part = _coconut.unmatched  #339 (line in Coconut source)
                part = _coconut.unmatched  #339 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, CorniceCap)):  #339 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is CorniceCap and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, CorniceCap, 'CorniceCap', 1)  #339 (line in Coconut source)
                if _coconut_match_temp_36 is not None:  #339 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36[0]  #339 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) >= 1):  #339 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_37[0]  #339 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #339 (line in Coconut source)
            if _coconut_case_match_check_1:  #339 (line in Coconut source)
                part = _coconut_match_set_name_part  #339 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #339 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case CorniceCap((part,) + _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #339 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #339 (line in Coconut source)
            return 1 + _depth(part.oneCorniceBody)  #339 (line in Coconut source)


    raise _coconut_MatchError('def _depth(cornice: Cornice[T.Any, T.Any]) -> int = match cornice:', _coconut_case_match_to_1)  #336 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_depth)  #336 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #342 (line in Coconut source)
_coconut_typevar_C_10 = _coconut.typing.TypeVar("_coconut_typevar_C_10", infer_variance=True)  #342 (line in Coconut source)
class _coconut_union_AnnotatedCornice(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_6, _coconut_typevar_C_10]):  #342 (line in Coconut source)
    """
    data AnnotatedCornice sz h p a c where
        AnnotatedCorniceBase :: sz -> Colonnade (Sized sz h) a c -> AnnotatedCornice sz h Base a c
        AnnotatedCorniceCap ::
            sz -> Vector (OneCornice (AnnotatedCornice sz h) p a c)
                -> AnnotatedCornice sz h (Cap p) a c
    -- a Cornice that knows the size of each of its parts
    """  #350 (line in Coconut source)
    __slots__ = ()  #342 (line in Coconut source)
    if TYPE_CHECKING:  #342 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_AnnotatedCornice[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #342 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnnotatedCornice[_coconut.typing.Any, _coconut.typing.Any]]]'  #342 (line in Coconut source)
    else:  #342 (line in Coconut source)
        _coconut_union_variants = ('AnnotatedCorniceBase', 'AnnotatedCorniceCap')  #342 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnnotatedCornice = _coconut.class_named(_coconut_py_str('AnnotatedCornice'))(_coconut_union_AnnotatedCornice)  #342 (line in Coconut source)
if TYPE_CHECKING:  #351 (line in Coconut source)
    class _coconut_data_fields_AnnotatedCorniceBase(_coconut.typing.Tuple['T.Any', 'Colonnade[_coconut_typevar_A_6, _coconut_typevar_C_10]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6, _coconut_typevar_C_10]):  #351 (line in Coconut source)
        __match_args__ = ('annotatedSize', 'columns')  #351 (line in Coconut source)
        def __new__(cls, annotatedSize: 'T.Any', columns: 'Colonnade[_coconut_typevar_A_6, _coconut_typevar_C_10]'):  #351 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #351 (line in Coconut source)
        @_coconut.property  #351 (line in Coconut source)
        def annotatedSize(self) -> 'T.Any':  #351 (line in Coconut source)
            raise _coconut.NotImplementedError()  #351 (line in Coconut source)
        @_coconut.property  #351 (line in Coconut source)
        def columns(self) -> 'Colonnade[_coconut_typevar_A_6, _coconut_typevar_C_10]':  #351 (line in Coconut source)
            raise _coconut.NotImplementedError()  #351 (line in Coconut source)
else:  #351 (line in Coconut source)
    class _coconut_data_fields_AnnotatedCorniceBase(_coconut.NamedTuple("AnnotatedCorniceBase", [("annotatedSize", 'T.Any'), ("columns", 'Colonnade[_coconut_typevar_A_6, _coconut_typevar_C_10]')]), _coconut.typing.Generic[_coconut_typevar_A_6, _coconut_typevar_C_10]):  #351 (line in Coconut source)
        __slots__ = ()  #351 (line in Coconut source)
class AnnotatedCorniceBase(_coconut_union_AnnotatedCornice[_coconut_typevar_A_6, _coconut_typevar_C_10], _coconut_data_fields_AnnotatedCorniceBase[_coconut_typevar_A_6, _coconut_typevar_C_10], _coconut.union_variant):  #351 (line in Coconut source)
    __slots__ = ()  #351 (line in Coconut source)
    _coconut_is_data = True  #351 (line in Coconut source)
    __match_args__ = ('annotatedSize', 'columns')  #351 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #351 (line in Coconut source)
    def __eq__(self, other):  #351 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #351 (line in Coconut source)
    def __hash__(self):  #351 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #351 (line in Coconut source)
    if not TYPE_CHECKING:  #351 (line in Coconut source)
        annotatedSize: T.Any  #351 (line in Coconut source)
        columns: Colonnade[_coconut_typevar_A_6, _coconut_typevar_C_10]  #351 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #351 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #351 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #351 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #351 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #351 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #351 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (annotatedSize, columns,) = _coconut.data_field_getters(2)  #351 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #351 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('annotatedSize', 'columns'))  #351 (line in Coconut source)
if TYPE_CHECKING:  #352 (line in Coconut source)
    class _coconut_data_fields_AnnotatedCorniceCap(_coconut.typing.Tuple['T.Any', 'T.Tuple[OneCornice[_coconut_typevar_C_10], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6, _coconut_typevar_C_10]):  #352 (line in Coconut source)
        __match_args__ = ('annotatedSize', 'parts')  #352 (line in Coconut source)
        def __new__(cls, annotatedSize: 'T.Any', parts: 'T.Tuple[OneCornice[_coconut_typevar_C_10], ...]') -> 'AnnotatedCorniceCap[_coconut.typing.Any, _coconut_typevar_C_10]':  #352 (line in Coconut source)
            raise _coconut.NotImplementedError()  #352 (line in Coconut source)
        @_coconut.property  #352 (line in Coconut source)
        def annotatedSize(self) -> 'T.Any':  #352 (line in Coconut source)
            raise _coconut.NotImplementedError()  #352 (line in Coconut source)
        @_coconut.property  #352 (line in Coconut source)
        def parts(self) -> 'T.Tuple[OneCornice[_coconut_typevar_C_10], ...]':  #352 (line in Coconut source)
            raise _coconut.NotImplementedError()  #352 (line in Coconut source)
else:  #352 (line in Coconut source)
    class _coconut_data_fields_AnnotatedCorniceCap(_coconut.NamedTuple("AnnotatedCorniceCap", [("annotatedSize", 'T.Any'), ("parts", 'T.Tuple[OneCornice[_coconut_typevar_C_10], ...]')]), _coconut.typing.Generic[_coconut_typevar_A_6, _coconut_typevar_C_10]):  #352 (line in Coconut source)
        __slots__ = ()  #352 (line in Coconut source)
class AnnotatedCorniceCap(_coconut_union_AnnotatedCornice[_coconut_typevar_A_6, _coconut_typevar_C_10], _coconut_data_fields_AnnotatedCorniceCap[_coconut_typevar_A_6, _coconut_typevar_C_10], _coconut.union_variant):  #352 (line in Coconut source)
    __slots__ = ()  #352 (line in Coconut source)
    _coconut_is_data = True  #352 (line in Coconut source)
    __match_args__ = ('annotatedSize', 'parts')  #352 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #352 (line in Coconut source)
    def __eq__(self, other):  #352 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #352 (line in Coconut source)
    def __hash__(self):  #352 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #352 (line in Coconut source)
    if not TYPE_CHECKING:  #352 (line in Coconut source)
        annotatedSize: T.Any  #352 (line in Coconut source)
        parts: T.Tuple[OneCornice[_coconut_typevar_C_10], ...]  #352 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #352 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #352 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #352 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #352 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #352 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #352 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (annotatedSize, parts,) = _coconut.data_field_getters(2)  #352 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #352 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('annotatedSize', 'parts'))  #352 (line in Coconut source)


if TYPE_CHECKING:  #342 (line in Coconut source)
    AnnotatedCornice: _coconut.typing.TypeAlias = _coconut.typing.Union[AnnotatedCorniceBase[_coconut_typevar_A_6, _coconut_typevar_C_10], AnnotatedCorniceCap[_coconut_typevar_A_6, _coconut_typevar_C_10]]  #342 (line in Coconut source)
else:  #342 (line in Coconut source)
    _coconut_union_AnnotatedCornice.__union_variants__ = (AnnotatedCorniceBase, AnnotatedCorniceCap)  #342 (line in Coconut source)
    _coconut_union_AnnotatedCornice.__union__ = _coconut_union_AnnotatedCornice  #342 (line in Coconut source)
    AnnotatedCornice = _coconut_union_AnnotatedCornice  #342 (line in Coconut source)

def size(cornice: AnnotatedCornice[T.Any, T.Any]) -> T.Any:  #355 (line in Coconut source)
    """
    size :: AnnotatedCornice sz h p a c -> sz
    """  #358 (line in Coconut source)
    return cornice.annotatedSize  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #355 (line in Coconut source)


if TYPE_CHECKING:  #362 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #362 (line in Coconut source)
    _coconut_typevar_C_11 = _coconut.typing.TypeVar("_coconut_typevar_C_11", infer_variance=True)  #362 (line in Coconut source)
    def discard(cornice: Cornice[_coconut_typevar_A_7, _coconut_typevar_C_11]) -> Colonnade[_coconut_typevar_A_7, _coconut_typevar_C_11]:  #362 (line in Coconut source)
        """
    discard :: Cornice h p a c -> Colonnade h a c
    -- without the headers over others
    """  #362 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #362 (line in Coconut source)
            if _coconut.isinstance(cornice, CorniceBase) or _coconut.isinstance(cornice, CorniceCap):  #362 (line in Coconut source)
                pass  #362 (line in Coconut source)
            else:  #362 (line in Coconut source)
                _coconut.match_must_be_total(cornice)  #362 (line in Coconut source)
        if _coconut.isinstance(cornice, CorniceBase):  #368 (line in Coconut source)
            colonnade = cornice.getCorniceBase  #368 (line in Coconut source)
            return colonnade  #368 (line in Coconut source)
        if _coconut.isinstance(cornice, CorniceCap):  #369 (line in Coconut source)
            parts = cornice.getCorniceCap  #369 (line in Coconut source)
            return Colonnade(tuple(  #369 (line in Coconut source)
                (column for part in parts for column in discard(part.oneCorniceBody).getColonnade)))  #370 (line in Coconut source)


        raise _coconut.NotImplementedError  #362 (line in Coconut source)
else:  #362 (line in Coconut source)
    @_coconut_match_params('1 cornice')  #362 (line in Coconut source)
    def discard(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #362 (line in Coconut source)
        """
    discard :: Cornice h p a c -> Colonnade h a c
    -- without the headers over others
    """  #362 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #362 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #362 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #362 (line in Coconut source)
        if not _coconut_match_check_3:  #368 (line in Coconut source)
            if _coconut_match_args_len == 1:  #368 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #368 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, CorniceBase):  #368 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is CorniceBase and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, CorniceBase, 'CorniceBase', 1)  #368 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #368 (line in Coconut source)
                        _coconut_match_set_name_colonnade = _coconut_match_temp_39[0]  #368 (line in Coconut source)
                        if not _coconut_match_kwargs:  #368 (line in Coconut source)
                            _coconut_match_check_3 = True  #368 (line in Coconut source)
            if _coconut_match_check_3:  #368 (line in Coconut source)
                colonnade = _coconut_match_set_name_colonnade  #368 (line in Coconut source)

                return colonnade  #368 (line in Coconut source)

        if not _coconut_match_check_3:  #369 (line in Coconut source)
            if _coconut_match_args_len == 1:  #369 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #369 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, CorniceCap):  #369 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is CorniceCap and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, CorniceCap, 'CorniceCap', 1)  #369 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #369 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_41[0]  #369 (line in Coconut source)
                        if not _coconut_match_kwargs:  #369 (line in Coconut source)
                            _coconut_match_check_3 = True  #369 (line in Coconut source)
            if _coconut_match_check_3:  #369 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #369 (line in Coconut source)

                return Colonnade(tuple(  #369 (line in Coconut source)
                    (column for part in parts for column in discard(part.oneCorniceBody).getColonnade)))  #370 (line in Coconut source)



        if _coconut_match_check_3 is False:  #362 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def discard[A, C]', _coconut_match_args, _coconut_match_kwargs)  #362 (line in Coconut source)




if TYPE_CHECKING:  #374 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #374 (line in Coconut source)
    _coconut_typevar_C_12 = _coconut.typing.TypeVar("_coconut_typevar_C_12", infer_variance=True)  #374 (line in Coconut source)
    def endow(func: _coconut.typing.Callable[[_coconut_typevar_C_12, _coconut_typevar_C_12], _coconut_typevar_C_12], cornice: Cornice[_coconut_typevar_A_8, _coconut_typevar_C_12]) -> Colonnade[_coconut_typevar_A_8, _coconut_typevar_C_12]:  #374 (line in Coconut source)
        """
    endow :: (c -> c -> c) -> Cornice Headed p a c -> Colonnade Headed a c
    -- with the headers over a column put into its own
    """  #374 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #374 (line in Coconut source)
            if _coconut.isinstance(cornice, CorniceBase) or _coconut.isinstance(cornice, CorniceCap):  #374 (line in Coconut source)
                pass  #374 (line in Coconut source)
            else:  #374 (line in Coconut source)
                _coconut.match_must_be_total(cornice)  #374 (line in Coconut source)
        if _coconut.isinstance(cornice, CorniceBase):  #380 (line in Coconut source)
            colonnade = cornice.getCorniceBase  #380 (line in Coconut source)
            return colonnade  #380 (line in Coconut source)
        if _coconut.isinstance(cornice, CorniceCap):  #381 (line in Coconut source)
            parts = cornice.getCorniceCap  #381 (line in Coconut source)
            return Colonnade(tuple(  #381 (line in Coconut source)
                (column  #382 (line in Coconut source)
                for part in parts  #383 (line in Coconut source)
                for column in endow(  #384 (line in Coconut source)
                    func, _headed_by(_coconut_partial(func, part.oneCorniceHead), part.oneCorniceBody)  #385 (line in Coconut source)
                ).getColonnade)))  #386 (line in Coconut source)


        raise _coconut.NotImplementedError  #374 (line in Coconut source)
else:  #374 (line in Coconut source)
    @_coconut_match_params('2 func, cornice')  #374 (line in Coconut source)
    def endow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)
        """
    endow :: (c -> c -> c) -> Cornice Headed p a c -> Colonnade Headed a c
    -- with the headers over a column put into its own
    """  #374 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #374 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
        if not _coconut_match_check_4:  #380 (line in Coconut source)
            if _coconut_match_args_len == 2:  #380 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #380 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, CorniceBase):  #380 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is CorniceBase and _coconut.len(_coconut_match_temp_42) == 1 else _coconut_match_data_fields(_coconut_match_temp_42, CorniceBase, 'CorniceBase', 1)  #380 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #380 (line in Coconut source)
                        _coconut_match_set_name_colonnade = _coconut_match_temp_43[0]  #380 (line in Coconut source)
                        if not _coconut_match_kwargs:  #380 (line in Coconut source)
                            _coconut_match_check_4 = True  #380 (line in Coconut source)
            if _coconut_match_check_4:  #380 (line in Coconut source)
                colonnade = _coconut_match_set_name_colonnade  #380 (line in Coconut source)

                return colonnade  #380 (line in Coconut source)

        if not _coconut_match_check_4:  #381 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #381 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #381 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, CorniceCap):  #381 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is CorniceCap and _coconut.len(_coconut_match_temp_44) == 1 else _coconut_match_data_fields(_coconut_match_temp_44, CorniceCap, 'CorniceCap', 1)  #381 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #381 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_45[0]  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_4 = True  #381 (line in Coconut source)
            if _coconut_match_check_4:  #381 (line in Coconut source)
                func = _coconut_match_set_name_func  #381 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #381 (line in Coconut source)

                return Colonnade(tuple(  #381 (line in Coconut source)
                    (column  #382 (line in Coconut source)
                    for part in parts  #383 (line in Coconut source)
                    for column in endow(  #384 (line in Coconut source)
                        func, _headed_by(_coconut_partial(func, part.oneCorniceHead), part.oneCorniceBody)  #385 (line in Coconut source)
                    ).getColonnade)))  #386 (line in Coconut source)



        if _coconut_match_check_4 is False:  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def endow[A, C]', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)




if TYPE_CHECKING:  #390 (line in Coconut source)
    def _headed_by(func: _coconut.typing.Callable[[T.Any], T.Any], cornice: Cornice[T.Any, T.Any]) -> Cornice[T.Any, T.Any]:  #390 (line in Coconut source)
        """A Cornice whose highest headers are changed."""  #390 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #390 (line in Coconut source)
            if _coconut.isinstance(cornice, CorniceCap):  #390 (line in Coconut source)
                pass  #390 (line in Coconut source)
            elif _coconut.isinstance(cornice, CorniceBase):  #390 (line in Coconut source)
                _coconut.match_unhandled(cornice)  #390 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = cornice[0]  #390 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, Colonnade):  #390 (line in Coconut source)
                    pass  #390 (line in Coconut source)
                else:  #390 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #390 (line in Coconut source)
            else:  #390 (line in Coconut source)
                _coconut.match_must_be_total(cornice)  #390 (line in Coconut source)
        if _coconut.isinstance(cornice, CorniceBase) and _coconut.isinstance(cornice.getCorniceBase, Colonnade) and _coconut.bool():  #393 (line in Coconut source)
            columns = cornice.getCorniceBase.getColonnade  #393 (line in Coconut source)
            return CorniceBase(Colonnade(tuple(  #393 (line in Coconut source)
                (column._replace(oneColonnadeHead=column.oneColonnadeHead.__fmap__(func))  #394 (line in Coconut source)
                for column in columns))))  #395 (line in Coconut source)
        if _coconut.isinstance(cornice, CorniceCap):  #397 (line in Coconut source)
            parts = cornice.getCorniceCap  #397 (line in Coconut source)
            return CorniceCap(tuple(  #397 (line in Coconut source)
                (part._replace(oneCorniceHead=func(part.oneCorniceHead)) for part in parts)))  #398 (line in Coconut source)


        raise _coconut.NotImplementedError  #390 (line in Coconut source)
else:  #390 (line in Coconut source)
    @_coconut_match_params('2 func, cornice', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "cornice": 'Cornice[T.Any, T.Any]', "return": 'Cornice[T.Any, T.Any]'})  #390 (line in Coconut source)
    def _headed_by(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #390 (line in Coconut source)
        """A Cornice whose highest headers are changed."""  #390 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #390 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #390 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #390 (line in Coconut source)
        if not _coconut_match_check_5:  #393 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #393 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #393 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, CorniceBase):  #393 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is CorniceBase and _coconut.len(_coconut_match_temp_46) == 1 else _coconut_match_data_fields(_coconut_match_temp_46, CorniceBase, 'CorniceBase', 1)  #393 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #393 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_temp_47[0]  #393 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_48, Colonnade):  #393 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Colonnade and _coconut.len(_coconut_match_temp_48) == 1 else _coconut_match_data_fields(_coconut_match_temp_48, Colonnade, 'Colonnade', 1)  #393 (line in Coconut source)
                            if _coconut_match_temp_49 is not None:  #393 (line in Coconut source)
                                _coconut_match_set_name_columns = _coconut_match_temp_49[0]  #393 (line in Coconut source)
                                if not _coconut_match_kwargs:  #393 (line in Coconut source)
                                    _coconut_match_check_5 = True  #393 (line in Coconut source)
            if _coconut_match_check_5:  #393 (line in Coconut source)
                func = _coconut_match_set_name_func  #393 (line in Coconut source)
                columns = _coconut_match_set_name_columns  #393 (line in Coconut source)

                return CorniceBase(Colonnade(tuple(  #393 (line in Coconut source)
                    (column._replace(oneColonnadeHead=column.oneColonnadeHead.__fmap__(func))  #394 (line in Coconut source)
                    for column in columns))))  #395 (line in Coconut source)

        if not _coconut_match_check_5:  #397 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #397 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #397 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #397 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, CorniceCap):  #397 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is CorniceCap and _coconut.len(_coconut_match_temp_50) == 1 else _coconut_match_data_fields(_coconut_match_temp_50, CorniceCap, 'CorniceCap', 1)  #397 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #397 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_51[0]  #397 (line in Coconut source)
                        if not _coconut_match_kwargs:  #397 (line in Coconut source)
                            _coconut_match_check_5 = True  #397 (line in Coconut source)
            if _coconut_match_check_5:  #397 (line in Coconut source)
                func = _coconut_match_set_name_func  #397 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #397 (line in Coconut source)

                return CorniceCap(tuple(  #397 (line in Coconut source)
                    (part._replace(oneCorniceHead=func(part.oneCorniceHead)) for part in parts)))  #398 (line in Coconut source)



        if _coconut_match_check_5 is False:  #390 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _headed_by', _coconut_match_args, _coconut_match_kwargs)  #390 (line in Coconut source)




if TYPE_CHECKING:  #402 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #402 (line in Coconut source)
    _coconut_typevar_C_13 = _coconut.typing.TypeVar("_coconut_typevar_C_13", infer_variance=True)  #402 (line in Coconut source)
    def uncapAnnotated(cornice: AnnotatedCornice[_coconut_typevar_A_9, _coconut_typevar_C_13]) -> Colonnade[_coconut_typevar_A_9, _coconut_typevar_C_13]:  #402 (line in Coconut source)
        """
    uncapAnnotated :: AnnotatedCornice sz h p a c -> Colonnade (Sized sz h) a c
    """  #402 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #402 (line in Coconut source)
            if _coconut.isinstance(cornice, AnnotatedCorniceBase) or _coconut.isinstance(cornice, AnnotatedCorniceCap):  #402 (line in Coconut source)
                pass  #402 (line in Coconut source)
            else:  #402 (line in Coconut source)
                _coconut.match_must_be_total(cornice)  #402 (line in Coconut source)
        if _coconut.isinstance(cornice, AnnotatedCorniceBase):  #407 (line in Coconut source)
            colonnade = cornice.columns  #407 (line in Coconut source)
            return colonnade  #407 (line in Coconut source)
        if _coconut.isinstance(cornice, AnnotatedCorniceCap):  #408 (line in Coconut source)
            parts = cornice.parts  #408 (line in Coconut source)
            return Colonnade(tuple(  #408 (line in Coconut source)
                (column  #409 (line in Coconut source)
                for part in parts  #410 (line in Coconut source)
                for column in uncapAnnotated(part.oneCorniceBody).getColonnade)))  #411 (line in Coconut source)


        raise _coconut.NotImplementedError  #402 (line in Coconut source)
else:  #402 (line in Coconut source)
    @_coconut_match_params('1 cornice')  #402 (line in Coconut source)
    def uncapAnnotated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #402 (line in Coconut source)
        """
    uncapAnnotated :: AnnotatedCornice sz h p a c -> Colonnade (Sized sz h) a c
    """  #402 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #402 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #402 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #402 (line in Coconut source)
        if not _coconut_match_check_6:  #407 (line in Coconut source)
            if _coconut_match_args_len == 1:  #407 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #407 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, AnnotatedCorniceBase):  #407 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is AnnotatedCorniceBase and _coconut.len(_coconut_match_temp_52) == 2 else _coconut_match_data_fields(_coconut_match_temp_52, AnnotatedCorniceBase, 'AnnotatedCorniceBase', 2)  #407 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #407 (line in Coconut source)
                        _coconut_match_set_name_colonnade = _coconut_match_temp_53[1]  #407 (line in Coconut source)
                        if not _coconut_match_kwargs:  #407 (line in Coconut source)
                            _coconut_match_check_6 = True  #407 (line in Coconut source)
            if _coconut_match_check_6:  #407 (line in Coconut source)
                colonnade = _coconut_match_set_name_colonnade  #407 (line in Coconut source)

                return colonnade  #407 (line in Coconut source)

        if not _coconut_match_check_6:  #408 (line in Coconut source)
            if _coconut_match_args_len == 1:  #408 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #408 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, AnnotatedCorniceCap):  #408 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is AnnotatedCorniceCap and _coconut.len(_coconut_match_temp_54) == 2 else _coconut_match_data_fields(_coconut_match_temp_54, AnnotatedCorniceCap, 'AnnotatedCorniceCap', 2)  #408 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #408 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_55[1]  #408 (line in Coconut source)
                        if not _coconut_match_kwargs:  #408 (line in Coconut source)
                            _coconut_match_check_6 = True  #408 (line in Coconut source)
            if _coconut_match_check_6:  #408 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #408 (line in Coconut source)

                return Colonnade(tuple(  #408 (line in Coconut source)
                    (column  #409 (line in Coconut source)
                    for part in parts  #410 (line in Coconut source)
                    for column in uncapAnnotated(part.oneCorniceBody).getColonnade)))  #411 (line in Coconut source)



        if _coconut_match_check_6 is False:  #402 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def uncapAnnotated[A, C]', _coconut_match_args, _coconut_match_kwargs)  #402 (line in Coconut source)




if TYPE_CHECKING:  #415 (line in Coconut source)
    def _annotated(sized: _coconut.typing.Callable[[Colonnade[T.Any, T.Any]], Colonnade[T.Any, T.Any]], total: _coconut.typing.Callable[[T.List[int]], int], cornice: Cornice[T.Any, T.Any]) -> AnnotatedCornice[T.Any, T.Any]:  #415 (line in Coconut source)
        """A Cornice with sizes, from those of its columns and a function that puts sizes together."""  #415 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #415 (line in Coconut source)
            if _coconut.isinstance(cornice, CorniceBase) or _coconut.isinstance(cornice, CorniceCap):  #415 (line in Coconut source)
                pass  #415 (line in Coconut source)
            else:  #415 (line in Coconut source)
                _coconut.match_must_be_total(cornice)  #415 (line in Coconut source)
        if _coconut.isinstance(cornice, CorniceBase):  #422 (line in Coconut source)
            colonnade = cornice.getCorniceBase  #422 (line in Coconut source)
            _coconut_case_found_0 = sized(colonnade)  #423 (line in Coconut source)
            return AnnotatedCorniceBase(  #424 (line in Coconut source)
                _total(  #425 (line in Coconut source)
                    total,  #426 (line in Coconut source)
                    [_size_of(column.oneColonnadeHead) for column in _coconut_case_found_0.getColonnade]), _coconut_case_found_0)  #427 (line in Coconut source)
        if _coconut.isinstance(cornice, CorniceCap):  #431 (line in Coconut source)
            parts = cornice.getCorniceCap  #431 (line in Coconut source)
            _coconut_case_found_1 = [  #432 (line in Coconut source)
                part._replace(oneCorniceBody=_annotated(sized, total, part.oneCorniceBody))  #433 (line in Coconut source)
                for part in parts]  #434 (line in Coconut source)
            return AnnotatedCorniceCap(  #436 (line in Coconut source)
                _total(total, [part.oneCorniceBody.annotatedSize for part in _coconut_case_found_1]),  #437 (line in Coconut source)
                tuple(_coconut_case_found_1))  #438 (line in Coconut source)


        raise _coconut.NotImplementedError  #415 (line in Coconut source)
else:  #415 (line in Coconut source)
    @_coconut_match_params('3 sized, total, cornice', {"sized": '_coconut.typing.Callable[[Colonnade[T.Any, T.Any]], Colonnade[T.Any, T.Any]]', "total": '_coconut.typing.Callable[[T.List[int]], int]', "cornice": 'Cornice[T.Any, T.Any]', "return": 'AnnotatedCornice[T.Any, T.Any]'})  #415 (line in Coconut source)
    def _annotated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #415 (line in Coconut source)
        """A Cornice with sizes, from those of its columns and a function that puts sizes together."""  #415 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #415 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #415 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #415 (line in Coconut source)
        if not _coconut_match_check_7:  #422 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("sized" not in _coconut_match_kwargs) and ("total" not in _coconut_match_kwargs):  #422 (line in Coconut source)
                _coconut_match_set_name_sized = _coconut_match_args[0]  #422 (line in Coconut source)
                _coconut_match_set_name_total = _coconut_match_args[1]  #422 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[2]  #422 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, CorniceBase):  #422 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is CorniceBase and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, CorniceBase, 'CorniceBase', 1)  #422 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #422 (line in Coconut source)
                        _coconut_match_set_name_colonnade = _coconut_match_temp_57[0]  #422 (line in Coconut source)
                        if not _coconut_match_kwargs:  #422 (line in Coconut source)
                            _coconut_match_check_7 = True  #422 (line in Coconut source)
            if _coconut_match_check_7:  #422 (line in Coconut source)
                sized = _coconut_match_set_name_sized  #422 (line in Coconut source)
                total = _coconut_match_set_name_total  #422 (line in Coconut source)
                colonnade = _coconut_match_set_name_colonnade  #422 (line in Coconut source)

                found = sized(colonnade)  #423 (line in Coconut source)
                return AnnotatedCorniceBase(  #424 (line in Coconut source)
                    _total(  #425 (line in Coconut source)
                        total,  #426 (line in Coconut source)
                        [_size_of(column.oneColonnadeHead) for column in found.getColonnade]),  #427 (line in Coconut source)
                    found)  #429 (line in Coconut source)

        if not _coconut_match_check_7:  #431 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("sized" not in _coconut_match_kwargs) and ("total" not in _coconut_match_kwargs):  #431 (line in Coconut source)
                _coconut_match_set_name_sized = _coconut_match_args[0]  #431 (line in Coconut source)
                _coconut_match_set_name_total = _coconut_match_args[1]  #431 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2]  #431 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, CorniceCap):  #431 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is CorniceCap and _coconut.len(_coconut_match_temp_58) == 1 else _coconut_match_data_fields(_coconut_match_temp_58, CorniceCap, 'CorniceCap', 1)  #431 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #431 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_59[0]  #431 (line in Coconut source)
                        if not _coconut_match_kwargs:  #431 (line in Coconut source)
                            _coconut_match_check_7 = True  #431 (line in Coconut source)
            if _coconut_match_check_7:  #431 (line in Coconut source)
                sized = _coconut_match_set_name_sized  #431 (line in Coconut source)
                total = _coconut_match_set_name_total  #431 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #431 (line in Coconut source)

                found = [  #432 (line in Coconut source)
                    part._replace(oneCorniceBody=_annotated(sized, total, part.oneCorniceBody))  #433 (line in Coconut source)
                    for part in parts]  #434 (line in Coconut source)
                return AnnotatedCorniceCap(  #436 (line in Coconut source)
                    _total(total, [part.oneCorniceBody.annotatedSize for part in found]),  #437 (line in Coconut source)
                    tuple(found))  #438 (line in Coconut source)



        if _coconut_match_check_7 is False:  #415 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _annotated', _coconut_match_args, _coconut_match_kwargs)  #415 (line in Coconut source)




@_coconut_tco  #442 (line in Coconut source)
def _total(total: _coconut.typing.Callable[[T.List[int]], int], sizes: T.List[Maybe[int]]) -> Maybe[int]:  #442 (line in Coconut source)
    _coconut_where_found_0 = [n for size_ in sizes for n in toList(size_)]  #444 (line in Coconut source)


    if _coconut_where_found_0:  #443 (line in Coconut source)
        return _coconut_tail_call_of(Just)(total(_coconut_where_found_0))  #443 (line in Coconut source)
    return nothing  #443 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_total)  #442 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #447 (line in Coconut source)
_coconut_typevar_C_14 = _coconut.typing.TypeVar("_coconut_typevar_C_14", infer_variance=True)  #447 (line in Coconut source)

@_coconut_tco  #451 (line in Coconut source)
def annotate(cornice: Cornice[_coconut_typevar_A_10, _coconut_typevar_C_14]) -> AnnotatedCornice[_coconut_typevar_A_10, _coconut_typevar_C_14]:  #447 (line in Coconut source)
    """
    annotate :: Cornice Headed p a c -> AnnotatedCornice (Maybe Int) Headed p a c
    -- whose sizes are how many columns are below each header, such as for HTML's colspan
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(_annotated)(_each_one_wide, sum, cornice)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #447 (line in Coconut source)


def _each_one_wide(colonnade: Colonnade[T.Any, T.Any]) -> Colonnade[T.Any, T.Any]:  #455 (line in Coconut source)
    return Colonnade(tuple(  #456 (line in Coconut source)
        (column._replace(  #457 (line in Coconut source)
            oneColonnadeHead=Sized(Just(1), T.cast(T.Any, column.oneColonnadeHead)))  #458 (line in Coconut source)
        for column in colonnade.getColonnade)))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_one_wide)  #455 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #464 (line in Coconut source)
_coconut_typevar_C_15 = _coconut.typing.TypeVar("_coconut_typevar_C_15", infer_variance=True)  #464 (line in Coconut source)

@_coconut_tco  #478 (line in Coconut source)
def annotateFinely(  #464 (line in Coconut source)
    step: _coconut.typing.Callable[[int, int], int],  #465 (line in Coconut source)
    finish: _coconut.typing.Callable[[int], int],  #466 (line in Coconut source)
    toSize: _coconut.typing.Callable[[_coconut_typevar_C_15], int],  #467 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_A_11],  #468 (line in Coconut source)
    cornice: Cornice[_coconut_typevar_A_11, _coconut_typevar_C_15]  #469 (line in Coconut source)
    ) -> AnnotatedCornice[_coconut_typevar_A_11, _coconut_typevar_C_15]:  #470 (line in Coconut source)
    """
    annotateFinely ::
        Foldable f =>
            (Int -> Int -> Int) -> (Int -> Int) -> (c -> Int) -> f a -> Cornice Headed p a c
                -> AnnotatedCornice (Maybe Int) Headed p a c
    -- whose sizes are those of the columns' greatest cells, and for headers over others,
    -- finish of those below them put together with step
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of(_annotated)(_coconut_partial(sizeColumns, toSize, list(xs)), _coconut_base_compose(_coconut_partial(reduce, step), (finish, 0, False)), cornice)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotateFinely)  #464 (line in Coconut source)


if TYPE_CHECKING:  #482 (line in Coconut source)
    def _levels(cornice: AnnotatedCornice[T.Any, T.Any]) -> T.List[T.List[(_coconut.typing.Tuple[T.Any, T.Any])]]:  #482 (line in Coconut source)
        """The rows of headers of a Cornice, from the top: the size and content of each."""  #482 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #482 (line in Coconut source)
            if _coconut.isinstance(cornice, AnnotatedCorniceBase) or _coconut.isinstance(cornice, AnnotatedCorniceCap):  #482 (line in Coconut source)
                pass  #482 (line in Coconut source)
            else:  #482 (line in Coconut source)
                _coconut.match_must_be_total(cornice)  #482 (line in Coconut source)
        if _coconut.isinstance(cornice, AnnotatedCorniceBase):  #485 (line in Coconut source)
            colonnade = cornice.columns  #485 (line in Coconut source)
            found = [  #486 (line in Coconut source)
                (_size_of(column.oneColonnadeHead), content)  #487 (line in Coconut source)
                for column in colonnade.getColonnade  #488 (line in Coconut source)
                for content in column.oneColonnadeHead.__toList__()]  #489 (line in Coconut source)
            return [found,] if found else []  #491 (line in Coconut source)
        if _coconut.isinstance(cornice, AnnotatedCorniceCap):  #492 (line in Coconut source)
            parts = cornice.parts  #493 (line in Coconut source)
            return [[(part.oneCorniceBody.annotatedSize, part.oneCorniceHead) for part in parts], *(  #493 (line in Coconut source)
                    [x for level in levels for x in level]  #495 (line in Coconut source)
                    for levels in zip_longest(  #496 (line in Coconut source)
                        *(_levels(part.oneCorniceBody) for part in parts), fillvalue=[]))]  #497 (line in Coconut source)


        raise _coconut.NotImplementedError  #482 (line in Coconut source)
else:  #482 (line in Coconut source)
    @_coconut_match_params('1 cornice', {"cornice": 'AnnotatedCornice[T.Any, T.Any]', "return": 'T.List[T.List[(_coconut.typing.Tuple[T.Any, T.Any])]]'})  #482 (line in Coconut source)
    def _levels(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #482 (line in Coconut source)
        """The rows of headers of a Cornice, from the top: the size and content of each."""  #482 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #482 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #482 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #482 (line in Coconut source)
        if not _coconut_match_check_8:  #485 (line in Coconut source)
            if _coconut_match_args_len == 1:  #485 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #485 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, AnnotatedCorniceBase):  #485 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is AnnotatedCorniceBase and _coconut.len(_coconut_match_temp_60) == 2 else _coconut_match_data_fields(_coconut_match_temp_60, AnnotatedCorniceBase, 'AnnotatedCorniceBase', 2)  #485 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #485 (line in Coconut source)
                        _coconut_match_set_name_colonnade = _coconut_match_temp_61[1]  #485 (line in Coconut source)
                        if not _coconut_match_kwargs:  #485 (line in Coconut source)
                            _coconut_match_check_8 = True  #485 (line in Coconut source)
            if _coconut_match_check_8:  #485 (line in Coconut source)
                colonnade = _coconut_match_set_name_colonnade  #485 (line in Coconut source)

                found = [  #486 (line in Coconut source)
                    (_size_of(column.oneColonnadeHead), content)  #487 (line in Coconut source)
                    for column in colonnade.getColonnade  #488 (line in Coconut source)
                    for content in column.oneColonnadeHead.__toList__()]  #489 (line in Coconut source)
                return [found,] if found else []  #491 (line in Coconut source)

        if not _coconut_match_check_8:  #492 (line in Coconut source)
            if _coconut_match_args_len == 1:  #492 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #492 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, AnnotatedCorniceCap):  #492 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is AnnotatedCorniceCap and _coconut.len(_coconut_match_temp_62) == 2 else _coconut_match_data_fields(_coconut_match_temp_62, AnnotatedCorniceCap, 'AnnotatedCorniceCap', 2)  #492 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #492 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_63[1]  #492 (line in Coconut source)
                        if not _coconut_match_kwargs:  #492 (line in Coconut source)
                            _coconut_match_check_8 = True  #492 (line in Coconut source)
            if _coconut_match_check_8:  #492 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #492 (line in Coconut source)

                return [[(part.oneCorniceBody.annotatedSize, part.oneCorniceHead) for part in parts], *(  #493 (line in Coconut source)
                        [x for level in levels for x in level]  #495 (line in Coconut source)
                        for levels in zip_longest(  #496 (line in Coconut source)
                            *(_levels(part.oneCorniceBody) for part in parts), fillvalue=[]))]  #497 (line in Coconut source)



        if _coconut_match_check_8 is False:  #482 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _levels', _coconut_match_args, _coconut_match_kwargs)  #482 (line in Coconut source)




@_coconut_tco  #503 (line in Coconut source)
def headersMonoidal(  #503 (line in Coconut source)
    wrapRow: _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], _coconut.typing.Callable[[T.Any, T.Any], T.Any]])],  #504 (line in Coconut source)
    fromContents: _coconut.typing.Iterable[(_coconut.typing.Tuple[(_coconut.typing.Callable[[T.Any, T.Any], T.Any]), (_coconut.typing.Callable[[T.Any], T.Any])])],  #505 (line in Coconut source)
    cornice: AnnotatedCornice[T.Any, T.Any]  #506 (line in Coconut source)
    ) -> T.Any:  #507 (line in Coconut source)
    """
    headersMonoidal ::
        (Monoid m, Headedness h) =>
            Maybe (Fascia p r, r -> m -> m) -> [(sz -> c -> m, m -> m)] -> AnnotatedCornice sz h p a c
                -> m
    -- the rows of headers, from the top. Each is what the functions make: what the first of a pair
    -- makes of each size and content, in what the second puts around the whole row. If there's a
    -- wrapRow, its function is called with something for each row (a list of them is the Fascia)
    """  #516 (line in Coconut source)
    functions = list(fromContents)  #517 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #518 (line in Coconut source)
        if TYPE_CHECKING:  #518 (line in Coconut source)
            level = _coconut.typing.cast(_coconut.typing.Any, None)  #518 (line in Coconut source)
        else:  #518 (line in Coconut source)
            try: level = _coconut_lambda_locals_0['level'] if 'level' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #518 (line in Coconut source)
            except _coconut.NameError: pass  #518 (line in Coconut source)
        @_coconut_tco  #518 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #518 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #518 (line in Coconut source)
            if TYPE_CHECKING:  #518 (line in Coconut source)
                _coconut_match_set_name_from_content = _coconut.unmatched  #518 (line in Coconut source)
                _coconut_match_set_name_wrap = _coconut.unmatched  #518 (line in Coconut source)
                from_content = _coconut.unmatched  #520 (line in Coconut source)
                wrap = _coconut.unmatched  #520 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #518 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #518 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #518 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((from_content, wrap))', _coconut_match_args, _coconut_match_kwargs)  #518 (line in Coconut source)
            _coconut_match_temp_64 = _coconut_match_args[0]  #518 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_64, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_64) == 2)):  #518 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((from_content, wrap))', _coconut_match_args, _coconut_match_kwargs)  #518 (line in Coconut source)
            _coconut_match_set_name_from_content = _coconut_match_temp_64[0]  #518 (line in Coconut source)
            _coconut_match_set_name_wrap = _coconut_match_temp_64[1]  #518 (line in Coconut source)
            if _coconut_match_kwargs:  #518 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((from_content, wrap))', _coconut_match_args, _coconut_match_kwargs)  #518 (line in Coconut source)
            from_content = _coconut_match_set_name_from_content  #518 (line in Coconut source)
            wrap = _coconut_match_set_name_wrap  #518 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types)):  #518 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((from_content, wrap))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #518 (line in Coconut source)
            def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #518 (line in Coconut source)
                if TYPE_CHECKING:  #518 (line in Coconut source)
                    level = _coconut.typing.cast(_coconut.typing.Any, None)  #518 (line in Coconut source)
                else:  #518 (line in Coconut source)
                    try: level = _coconut_lambda_locals_1['level'] if 'level' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #518 (line in Coconut source)
                    except _coconut.NameError: pass  #518 (line in Coconut source)
                if TYPE_CHECKING:  #518 (line in Coconut source)
                    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(from_content(size_, content)) for [size_, content] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #521 (line in Coconut source)
                else:  #518 (line in Coconut source)
                    @_coconut_tco  #518 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #518 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #518 (line in Coconut source)
                        if TYPE_CHECKING:  #518 (line in Coconut source)
                            _coconut_match_set_name_size_ = _coconut.unmatched  #518 (line in Coconut source)
                            _coconut_match_set_name_content = _coconut.unmatched  #518 (line in Coconut source)
                            size_ = _coconut.unmatched  #521 (line in Coconut source)
                            content = _coconut.unmatched  #521 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #521 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #518 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #518 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((size_, content))', _coconut_match_args, _coconut_match_kwargs)  #518 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_args[0]  #518 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_65, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_65) == 2)):  #518 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((size_, content))', _coconut_match_args, _coconut_match_kwargs)  #518 (line in Coconut source)
                        _coconut_match_set_name_size_ = _coconut_match_temp_65[0]  #518 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_65[1]  #518 (line in Coconut source)
                        if _coconut_match_kwargs:  #518 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((size_, content))', _coconut_match_args, _coconut_match_kwargs)  #518 (line in Coconut source)
                        size_ = _coconut_match_set_name_size_  #518 (line in Coconut source)
                        content = _coconut_match_set_name_content  #518 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #518 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((size_, content))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #518 (line in Coconut source)
                        return _coconut_tail_call_of(from_content)(size_, content)  #521 (line in Coconut source)

                return _coconut_lambda_2  #518 (line in Coconut source)
            return _coconut_tail_call_of(wrap)(  #520 (line in Coconut source)
                        foldMap((((lambda _coconut_lambda_arg_0: ([(from_content(size_, content)) for [size_, content] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or  #521 (line in Coconut source)
                (lambda: (lambda: level, ))))), level))  #525 (line in Coconut source)

        return _coconut_lambda_1  #518 (line in Coconut source)
    rows = [  #518 (line in Coconut source)
        foldMap(  #519 (line in Coconut source)
            (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #520 (line in Coconut source)
                (lambda: (lambda: level, )))),  #521 (line in Coconut source)
            functions)  #523 (line in Coconut source)
        for level in _levels(cornice)]  #525 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(ident, rows if wrapRow is None else map(wrapRow[1], wrapRow[0], rows))  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headersMonoidal)  #503 (line in Coconut source)


__all__ = [  #530 (line in Coconut source)
    "Headed",  #531 (line in Coconut source)
    "Headless",  #532 (line in Coconut source)
    "Sized",  #533 (line in Coconut source)
    "Header",  #534 (line in Coconut source)
    "OneColonnade",  #535 (line in Coconut source)
    "Colonnade",  #536 (line in Coconut source)
    "row",  #537 (line in Coconut source)
    "rowMonadic",  #538 (line in Coconut source)
    "rowMonadic_",  #539 (line in Coconut source)
    "rowMonadicWith",  #540 (line in Coconut source)
    "rowMonoidal",  #541 (line in Coconut source)
    "rowMonoidalHeader",  #542 (line in Coconut source)
    "header",  #543 (line in Coconut source)
    "headerMonadic",  #544 (line in Coconut source)
    "headerMonadic_",  #545 (line in Coconut source)
    "headerMonadicGeneral",  #546 (line in Coconut source)
    "headerMonadicGeneral_",  #547 (line in Coconut source)
    "headerMonoidalGeneral",  #548 (line in Coconut source)
    "headerMonoidalFull",  #549 (line in Coconut source)
    "bothMonadic_",  #550 (line in Coconut source)
    "sizeColumns",  #551 (line in Coconut source)
    "OneCornice",  #552 (line in Coconut source)
    "Cornice",  #553 (line in Coconut source)
    "CorniceBase",  #554 (line in Coconut source)
    "CorniceCap",  #555 (line in Coconut source)
    "AnnotatedCornice",  #556 (line in Coconut source)
    "AnnotatedCorniceBase",  #557 (line in Coconut source)
    "AnnotatedCorniceCap",  #558 (line in Coconut source)
    "size",  #559 (line in Coconut source)
    "annotate",  #560 (line in Coconut source)
    "annotateFinely",  #561 (line in Coconut source)
    "endow",  #562 (line in Coconut source)
    "discard",  #563 (line in Coconut source)
    "headersMonoidal",  #564 (line in Coconut source)
    "uncapAnnotated"]  #565 (line in Coconut source)
