#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x897d2b53

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Data/Semigroup/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Semigroup: the Semigroup class and its newtype instances.

Note that, as in Haskell, Data.Semigroup's First and Last differ from
Data.Monoid's: they wrap plain values rather than Maybes and have no mempty.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.classes import mappend  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.classes import sconcat  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.classes import stimes  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.classes import mempty  #15 (line in Coconut source)
from prelude.base.classes import mempty_as  #15 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #15 (line in Coconut source)
from prelude.base.types import NonTermination  #16 (line in Coconut source)
from prelude.base.types import error  #16 (line in Coconut source)
from prelude.Data.Monoid import Newtype  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import Sum  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import Product  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import Min  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import Max  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import Any  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import All  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import Endo  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import Dual  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import getSum  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import getProduct  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import getMin  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import getMax  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import getAny  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import getAll  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import appEndo  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Monoid import getDual  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.util import deriving  #36 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_First(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('getFirst',)  #39 (line in Coconut source)
        def __new__(cls, getFirst: '_coconut_typevar_A_0'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def getFirst(self) -> '_coconut_typevar_A_0':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_First(_coconut.typing.NamedTuple("First", [("getFirst", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class First(_coconut_data_fields_First[_coconut_typevar_A_0], Newtype, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
    """
    newtype First a = First {getFirst :: a}
    -- the Semigroup that keeps the leftmost value
    """  #43 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('getFirst',)  #39 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        getFirst: _coconut_typevar_A_0  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFirst,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    def __mappend__(self, other: First[_coconut_typevar_A_0]) -> First[_coconut_typevar_A_0]:  #44 (line in Coconut source)
        return self  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFirst',))  #44 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #47 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    class _coconut_data_fields_Last(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #47 (line in Coconut source)
        __match_args__ = ('getLast',)  #47 (line in Coconut source)
        def __new__(cls, getLast: '_coconut_typevar_A_1'):  #47 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def getLast(self) -> '_coconut_typevar_A_1':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    class _coconut_data_fields_Last(_coconut.typing.NamedTuple("Last", [("getLast", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #47 (line in Coconut source)
        __slots__ = ()  #47 (line in Coconut source)
class Last(_coconut_data_fields_Last[_coconut_typevar_A_1], Newtype, _coconut.typing.Generic[_coconut_typevar_A_1]):  #47 (line in Coconut source)
    """
    newtype Last a = Last {getLast :: a}
    -- the Semigroup that keeps the rightmost value
    """  #51 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('getLast',)  #47 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        getLast: _coconut_typevar_A_1  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLast,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

    def __mappend__(self, other: Last[_coconut_typevar_A_1]) -> Last[_coconut_typevar_A_1]:  #52 (line in Coconut source)
        return other  #52 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLast',))  #52 (line in Coconut source)

deriving("Read")(First, Last)  #55 (line in Coconut source)

getFirst = ((lambda _coconut_obj: _coconut_obj.getFirst) if TYPE_CHECKING else _coconut.operator.attrgetter("getFirst"))  #57 (line in Coconut source)
getLast = ((lambda _coconut_obj: _coconut_obj.getLast) if TYPE_CHECKING else _coconut.operator.attrgetter("getLast"))  #58 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def diff(x: T.Any) -> T.Any:  #61 (line in Coconut source)
    """
    diff :: Semigroup m => m -> Endo m
    diff = Endo . (<>)
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(Endo)(_coconut_partial(mappend, x))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diff)  #61 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def mtimesDefault(n: int, x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #69 (line in Coconut source)
    """
    mtimesDefault :: (Integral b, Monoid a) => b -> a -> a
    -- like stimes, but returns mempty for n == 0
    """  #73 (line in Coconut source)
    if n == 0:  #74 (line in Coconut source)
        from prelude.base.classes import mempty  #75 (line in Coconut source)
        from prelude.base.classes import asTypeOf  #75 (line in Coconut source)
        return _coconut_tail_call_of((asTypeOf))(mempty, x)  #76 (line in Coconut source)
    return _coconut_tail_call_of(stimes)(n, x)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mtimesDefault)  #69 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #94 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_fields_Arg(_coconut.typing.Tuple['_coconut_typevar_A_3', '_coconut_typevar_B_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3, _coconut_typevar_B_0]):  #81 (line in Coconut source)
        __match_args__ = ('arg', 'value')  #81 (line in Coconut source)
        def __new__(cls, arg: '_coconut_typevar_A_3', value: '_coconut_typevar_B_0'):  #81 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def arg(self) -> '_coconut_typevar_A_3':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def value(self) -> '_coconut_typevar_B_0':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    class _coconut_data_fields_Arg(_coconut.typing.NamedTuple("Arg", [("arg", '_coconut_typevar_A_3'), ("value", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_A_3, _coconut_typevar_B_0]):  #81 (line in Coconut source)
        __slots__ = ()  #81 (line in Coconut source)
@derive_data_methods  #80 (line in Coconut source)
class Arg(_coconut_data_fields_Arg[_coconut_typevar_A_3, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_3, _coconut_typevar_B_0]):  #81 (line in Coconut source)
    """
    data Arg a b = Arg a b
    -- a value b tagged with a key a; Args are compared (and hashed) by
    --  their keys alone, so minimum and maximum (or Min and Max) of Args
    --  find the value with the smallest or largest key
    """  #87 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('arg', 'value')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        arg: _coconut_typevar_A_3  #81 (line in Coconut source)
        value: _coconut_typevar_B_0  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arg, value,) = _coconut.data_field_getters(2)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  # type: ignore  #88 (line in Coconut source)
        return (isinstance)(other, Arg) and self.arg == other.arg  # type: ignore  #88 (line in Coconut source)


    def __hash__(self) -> int:  #90 (line in Coconut source)
        return hash(self.arg)  #90 (line in Coconut source)


    def __lt__(self, other: Arg[_coconut_typevar_A_3, _coconut_typevar_B_0]) -> bool:  # type: ignore  #92 (line in Coconut source)
        return self.arg < other.arg  # type: ignore  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> Arg[_coconut_typevar_A_3, _coconut_typevar_C_0]:  #94 (line in Coconut source)
        return _coconut_tail_call_of(Arg)(self.arg, func(self.value))  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arg', 'value'))  #94 (line in Coconut source)

deriving("Read")(Arg)  #97 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #99 (line in Coconut source)
if TYPE_CHECKING:  #99 (line in Coconut source)
    ArgMin = _coconut.TypeAliasType("ArgMin", 'Min[Arg[_coconut_typevar_A_4, _coconut_typevar_B_1]]', type_params=(_coconut_typevar_A_4, _coconut_typevar_B_1,))  # type: _coconut.typing.TypeAlias  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    ArgMin = _coconut_type_alias('ArgMin', 'Min[Arg[_coconut_typevar_A_4, _coconut_typevar_B_1]]', _coconut.globals(), None, None, (_coconut_typevar_A_4, _coconut_typevar_B_1,))  #99 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #100 (line in Coconut source)
if TYPE_CHECKING:  #100 (line in Coconut source)
    ArgMax = _coconut.TypeAliasType("ArgMax", 'Max[Arg[_coconut_typevar_A_5, _coconut_typevar_B_2]]', type_params=(_coconut_typevar_A_5, _coconut_typevar_B_2,))  # type: _coconut.typing.TypeAlias  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    ArgMax = _coconut_type_alias('ArgMax', 'Max[Arg[_coconut_typevar_A_5, _coconut_typevar_B_2]]', _coconut.globals(), None, None, (_coconut_typevar_A_5, _coconut_typevar_B_2,))  #100 (line in Coconut source)



_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #103 (line in Coconut source)
if TYPE_CHECKING:  #103 (line in Coconut source)
    class _coconut_data_fields_WrappedMonoid(_coconut.typing.Tuple['_coconut_typevar_M_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0]):  #103 (line in Coconut source)
        __match_args__ = ('unwrapMonoid',)  #103 (line in Coconut source)
        def __new__(cls, unwrapMonoid: '_coconut_typevar_M_0'):  #103 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #103 (line in Coconut source)
        @_coconut.property  #103 (line in Coconut source)
        def unwrapMonoid(self) -> '_coconut_typevar_M_0':  #103 (line in Coconut source)
            raise _coconut.NotImplementedError()  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    class _coconut_data_fields_WrappedMonoid(_coconut.typing.NamedTuple("WrappedMonoid", [("unwrapMonoid", '_coconut_typevar_M_0')]), _coconut.typing.Generic[_coconut_typevar_M_0]):  #103 (line in Coconut source)
        __slots__ = ()  #103 (line in Coconut source)
class WrappedMonoid(_coconut_data_fields_WrappedMonoid[_coconut_typevar_M_0], Newtype, _coconut.typing.Generic[_coconut_typevar_M_0]):  #103 (line in Coconut source)
    """
    newtype WrappedMonoid m = WrapMonoid {unwrapMonoid :: m}
    -- a Monoid used as a Semigroup
    """  #107 (line in Coconut source)

    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('unwrapMonoid',)  #103 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        unwrapMonoid: _coconut_typevar_M_0  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapMonoid,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)

    def __mappend__(self, other: WrappedMonoid[_coconut_typevar_M_0]) -> WrappedMonoid[_coconut_typevar_M_0]:  #109 (line in Coconut source)
        return WrappedMonoid(mappend(self.unwrapMonoid, other.unwrapMonoid))  #110 (line in Coconut source)


    @staticmethod  #112 (line in Coconut source)
    def __mempty__() -> WrappedMonoid[T.Any]:  #113 (line in Coconut source)
        return WrappedMonoid(mempty)  #113 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapMonoid',))  #113 (line in Coconut source)

WrapMonoid = WrappedMonoid  #116 (line in Coconut source)
unwrapMonoid = ((lambda _coconut_obj: _coconut_obj.unwrapMonoid) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapMonoid"))  #117 (line in Coconut source)


if TYPE_CHECKING:  #120 (line in Coconut source)
    def cycle1(x: T.Any) -> T.Any:  #120 (line in Coconut source)
        """
    cycle1 :: Semigroup m => m -> m
    -- x <> x <> x <> …: an infinite (lazy) iterator for a list, and
    --  NonTermination for anything else, which can't be infinite
    """  #120 (line in Coconut source)

        _coconut_case_item_0 = x  #127 (line in Coconut source)
        if _coconut.bool():  #127 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_sentinel  #127 (line in Coconut source)
            return cycle(_coconut_case_xs_0)  #127 (line in Coconut source)
        _coconut_case_item_1 = x  #128 (line in Coconut source)
        if _coconut.bool():  #128 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #128 (line in Coconut source)
            return cycle(_coconut_case_xs_1)  #128 (line in Coconut source)
        raise NonTermination()  #130 (line in Coconut source)


else:  #120 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'T.Any', "return": 'T.Any'})  #120 (line in Coconut source)
    def cycle1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
        """
    cycle1 :: Semigroup m => m -> m
    -- x <> x <> x <> …: an infinite (lazy) iterator for a list, and
    --  NonTermination for anything else, which can't be infinite
    """  #120 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #120 (line in Coconut source)
        if not _coconut_match_check_0:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #127 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, (list, str)):  #127 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_0  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #127 (line in Coconut source)

                return cycle(xs)  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #128 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_1):  #128 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #128 (line in Coconut source)

                return cycle(xs)  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)

                raise NonTermination()  #130 (line in Coconut source)



        if _coconut_match_check_0 is False:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cycle1:', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)




_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def stimesMonoid(n: int, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #133 (line in Coconut source)
    """
    stimesMonoid :: (Integral b, Monoid a) => b -> a -> a
    -- stimes, with stimes 0 x = mempty
    """  #137 (line in Coconut source)
    if n == 0:  #138 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(x)  #138 (line in Coconut source)
    return _coconut_tail_call_of(stimes)(n, x)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimesMonoid)  #133 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def stimesIdempotent(n: int, x: _coconut_typevar_A_7) -> _coconut_typevar_A_7:  #141 (line in Coconut source)
    """
    stimesIdempotent :: Integral b => b -> a -> a
    -- stimes for an idempotent semigroup (x <> x == x), which is just x
    """  #145 (line in Coconut source)
    if n > 0:  #146 (line in Coconut source)
        return x  #146 (line in Coconut source)
    return _coconut_tail_call_of(error)("stimesIdempotent: positive multiplier expected")  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimesIdempotent)  #141 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def stimesIdempotentMonoid(n: int, x: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #149 (line in Coconut source)
    """
    stimesIdempotentMonoid :: (Integral b, Monoid a) => b -> a -> a
    -- stimesIdempotent, with stimes 0 x = mempty
    """  #153 (line in Coconut source)
    if n == 0:  #154 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(x)  #154 (line in Coconut source)
    return _coconut_tail_call_of(stimesIdempotent)(n, x)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimesIdempotentMonoid)  #149 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "Arg",  #158 (line in Coconut source)
    "ArgMin",  #159 (line in Coconut source)
    "ArgMax",  #160 (line in Coconut source)
    "WrappedMonoid",  #161 (line in Coconut source)
    "WrapMonoid",  #162 (line in Coconut source)
    "unwrapMonoid",  #163 (line in Coconut source)
    "cycle1",  #164 (line in Coconut source)
    "stimesMonoid",  #165 (line in Coconut source)
    "stimesIdempotent",  #166 (line in Coconut source)
    "mappend",  #167 (line in Coconut source)
    "sconcat",  #168 (line in Coconut source)
    "stimes",  #169 (line in Coconut source)
    "Sum",  #170 (line in Coconut source)
    "Product",  #171 (line in Coconut source)
    "Min",  #172 (line in Coconut source)
    "Max",  #173 (line in Coconut source)
    "Any",  #174 (line in Coconut source)
    "All",  #175 (line in Coconut source)
    "First",  #176 (line in Coconut source)
    "Last",  #177 (line in Coconut source)
    "Endo",  #178 (line in Coconut source)
    "Dual",  #179 (line in Coconut source)
    "getSum",  #180 (line in Coconut source)
    "getProduct",  #181 (line in Coconut source)
    "getMin",  #182 (line in Coconut source)
    "getMax",  #183 (line in Coconut source)
    "getAny",  #184 (line in Coconut source)
    "getAll",  #185 (line in Coconut source)
    "getFirst",  #186 (line in Coconut source)
    "getLast",  #187 (line in Coconut source)
    "appEndo",  #188 (line in Coconut source)
    "getDual",  #189 (line in Coconut source)
    "diff",  #190 (line in Coconut source)
    "mtimesDefault",  #191 (line in Coconut source)
    "stimesIdempotentMonoid"]  #192 (line in Coconut source)
