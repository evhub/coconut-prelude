#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2b3bc442

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/base/types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haskell's basic data types (Bool, Maybe, Either, Ordering, tuples),
the Eq and Ord type classes, and basic combinators.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import bot  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.util import deriving  #14 (line in Coconut source)


# Bool:

Bool = bool  #19 (line in Coconut source)


def not_(x: bool) -> bool:  #22 (line in Coconut source)
    """
    not_ :: Bool -> Bool
    not_ = not
    """  #26 (line in Coconut source)
    return not x  #27 (line in Coconut source)


#: otherwise :: Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(not_)  #22 (line in Coconut source)


otherwise: bool = True  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)


# Eq and Ord:


class Eq(T.Protocol):  #37 (line in Coconut source)
    """
    class Eq a where
        (==), (/=) :: a -> a -> Bool
    -- Eq is just Python's __eq__ and __ne__
    """  #42 (line in Coconut source)
    def __eq__(self, other: T.Any, /) -> bool:  #43 (line in Coconut source)
        return bot  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)

class Ord(Eq, T.Protocol):  #46 (line in Coconut source)
    """
    class Eq a => Ord a where
        compare :: a -> a -> Ordering
        (<), (<=), (>), (>=) :: a -> a -> Bool
        max, min :: a -> a -> a
    -- Ord is just Python's __lt__, __le__, __gt__, and __ge__
    """  #53 (line in Coconut source)
    def __lt__(self, other: T.Any, /) -> bool:  #54 (line in Coconut source)
        return bot  #54 (line in Coconut source)

    def __le__(self, other: T.Any, /) -> bool:  #55 (line in Coconut source)
        return bot  #55 (line in Coconut source)

    def __gt__(self, other: T.Any, /) -> bool:  #56 (line in Coconut source)
        return bot  #56 (line in Coconut source)

    def __ge__(self, other: T.Any, /) -> bool:  #57 (line in Coconut source)
        return bot  #57 (line in Coconut source)


# Ordering:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #57 (line in Coconut source)

class _coconut_union_Ordering(_coconut.union_base):  #63 (line in Coconut source)
    """
    data Ordering = LT | EQ | GT
        deriving (Eq, Ord, Enum, Bounded, Show, Read)
    -- the canonical instances are lt, eq, and gt
    """  #68 (line in Coconut source)

    __slots__ = ()  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _coconut_union_variants = ('LT', 'EQ', 'GT')  #63 (line in Coconut source)

    @staticmethod  #79 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def __mempty__() -> Ordering:  #80 (line in Coconut source)
        return _coconut_tail_call(EQ)  #80 (line in Coconut source)


    def __mappend__(self: Ordering, other: Ordering) -> Ordering:  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)
        return other if (isinstance)(self, EQ) else self  # type: ignore  #83 (line in Coconut source)



_coconut_union_Ordering.__name__ = _coconut_union_Ordering.__qualname__ = _coconut_py_str('Ordering')  #63 (line in Coconut source)
class LT(_coconut_union_Ordering, _coconut.collections.namedtuple("LT", ()), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ()  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

    def __bool__(self) -> bool:  #71 (line in Coconut source)
        return True  #71 (line in Coconut source)


class EQ(_coconut_union_Ordering, _coconut.collections.namedtuple("EQ", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)


class GT(_coconut_union_Ordering, _coconut.collections.namedtuple("GT", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

    def __bool__(self) -> bool:  #76 (line in Coconut source)
        return True  #76 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    Ordering = LT | EQ | GT  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    Ordering = _coconut_union_Ordering  #63 (line in Coconut source)

deriving(Ord, "Enum", "Bounded", "Read")(Ordering)  #86 (line in Coconut source)

lt: Ordering = LT()  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
eq: Ordering = EQ()  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
gt: Ordering = GT()  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", bound='Ord', infer_variance=True)  #93 (line in Coconut source)
    def compare(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> Ordering:  #93 (line in Coconut source)
        """
    compare :: Ord a => a -> a -> Ordering
    """  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_mark_as_match  #93 (line in Coconut source)
    def compare(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    compare :: Ord a => a -> a -> Ordering
    """  #93 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #93 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #93 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #93 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #93 (line in Coconut source)
        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #98 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                x = _coconut_sentinel  #98 (line in Coconut source)
                y = _coconut_sentinel  #98 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #98 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #98 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #98 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #98 (line in Coconut source)
                    x = _coconut_match_set_name_x  #98 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #98 (line in Coconut source)
                    y = _coconut_match_set_name_y  #98 (line in Coconut source)
            if _coconut_match_check_0 and not (x == y):  #98 (line in Coconut source)
                _coconut_match_check_0 = False  #98 (line in Coconut source)

            if _coconut_match_check_0:  #98 (line in Coconut source)

                    if TYPE_CHECKING:  #98 (line in Coconut source)
                        assert x == y  #98 (line in Coconut source)
                    return eq  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #99 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #99 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                x = _coconut_sentinel  #99 (line in Coconut source)
                y = _coconut_sentinel  #99 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #99 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #99 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #99 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #99 (line in Coconut source)
                    x = _coconut_match_set_name_x  #99 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #99 (line in Coconut source)
                    y = _coconut_match_set_name_y  #99 (line in Coconut source)
            if _coconut_match_check_0 and not (x < y):  #99 (line in Coconut source)
                _coconut_match_check_0 = False  #99 (line in Coconut source)

            if _coconut_match_check_0:  #99 (line in Coconut source)

                    if TYPE_CHECKING:  #99 (line in Coconut source)
                        assert x < y  #99 (line in Coconut source)
                    return lt  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #100 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 2:  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_0 = True  #100 (line in Coconut source)

            if _coconut_match_check_0:  #100 (line in Coconut source)

                    return gt  #100 (line in Coconut source)



        if _coconut_match_check_0 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def compare[A <: Ord]:', _coconut_match_args)  #93 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", bound='Ord', infer_variance=True)  #103 (line in Coconut source)

def max(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #103 (line in Coconut source)
    """
    max :: Ord a => a -> a -> a
    -- unlike Python's max, max takes exactly two arguments
    --  (see maximum for the maximum of a Foldable)
    """  #108 (line in Coconut source)
    return y if x <= y else x  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(max)  #103 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", bound='Ord', infer_variance=True)  #112 (line in Coconut source)

def min(x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #112 (line in Coconut source)
    """
    min :: Ord a => a -> a -> a
    -- unlike Python's min, min takes exactly two arguments
    --  (see minimum for the minimum of a Foldable)
    """  #117 (line in Coconut source)
    return x if x <= y else y  #118 (line in Coconut source)


# Maybe:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(min)  #112 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #146 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #150 (line in Coconut source)
class _coconut_union_Maybe(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_3]):  #124 (line in Coconut source)
    """
    data Maybe a = Nothing | Just a
        deriving (Eq, Ord, Show, Read)
    -- the canonical instance of Nothing is nothing
    """  #129 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        _coconut_union_variants = ('Nothing', 'Just')  #124 (line in Coconut source)

    @staticmethod  #134 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def __pure__(x: T.Any) -> Maybe[T.Any]:  #135 (line in Coconut source)
        return _coconut_tail_call(Just, x)  #135 (line in Coconut source)


    @staticmethod  #137 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def __fail__(msg: str) -> Maybe[T.Any]:  #138 (line in Coconut source)
        return _coconut_tail_call(Nothing)  #138 (line in Coconut source)


    @staticmethod  #140 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def __mempty__() -> Maybe[T.Any]:  #141 (line in Coconut source)
        return _coconut_tail_call(Nothing)  #141 (line in Coconut source)


    @staticmethod  #143 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def __empty__() -> Maybe[T.Any]:  #144 (line in Coconut source)
        return _coconut_tail_call(Nothing)  #144 (line in Coconut source)


    @_coconut_tco  #146 (line in Coconut source)
    def __fmap__(self: Maybe[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0]) -> Maybe[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #146 (line in Coconut source)
        _coconut_case_match_to_0 = self  #146 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
        if TYPE_CHECKING:  #147 (line in Coconut source)
            x = _coconut_sentinel  #147 (line in Coconut source)
        _coconut_match_temp_4 = Just  #147 (line in Coconut source)
        _coconut_match_temp_5 = _coconut.getattr(_coconut_match_temp_4, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_4)  #147 (line in Coconut source)
        _coconut_case_match_check_0 = True  #147 (line in Coconut source)
        if _coconut_case_match_check_0:  #147 (line in Coconut source)
            _coconut_case_match_check_0 = False  #147 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #147 (line in Coconut source)
                if (_coconut_match_temp_5) and (_coconut.isinstance(_coconut_case_match_to_0, Just)):  #147 (line in Coconut source)
                    if TYPE_CHECKING:  #147 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_case_match_to_0  #147 (line in Coconut source)
                    else:  #147 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #147 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_6) >= 1:  #147 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #147 (line in Coconut source)
                        _coconut_match_temp_7 = (_coconut.len(_coconut_match_temp_6) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_6) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_6[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_6) == 1  #147 (line in Coconut source)
                        if _coconut_match_temp_7:  #147 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_case_match_check_0:  #147 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #147 (line in Coconut source)
                        x = _coconut_match_set_name_x  #147 (line in Coconut source)

            if not _coconut_case_match_check_0:  #147 (line in Coconut source)
                if (not _coconut_match_temp_5) and (_coconut.isinstance(_coconut_case_match_to_0, Just)):  #147 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_self_match(Just, _coconut_case_match_to_0)  # type: _coconut.bool  #147 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_case_match_check_0:  #147 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #147 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #147 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #147 (line in Coconut source)
                        if _coconut_match_temp_8:  #147 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_0  #147 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                        if _coconut_case_match_check_0:  #147 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #147 (line in Coconut source)
                                x = _coconut_match_set_name_x  #147 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #147 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #147 (line in Coconut source)
                        if not _coconut_match_temp_8:  #147 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #147 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_9, _coconut.tuple):  #147 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #147 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_9) < 1:  #147 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_9),))  #147 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_9[0], _coconut_sentinel)  #147 (line in Coconut source)
                            if _coconut_match_temp_10 is not _coconut_sentinel:  #147 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_10  #147 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                        if _coconut_case_match_check_0:  #147 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #147 (line in Coconut source)
                                x = _coconut_match_set_name_x  #147 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
            return _coconut_tail_call(Just, func(x))  #147 (line in Coconut source)
        return _coconut_tail_call(Nothing)  #148 (line in Coconut source)


    @_coconut_tco  #150 (line in Coconut source)
    def __bind__(self: Maybe[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Maybe[_coconut_typevar_B_1]]) -> Maybe[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #150 (line in Coconut source)
        _coconut_case_match_to_1 = self  #150 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #151 (line in Coconut source)
        if TYPE_CHECKING:  #151 (line in Coconut source)
            x = _coconut_sentinel  #151 (line in Coconut source)
        _coconut_match_temp_11 = Just  #151 (line in Coconut source)
        _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #151 (line in Coconut source)
        _coconut_case_match_check_1 = True  #151 (line in Coconut source)
        if _coconut_case_match_check_1:  #151 (line in Coconut source)
            _coconut_case_match_check_1 = False  #151 (line in Coconut source)
            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #151 (line in Coconut source)
                if (_coconut_match_temp_12) and (_coconut.isinstance(_coconut_case_match_to_1, Just)):  #151 (line in Coconut source)
                    if TYPE_CHECKING:  #151 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_case_match_to_1  #151 (line in Coconut source)
                    else:  #151 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #151 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_13) >= 1:  #151 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #151 (line in Coconut source)
                        _coconut_match_temp_14 = (_coconut.len(_coconut_match_temp_13) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_13) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_13[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_13) == 1  #151 (line in Coconut source)
                        if _coconut_match_temp_14:  #151 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #151 (line in Coconut source)
                if _coconut_case_match_check_1:  #151 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #151 (line in Coconut source)
                        x = _coconut_match_set_name_x  #151 (line in Coconut source)

            if not _coconut_case_match_check_1:  #151 (line in Coconut source)
                if (not _coconut_match_temp_12) and (_coconut.isinstance(_coconut_case_match_to_1, Just)):  #151 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_self_match(Just, _coconut_case_match_to_1)  # type: _coconut.bool  #151 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #151 (line in Coconut source)
                if _coconut_case_match_check_1:  #151 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #151 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #151 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #151 (line in Coconut source)
                        if _coconut_match_temp_15:  #151 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_1  #151 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #151 (line in Coconut source)
                        if _coconut_case_match_check_1:  #151 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #151 (line in Coconut source)
                                x = _coconut_match_set_name_x  #151 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #151 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #151 (line in Coconut source)
                        if not _coconut_match_temp_15:  #151 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #151 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple):  #151 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #151 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_16) < 1:  #151 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_16),))  #151 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_16[0], _coconut_sentinel)  #151 (line in Coconut source)
                            if _coconut_match_temp_17 is not _coconut_sentinel:  #151 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_17  #151 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #151 (line in Coconut source)
                        if _coconut_case_match_check_1:  #151 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #151 (line in Coconut source)
                                x = _coconut_match_set_name_x  #151 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #151 (line in Coconut source)
            return _coconut_tail_call(func, x)  #151 (line in Coconut source)
        return _coconut_tail_call(Nothing)  #152 (line in Coconut source)


    @_coconut_tco  #154 (line in Coconut source)
    def __mappend__(self: Maybe[_coconut_typevar_A_3], other: T.Any) -> Maybe[_coconut_typevar_A_3]:  # pyright: ignore[reportGeneralTypeIssues]  #154 (line in Coconut source)
        _coconut_case_match_to_2 = (self, other)  #154 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_match_temp_18 = False  #155 (line in Coconut source)
        if TYPE_CHECKING:  #155 (line in Coconut source)
            x = _coconut_sentinel  #155 (line in Coconut source)
            y = _coconut_sentinel  #155 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #155 (line in Coconut source)
            _coconut_match_temp_18 = _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)  #155 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_case_match_to_2[0]  #155 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_case_match_to_2[1]  #155 (line in Coconut source)
            _coconut_match_temp_21 = Just  #155 (line in Coconut source)
            _coconut_match_temp_22 = _coconut.getattr(_coconut_match_temp_21, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_21)  #155 (line in Coconut source)
            _coconut_match_temp_23 = Just  #155 (line in Coconut source)
            _coconut_match_temp_24 = _coconut.getattr(_coconut_match_temp_23, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_23)  #155 (line in Coconut source)
            _coconut_case_match_check_2 = True  #155 (line in Coconut source)
        if _coconut_case_match_check_2:  #155 (line in Coconut source)
            _coconut_case_match_check_2 = False  #155 (line in Coconut source)
            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #155 (line in Coconut source)
                if (_coconut_match_temp_22) and (_coconut.isinstance(_coconut_match_temp_19, Just)):  #155 (line in Coconut source)
                    if TYPE_CHECKING:  #155 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_19  #155 (line in Coconut source)
                    else:  #155 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_tuple_getitem(_coconut_match_temp_19, _coconut_all_fields)  #155 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_25) >= 1:  #155 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25[0]  #155 (line in Coconut source)
                        _coconut_match_temp_26 = (_coconut.len(_coconut_match_temp_25) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_25) <= _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_19, "_coconut_data_defaults", {}) and _coconut_match_temp_25[i] == _coconut.getattr(_coconut_match_temp_19, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_19, "__match_args__") else _coconut.len(_coconut_match_temp_25) == 1  #155 (line in Coconut source)
                        if _coconut_match_temp_26:  #155 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #155 (line in Coconut source)
                if _coconut_case_match_check_2:  #155 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #155 (line in Coconut source)
                        x = _coconut_match_set_name_x  #155 (line in Coconut source)

            if not _coconut_case_match_check_2:  #155 (line in Coconut source)
                if (not _coconut_match_temp_22) and (_coconut.isinstance(_coconut_match_temp_19, Just)):  #155 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_self_match(Just, _coconut_match_temp_19)  # type: _coconut.bool  #155 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #155 (line in Coconut source)
                if _coconut_case_match_check_2:  #155 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #155 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #155 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #155 (line in Coconut source)
                        if _coconut_match_temp_27:  #155 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_19  #155 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #155 (line in Coconut source)
                        if _coconut_case_match_check_2:  #155 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #155 (line in Coconut source)
                                x = _coconut_match_set_name_x  #155 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #155 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #155 (line in Coconut source)
                        if not _coconut_match_temp_27:  #155 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #155 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_28, _coconut.tuple):  #155 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #155 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_28) < 1:  #155 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_28),))  #155 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut.getattr(_coconut_match_temp_19, _coconut_match_temp_28[0], _coconut_sentinel)  #155 (line in Coconut source)
                            if _coconut_match_temp_29 is not _coconut_sentinel:  #155 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_29  #155 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #155 (line in Coconut source)
                        if _coconut_case_match_check_2:  #155 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #155 (line in Coconut source)
                                x = _coconut_match_set_name_x  #155 (line in Coconut source)




        if _coconut_case_match_check_2:  #155 (line in Coconut source)
            _coconut_case_match_check_2 = False  #155 (line in Coconut source)
            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #155 (line in Coconut source)
                if (_coconut_match_temp_24) and (_coconut.isinstance(_coconut_match_temp_20, Just)):  #155 (line in Coconut source)
                    if TYPE_CHECKING:  #155 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_20  #155 (line in Coconut source)
                    else:  #155 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_tuple_getitem(_coconut_match_temp_20, _coconut_all_fields)  #155 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_30) >= 1:  #155 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_30[0]  #155 (line in Coconut source)
                        _coconut_match_temp_31 = (_coconut.len(_coconut_match_temp_30) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_20, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_30) <= _coconut.len(_coconut.getattr(_coconut_match_temp_20, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_20, "_coconut_data_defaults", {}) and _coconut_match_temp_30[i] == _coconut.getattr(_coconut_match_temp_20, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_20, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_20, "__match_args__") else _coconut.len(_coconut_match_temp_30) == 1  #155 (line in Coconut source)
                        if _coconut_match_temp_31:  #155 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #155 (line in Coconut source)
                if _coconut_case_match_check_2:  #155 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #155 (line in Coconut source)
                        y = _coconut_match_set_name_y  #155 (line in Coconut source)

            if not _coconut_case_match_check_2:  #155 (line in Coconut source)
                if (not _coconut_match_temp_24) and (_coconut.isinstance(_coconut_match_temp_20, Just)):  #155 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_self_match(Just, _coconut_match_temp_20)  # type: _coconut.bool  #155 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #155 (line in Coconut source)
                if _coconut_case_match_check_2:  #155 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #155 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #155 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #155 (line in Coconut source)
                        if _coconut_match_temp_32:  #155 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_20  #155 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #155 (line in Coconut source)
                        if _coconut_case_match_check_2:  #155 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #155 (line in Coconut source)
                                y = _coconut_match_set_name_y  #155 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #155 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #155 (line in Coconut source)
                        if not _coconut_match_temp_32:  #155 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #155 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_33, _coconut.tuple):  #155 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #155 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_33) < 1:  #155 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_33),))  #155 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut.getattr(_coconut_match_temp_20, _coconut_match_temp_33[0], _coconut_sentinel)  #155 (line in Coconut source)
                            if _coconut_match_temp_34 is not _coconut_sentinel:  #155 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_34  #155 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #155 (line in Coconut source)
                        if _coconut_case_match_check_2:  #155 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #155 (line in Coconut source)
                                y = _coconut_match_set_name_y  #155 (line in Coconut source)




        if _coconut_case_match_check_2 and (_coconut_match_temp_18):  #155 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(x), Just(y)) = Just(mappend(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #155 (line in Coconut source)
            return _coconut_tail_call(Just, mappend(x, y))  #155 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  # type: ignore  #156 (line in Coconut source)
            _coconut_match_temp_35 = False  # type: ignore  #156 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  # type: ignore  #156 (line in Coconut source)
                _coconut_match_temp_35 = _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)  # type: ignore  #156 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_case_match_to_2[0]  # type: ignore  #156 (line in Coconut source)
                _coconut_match_temp_37 = Just  # type: ignore  #156 (line in Coconut source)
                _coconut_match_temp_38 = _coconut.getattr(_coconut_match_temp_37, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_37)  # type: ignore  #156 (line in Coconut source)
                _coconut_case_match_check_2 = True  # type: ignore  #156 (line in Coconut source)
            if _coconut_case_match_check_2:  # type: ignore  #156 (line in Coconut source)
                _coconut_case_match_check_2 = False  # type: ignore  #156 (line in Coconut source)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  # type: ignore  #156 (line in Coconut source)
                    if (_coconut_match_temp_38) and (_coconut.isinstance(_coconut_match_temp_36, Just)):  # type: ignore  #156 (line in Coconut source)
                        if TYPE_CHECKING:  # type: ignore  #156 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_temp_36  # type: ignore  #156 (line in Coconut source)
                        else:  # type: ignore  #156 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_tuple_getitem(_coconut_match_temp_36, _coconut_all_fields)  # type: ignore  #156 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_39) >= 1:  # type: ignore  #156 (line in Coconut source)
                            _coconut_match_temp_40 = (_coconut.len(_coconut_match_temp_39) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_36, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_39) <= _coconut.len(_coconut.getattr(_coconut_match_temp_36, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_36, "_coconut_data_defaults", {}) and _coconut_match_temp_39[i] == _coconut.getattr(_coconut_match_temp_36, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_36, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_36, "__match_args__") else _coconut.len(_coconut_match_temp_39) == 1  # type: ignore  #156 (line in Coconut source)
                            if _coconut_match_temp_40:  # type: ignore  #156 (line in Coconut source)
                                _coconut_case_match_check_2 = True  # type: ignore  #156 (line in Coconut source)

                if not _coconut_case_match_check_2:  # type: ignore  #156 (line in Coconut source)
                    if (not _coconut_match_temp_38) and (_coconut.isinstance(_coconut_match_temp_36, Just)):  # type: ignore  #156 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_self_match(Just, _coconut_match_temp_36)  # type: _coconut.bool  # type: ignore  #156 (line in Coconut source)
                        _coconut_case_match_check_2 = True  # type: ignore  #156 (line in Coconut source)
                    if _coconut_case_match_check_2:  # type: ignore  #156 (line in Coconut source)
                        _coconut_case_match_check_2 = False  # type: ignore  #156 (line in Coconut source)
                        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  # type: ignore  #156 (line in Coconut source)
                            if _coconut_match_temp_41:  # type: ignore  #156 (line in Coconut source)
                                _coconut_case_match_check_2 = True  # type: ignore  #156 (line in Coconut source)

                        if not _coconut_case_match_check_2:  # type: ignore  #156 (line in Coconut source)
                            if not _coconut_match_temp_41:  # type: ignore  #156 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  # type: ignore  #156 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_42, _coconut.tuple):  # type: ignore  #156 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  # type: ignore  #156 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_42) < 1:  # type: ignore  #156 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_42),))  # type: ignore  #156 (line in Coconut source)
                                _coconut_match_temp_43 = _coconut.getattr(_coconut_match_temp_36, _coconut_match_temp_42[0], _coconut_sentinel)  # type: ignore  #156 (line in Coconut source)
                                if _coconut_match_temp_43 is not _coconut_sentinel:  # type: ignore  #156 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  # type: ignore  #156 (line in Coconut source)




            if _coconut_case_match_check_2 and (_coconut_match_temp_35):  # type: ignore  #156 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(_), _) = self  # type: ignore\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #156 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  # type: ignore  #156 (line in Coconut source)
                return self  # type: ignore  #156 (line in Coconut source)
        return other  #157 (line in Coconut source)


    def __alt__(self: Maybe[_coconut_typevar_A_3], other: T.Any) -> Maybe[_coconut_typevar_A_3]:  # pyright: ignore[reportGeneralTypeIssues]  #159 (line in Coconut source)
        return self if (isinstance)(self, Just) else other  # type: ignore  #160 (line in Coconut source)


    @_coconut_tco  #162 (line in Coconut source)
    def __traverse__(self: Maybe[_coconut_typevar_A_3], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #162 (line in Coconut source)
        _coconut_case_match_to_3 = self  #162 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #163 (line in Coconut source)
        if TYPE_CHECKING:  #163 (line in Coconut source)
            x = _coconut_sentinel  #163 (line in Coconut source)
        _coconut_match_temp_44 = Just  #163 (line in Coconut source)
        _coconut_match_temp_45 = _coconut.getattr(_coconut_match_temp_44, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_44)  #163 (line in Coconut source)
        _coconut_case_match_check_3 = True  #163 (line in Coconut source)
        if _coconut_case_match_check_3:  #163 (line in Coconut source)
            _coconut_case_match_check_3 = False  #163 (line in Coconut source)
            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #163 (line in Coconut source)
                if (_coconut_match_temp_45) and (_coconut.isinstance(_coconut_case_match_to_3, Just)):  #163 (line in Coconut source)
                    if TYPE_CHECKING:  #163 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_case_match_to_3  #163 (line in Coconut source)
                    else:  #163 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #163 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_46) >= 1:  #163 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_46[0]  #163 (line in Coconut source)
                        _coconut_match_temp_47 = (_coconut.len(_coconut_match_temp_46) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_46) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_46[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_46) == 1  #163 (line in Coconut source)
                        if _coconut_match_temp_47:  #163 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #163 (line in Coconut source)
                if _coconut_case_match_check_3:  #163 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #163 (line in Coconut source)
                        x = _coconut_match_set_name_x  #163 (line in Coconut source)

            if not _coconut_case_match_check_3:  #163 (line in Coconut source)
                if (not _coconut_match_temp_45) and (_coconut.isinstance(_coconut_case_match_to_3, Just)):  #163 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_self_match(Just, _coconut_case_match_to_3)  # type: _coconut.bool  #163 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #163 (line in Coconut source)
                if _coconut_case_match_check_3:  #163 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #163 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #163 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #163 (line in Coconut source)
                        if _coconut_match_temp_48:  #163 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_3  #163 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #163 (line in Coconut source)
                        if _coconut_case_match_check_3:  #163 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #163 (line in Coconut source)
                                x = _coconut_match_set_name_x  #163 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #163 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #163 (line in Coconut source)
                        if not _coconut_match_temp_48:  #163 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #163 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_49, _coconut.tuple):  #163 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #163 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_49) < 1:  #163 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_49),))  #163 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_49[0], _coconut_sentinel)  #163 (line in Coconut source)
                            if _coconut_match_temp_50 is not _coconut_sentinel:  #163 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_50  #163 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #163 (line in Coconut source)
                        if _coconut_case_match_check_3:  #163 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #163 (line in Coconut source)
                                x = _coconut_match_set_name_x  #163 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #163 (line in Coconut source)
            return fmap(Just, func(x))  #163 (line in Coconut source)
        return _coconut_tail_call(pure, self)  #164 (line in Coconut source)



_coconut_union_Maybe.__name__ = _coconut_union_Maybe.__qualname__ = _coconut_py_str('Maybe')  #124 (line in Coconut source)
class Nothing(_coconut_union_Maybe[_coconut_typevar_A_3], _coconut.collections.namedtuple("Nothing", ()), _coconut.union_variant):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ()  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)

if TYPE_CHECKING:  #131 (line in Coconut source)
    class _coconut_data_fields_Just(_coconut.typing.Tuple['_coconut_typevar_A_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #131 (line in Coconut source)
        __match_args__ = ('x',)  #131 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_3'):  #131 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #131 (line in Coconut source)
        @_coconut.property  #131 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_3':  #131 (line in Coconut source)
            raise _coconut.NotImplementedError()  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    class _coconut_data_fields_Just(_coconut.typing.NamedTuple("Just", [("x", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #131 (line in Coconut source)
        __slots__ = ()  #131 (line in Coconut source)
class Just(_coconut_union_Maybe[_coconut_typevar_A_3], _coconut_data_fields_Just[_coconut_typevar_A_3], _coconut.union_variant):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('x',)  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)


if TYPE_CHECKING:  #124 (line in Coconut source)
    Maybe = _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]]  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    Maybe = _coconut_union_Maybe  #124 (line in Coconut source)

deriving(Ord, "Read")(Maybe)  #167 (line in Coconut source)

nothing: Maybe[T.Any] = Nothing()  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)


if TYPE_CHECKING:  #172 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #172 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def maybe(default: _coconut_typevar_B_2, func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2], m: Maybe[_coconut_typevar_A_4]) -> _coconut_typevar_B_2:  #172 (line in Coconut source)
        """
    maybe :: b -> (a -> b) -> Maybe a -> b
    """  #172 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #172 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(default: _coconut_typevar_B_2, func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2], m: Maybe[_coconut_typevar_A_4]) -> None:  #172 (line in Coconut source)
        if _coconut.isinstance(m, Nothing):  #172 (line in Coconut source)
            pass  #172 (line in Coconut source)
        elif _coconut.isinstance(m, Just):  #172 (line in Coconut source)
            pass  #172 (line in Coconut source)
        else:  #172 (line in Coconut source)
            _coconut.match_must_be_total(m)  #172 (line in Coconut source)

else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_mark_as_match  #175 (line in Coconut source)
    def maybe(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
        """
    maybe :: b -> (a -> b) -> Maybe a -> b
    """  #172 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #172 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #172 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #172 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #172 (line in Coconut source)
        if not _coconut_match_check_1:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #177 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_sentinel  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                default = _coconut_sentinel  #177 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 3) and ("default" not in _coconut_match_kwargs):  #177 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("default")  #177 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2]  #177 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_51  #177 (line in Coconut source)
                _coconut_match_temp_53 = Nothing  #177 (line in Coconut source)
                _coconut_match_temp_54 = _coconut.getattr(_coconut_match_temp_53, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_53)  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_1 = True  #177 (line in Coconut source)
            if _coconut_match_check_1:  #177 (line in Coconut source)
                _coconut_match_check_1 = False  #177 (line in Coconut source)
                if not _coconut_match_check_1:  #177 (line in Coconut source)
                    if (_coconut_match_temp_54) and (_coconut.isinstance(_coconut_match_temp_52, Nothing)):  #177 (line in Coconut source)
                        _coconut_match_temp_55 = (_coconut_tuple_len(_coconut_match_temp_52) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_52, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_52) <= _coconut.len(_coconut.getattr(_coconut_match_temp_52, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_52, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_52, i) == _coconut.getattr(_coconut_match_temp_52, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_52, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_52, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_52) == 0  #177 (line in Coconut source)
                        if _coconut_match_temp_55:  #177 (line in Coconut source)
                            _coconut_match_check_1 = True  #177 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #177 (line in Coconut source)
                    if (not _coconut_match_temp_54) and (_coconut.isinstance(_coconut_match_temp_52, Nothing)):  #177 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_self_match(Nothing, _coconut_match_temp_52)  # type: _coconut.bool  #177 (line in Coconut source)
                        _coconut_match_check_1 = True  #177 (line in Coconut source)
                    if _coconut_match_check_1:  #177 (line in Coconut source)
                        _coconut_match_check_1 = False  #177 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #177 (line in Coconut source)
                            if _coconut_match_temp_56:  #177 (line in Coconut source)
                                _coconut_match_check_1 = True  #177 (line in Coconut source)

                        if not _coconut_match_check_1:  #177 (line in Coconut source)
                            if not _coconut_match_temp_56:  #177 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut.getattr(Nothing, '__match_args__', ())  # type: _coconut.typing.Any  #177 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_57, _coconut.tuple):  #177 (line in Coconut source)
                                    raise _coconut.TypeError("Nothing.__match_args__ must be a tuple")  #177 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_57) < 0:  #177 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Nothing' only supports %s)" % (_coconut.len(_coconut_match_temp_57),))  #177 (line in Coconut source)
                                _coconut_match_check_1 = True  #177 (line in Coconut source)




            if _coconut_match_check_1:  #177 (line in Coconut source)
                if _coconut_match_set_name_default is not _coconut_sentinel:  #177 (line in Coconut source)
                    default = _coconut_match_set_name_default  #177 (line in Coconut source)

            if _coconut_match_check_1:  #177 (line in Coconut source)

                    return default  #177 (line in Coconut source)

        if not _coconut_match_check_1:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #178 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                func = _coconut_sentinel  #178 (line in Coconut source)
                x = _coconut_sentinel  #178 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 3) and ("func" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #178 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2]  #178 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_58  #178 (line in Coconut source)
                _coconut_match_temp_60 = Just  #178 (line in Coconut source)
                _coconut_match_temp_61 = _coconut.getattr(_coconut_match_temp_60, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_60)  #178 (line in Coconut source)
                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                    _coconut_match_check_1 = True  #178 (line in Coconut source)
            if _coconut_match_check_1:  #178 (line in Coconut source)
                _coconut_match_check_1 = False  #178 (line in Coconut source)
                if not _coconut_match_check_1:  #178 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #178 (line in Coconut source)
                    if (_coconut_match_temp_61) and (_coconut.isinstance(_coconut_match_temp_59, Just)):  #178 (line in Coconut source)
                        if TYPE_CHECKING:  #178 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_59  #178 (line in Coconut source)
                        else:  #178 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_tuple_getitem(_coconut_match_temp_59, _coconut_all_fields)  #178 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_62) >= 1:  #178 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_62[0]  #178 (line in Coconut source)
                            _coconut_match_temp_63 = (_coconut.len(_coconut_match_temp_62) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_59, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_62) <= _coconut.len(_coconut.getattr(_coconut_match_temp_59, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_59, "_coconut_data_defaults", {}) and _coconut_match_temp_62[i] == _coconut.getattr(_coconut_match_temp_59, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_59, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_59, "__match_args__") else _coconut.len(_coconut_match_temp_62) == 1  #178 (line in Coconut source)
                            if _coconut_match_temp_63:  #178 (line in Coconut source)
                                _coconut_match_check_1 = True  #178 (line in Coconut source)
                    if _coconut_match_check_1:  #178 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #178 (line in Coconut source)
                            x = _coconut_match_set_name_x  #178 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #178 (line in Coconut source)
                    if (not _coconut_match_temp_61) and (_coconut.isinstance(_coconut_match_temp_59, Just)):  #178 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_self_match(Just, _coconut_match_temp_59)  # type: _coconut.bool  #178 (line in Coconut source)
                        _coconut_match_check_1 = True  #178 (line in Coconut source)
                    if _coconut_match_check_1:  #178 (line in Coconut source)
                        _coconut_match_check_1 = False  #178 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #178 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #178 (line in Coconut source)
                            if _coconut_match_temp_64:  #178 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_59  #178 (line in Coconut source)
                                _coconut_match_check_1 = True  #178 (line in Coconut source)
                            if _coconut_match_check_1:  #178 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #178 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #178 (line in Coconut source)

                        if not _coconut_match_check_1:  #178 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #178 (line in Coconut source)
                            if not _coconut_match_temp_64:  #178 (line in Coconut source)
                                _coconut_match_temp_65 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #178 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_65, _coconut.tuple):  #178 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #178 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_65) < 1:  #178 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_65),))  #178 (line in Coconut source)
                                _coconut_match_temp_66 = _coconut.getattr(_coconut_match_temp_59, _coconut_match_temp_65[0], _coconut_sentinel)  #178 (line in Coconut source)
                                if _coconut_match_temp_66 is not _coconut_sentinel:  #178 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_66  #178 (line in Coconut source)
                                    _coconut_match_check_1 = True  #178 (line in Coconut source)
                            if _coconut_match_check_1:  #178 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #178 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #178 (line in Coconut source)




            if _coconut_match_check_1:  #178 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #178 (line in Coconut source)
                    func = _coconut_match_set_name_func  #178 (line in Coconut source)

            if _coconut_match_check_1:  #178 (line in Coconut source)

                    return _coconut_tail_call(func, x)  #178 (line in Coconut source)


# Either:



        if _coconut_match_check_1 is False:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybe[A, B]:', _coconut_match_args)  #172 (line in Coconut source)




_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #184 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #184 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #204 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #208 (line in Coconut source)
class _coconut_union_Either(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #184 (line in Coconut source)
    """
    data Either a b = Left a | Right b
        deriving (Eq, Ord, Show, Read)
    """  #188 (line in Coconut source)

    __slots__ = ()  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        _coconut_union_variants = ('Left', 'Right')  #184 (line in Coconut source)

    @staticmethod  #198 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    def __pure__(x: T.Any) -> Either[T.Any, T.Any]:  #199 (line in Coconut source)
        return _coconut_tail_call(Right, x)  #199 (line in Coconut source)


    @staticmethod  #201 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    def __fail__(msg: str) -> Either[T.Any, T.Any]:  #202 (line in Coconut source)
        return _coconut_tail_call(Left, msg)  #202 (line in Coconut source)


    @_coconut_tco  #204 (line in Coconut source)
    def __fmap__(self: Either[_coconut_typevar_L_0, _coconut_typevar_R_0], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_B_3]) -> Either[_coconut_typevar_L_0, _coconut_typevar_B_3]:  # pyright: ignore[reportGeneralTypeIssues]  #204 (line in Coconut source)
        _coconut_case_match_to_4 = self  #204 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #205 (line in Coconut source)
        if TYPE_CHECKING:  #205 (line in Coconut source)
            x = _coconut_sentinel  #205 (line in Coconut source)
        _coconut_match_temp_67 = Right  #205 (line in Coconut source)
        _coconut_match_temp_68 = _coconut.getattr(_coconut_match_temp_67, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_67)  #205 (line in Coconut source)
        _coconut_case_match_check_4 = True  #205 (line in Coconut source)
        if _coconut_case_match_check_4:  #205 (line in Coconut source)
            _coconut_case_match_check_4 = False  #205 (line in Coconut source)
            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #205 (line in Coconut source)
                if (_coconut_match_temp_68) and (_coconut.isinstance(_coconut_case_match_to_4, Right)):  #205 (line in Coconut source)
                    if TYPE_CHECKING:  #205 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_case_match_to_4  #205 (line in Coconut source)
                    else:  #205 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #205 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_69) >= 1:  #205 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_69[0]  #205 (line in Coconut source)
                        _coconut_match_temp_70 = (_coconut.len(_coconut_match_temp_69) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_69) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_69[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_69) == 1  #205 (line in Coconut source)
                        if _coconut_match_temp_70:  #205 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #205 (line in Coconut source)
                if _coconut_case_match_check_4:  #205 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #205 (line in Coconut source)
                        x = _coconut_match_set_name_x  #205 (line in Coconut source)

            if not _coconut_case_match_check_4:  #205 (line in Coconut source)
                if (not _coconut_match_temp_68) and (_coconut.isinstance(_coconut_case_match_to_4, Right)):  #205 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_self_match(Right, _coconut_case_match_to_4)  # type: _coconut.bool  #205 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #205 (line in Coconut source)
                if _coconut_case_match_check_4:  #205 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #205 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #205 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #205 (line in Coconut source)
                        if _coconut_match_temp_71:  #205 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_4  #205 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #205 (line in Coconut source)
                        if _coconut_case_match_check_4:  #205 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #205 (line in Coconut source)
                                x = _coconut_match_set_name_x  #205 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #205 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #205 (line in Coconut source)
                        if not _coconut_match_temp_71:  #205 (line in Coconut source)
                            _coconut_match_temp_72 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #205 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_72, _coconut.tuple):  #205 (line in Coconut source)
                                raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #205 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_72) < 1:  #205 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_72),))  #205 (line in Coconut source)
                            _coconut_match_temp_73 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_72[0], _coconut_sentinel)  #205 (line in Coconut source)
                            if _coconut_match_temp_73 is not _coconut_sentinel:  #205 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_73  #205 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #205 (line in Coconut source)
                        if _coconut_case_match_check_4:  #205 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #205 (line in Coconut source)
                                x = _coconut_match_set_name_x  #205 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #205 (line in Coconut source)
            return _coconut_tail_call(Right, func(x))  #205 (line in Coconut source)
        return self  # type: ignore  #206 (line in Coconut source)


    @_coconut_tco  #208 (line in Coconut source)
    def __bind__(self: Either[_coconut_typevar_L_0, _coconut_typevar_R_0], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Either[_coconut_typevar_L_0, _coconut_typevar_B_4]]) -> Either[_coconut_typevar_L_0, _coconut_typevar_B_4]:  # pyright: ignore[reportGeneralTypeIssues]  #208 (line in Coconut source)
        _coconut_case_match_to_5 = self  #208 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #209 (line in Coconut source)
        if TYPE_CHECKING:  #209 (line in Coconut source)
            x = _coconut_sentinel  #209 (line in Coconut source)
        _coconut_match_temp_74 = Right  #209 (line in Coconut source)
        _coconut_match_temp_75 = _coconut.getattr(_coconut_match_temp_74, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_74)  #209 (line in Coconut source)
        _coconut_case_match_check_5 = True  #209 (line in Coconut source)
        if _coconut_case_match_check_5:  #209 (line in Coconut source)
            _coconut_case_match_check_5 = False  #209 (line in Coconut source)
            if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #209 (line in Coconut source)
                if (_coconut_match_temp_75) and (_coconut.isinstance(_coconut_case_match_to_5, Right)):  #209 (line in Coconut source)
                    if TYPE_CHECKING:  #209 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_case_match_to_5  #209 (line in Coconut source)
                    else:  #209 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_tuple_getitem(_coconut_case_match_to_5, _coconut_all_fields)  #209 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_76) >= 1:  #209 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_76[0]  #209 (line in Coconut source)
                        _coconut_match_temp_77 = (_coconut.len(_coconut_match_temp_76) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_76) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {}) and _coconut_match_temp_76[i] == _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_5, "__match_args__") else _coconut.len(_coconut_match_temp_76) == 1  #209 (line in Coconut source)
                        if _coconut_match_temp_77:  #209 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #209 (line in Coconut source)
                if _coconut_case_match_check_5:  #209 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #209 (line in Coconut source)
                        x = _coconut_match_set_name_x  #209 (line in Coconut source)

            if not _coconut_case_match_check_5:  #209 (line in Coconut source)
                if (not _coconut_match_temp_75) and (_coconut.isinstance(_coconut_case_match_to_5, Right)):  #209 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_self_match(Right, _coconut_case_match_to_5)  # type: _coconut.bool  #209 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #209 (line in Coconut source)
                if _coconut_case_match_check_5:  #209 (line in Coconut source)
                    _coconut_case_match_check_5 = False  #209 (line in Coconut source)
                    if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #209 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #209 (line in Coconut source)
                        if _coconut_match_temp_78:  #209 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_5  #209 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #209 (line in Coconut source)
                        if _coconut_case_match_check_5:  #209 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #209 (line in Coconut source)
                                x = _coconut_match_set_name_x  #209 (line in Coconut source)

                    if not _coconut_case_match_check_5:  #209 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #209 (line in Coconut source)
                        if not _coconut_match_temp_78:  #209 (line in Coconut source)
                            _coconut_match_temp_79 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #209 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_79, _coconut.tuple):  #209 (line in Coconut source)
                                raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #209 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_79) < 1:  #209 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_79),))  #209 (line in Coconut source)
                            _coconut_match_temp_80 = _coconut.getattr(_coconut_case_match_to_5, _coconut_match_temp_79[0], _coconut_sentinel)  #209 (line in Coconut source)
                            if _coconut_match_temp_80 is not _coconut_sentinel:  #209 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_80  #209 (line in Coconut source)
                                _coconut_case_match_check_5 = True  #209 (line in Coconut source)
                        if _coconut_case_match_check_5:  #209 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #209 (line in Coconut source)
                                x = _coconut_match_set_name_x  #209 (line in Coconut source)




        if _coconut_case_match_check_5 is True:  #209 (line in Coconut source)
            return _coconut_tail_call(func, x)  #209 (line in Coconut source)
        return self  # type: ignore  #210 (line in Coconut source)


    def __mappend__(self: Either[_coconut_typevar_L_0, _coconut_typevar_R_0], other: T.Any) -> Either[_coconut_typevar_L_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #212 (line in Coconut source)
        return other if (isinstance)(self, Left) else self  # type: ignore  #213 (line in Coconut source)


    __alt__ = __mappend__  #215 (line in Coconut source)

    @_coconut_tco  #217 (line in Coconut source)
    def __traverse__(self: Either[_coconut_typevar_L_0, _coconut_typevar_R_0], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #217 (line in Coconut source)
        _coconut_case_match_to_6 = self  #217 (line in Coconut source)
        _coconut_case_match_check_6 = False  # type: _coconut.bool  #218 (line in Coconut source)
        if TYPE_CHECKING:  #218 (line in Coconut source)
            x = _coconut_sentinel  #218 (line in Coconut source)
        _coconut_match_temp_81 = Right  #218 (line in Coconut source)
        _coconut_match_temp_82 = _coconut.getattr(_coconut_match_temp_81, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_81, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_81)  #218 (line in Coconut source)
        _coconut_case_match_check_6 = True  #218 (line in Coconut source)
        if _coconut_case_match_check_6:  #218 (line in Coconut source)
            _coconut_case_match_check_6 = False  #218 (line in Coconut source)
            if not _coconut_case_match_check_6 and not TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #218 (line in Coconut source)
                if (_coconut_match_temp_82) and (_coconut.isinstance(_coconut_case_match_to_6, Right)):  #218 (line in Coconut source)
                    if TYPE_CHECKING:  #218 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut_case_match_to_6  #218 (line in Coconut source)
                    else:  #218 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut_tuple_getitem(_coconut_case_match_to_6, _coconut_all_fields)  #218 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_83) >= 1:  #218 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_83[0]  #218 (line in Coconut source)
                        _coconut_match_temp_84 = (_coconut.len(_coconut_match_temp_83) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_6, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_83) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_6, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_6, "_coconut_data_defaults", {}) and _coconut_match_temp_83[i] == _coconut.getattr(_coconut_case_match_to_6, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_6, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_6, "__match_args__") else _coconut.len(_coconut_match_temp_83) == 1  #218 (line in Coconut source)
                        if _coconut_match_temp_84:  #218 (line in Coconut source)
                            _coconut_case_match_check_6 = True  #218 (line in Coconut source)
                if _coconut_case_match_check_6:  #218 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #218 (line in Coconut source)
                        x = _coconut_match_set_name_x  #218 (line in Coconut source)

            if not _coconut_case_match_check_6:  #218 (line in Coconut source)
                if (not _coconut_match_temp_82) and (_coconut.isinstance(_coconut_case_match_to_6, Right)):  #218 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_self_match(Right, _coconut_case_match_to_6)  # type: _coconut.bool  #218 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #218 (line in Coconut source)
                if _coconut_case_match_check_6:  #218 (line in Coconut source)
                    _coconut_case_match_check_6 = False  #218 (line in Coconut source)
                    if not _coconut_case_match_check_6 and not TYPE_CHECKING:  #218 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #218 (line in Coconut source)
                        if _coconut_match_temp_85:  #218 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_6  #218 (line in Coconut source)
                            _coconut_case_match_check_6 = True  #218 (line in Coconut source)
                        if _coconut_case_match_check_6:  #218 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #218 (line in Coconut source)
                                x = _coconut_match_set_name_x  #218 (line in Coconut source)

                    if not _coconut_case_match_check_6:  #218 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #218 (line in Coconut source)
                        if not _coconut_match_temp_85:  #218 (line in Coconut source)
                            _coconut_match_temp_86 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #218 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_86, _coconut.tuple):  #218 (line in Coconut source)
                                raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #218 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_86) < 1:  #218 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_86),))  #218 (line in Coconut source)
                            _coconut_match_temp_87 = _coconut.getattr(_coconut_case_match_to_6, _coconut_match_temp_86[0], _coconut_sentinel)  #218 (line in Coconut source)
                            if _coconut_match_temp_87 is not _coconut_sentinel:  #218 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_87  #218 (line in Coconut source)
                                _coconut_case_match_check_6 = True  #218 (line in Coconut source)
                        if _coconut_case_match_check_6:  #218 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #218 (line in Coconut source)
                                x = _coconut_match_set_name_x  #218 (line in Coconut source)




        if _coconut_case_match_check_6 is True:  #218 (line in Coconut source)
            return fmap(Right, func(x))  #218 (line in Coconut source)
        return _coconut_tail_call(pure, self)  #219 (line in Coconut source)



_coconut_union_Either.__name__ = _coconut_union_Either.__qualname__ = _coconut_py_str('Either')  #184 (line in Coconut source)
if TYPE_CHECKING:  #190 (line in Coconut source)
    class _coconut_data_fields_Left(_coconut.typing.Tuple['_coconut_typevar_L_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #190 (line in Coconut source)
        __match_args__ = ('x',)  #190 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_L_0') -> 'Left[_coconut_typevar_L_0, _coconut.typing.Any]':  #190 (line in Coconut source)
            raise _coconut.NotImplementedError()  #190 (line in Coconut source)
        @_coconut.property  #190 (line in Coconut source)
        def x(self) -> '_coconut_typevar_L_0':  #190 (line in Coconut source)
            raise _coconut.NotImplementedError()  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    class _coconut_data_fields_Left(_coconut.typing.NamedTuple("Left", [("x", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #190 (line in Coconut source)
        __slots__ = ()  #190 (line in Coconut source)
class Left(_coconut_union_Either[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut_data_fields_Left[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.union_variant):  #190 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('x',)  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)

    def __bool__(self) -> bool:  #191 (line in Coconut source)
        return False  #191 (line in Coconut source)


    def __toList__(self) -> T.Tuple[()]:  #193 (line in Coconut source)
        return ()  #193 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    class _coconut_data_fields_Right(_coconut.typing.Tuple['_coconut_typevar_R_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #195 (line in Coconut source)
        __match_args__ = ('x',)  #195 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_R_0') -> 'Right[_coconut.typing.Any, _coconut_typevar_R_0]':  #195 (line in Coconut source)
            raise _coconut.NotImplementedError()  #195 (line in Coconut source)
        @_coconut.property  #195 (line in Coconut source)
        def x(self) -> '_coconut_typevar_R_0':  #195 (line in Coconut source)
            raise _coconut.NotImplementedError()  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    class _coconut_data_fields_Right(_coconut.typing.NamedTuple("Right", [("x", '_coconut_typevar_R_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #195 (line in Coconut source)
        __slots__ = ()  #195 (line in Coconut source)
class Right(_coconut_union_Either[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut_data_fields_Right[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.union_variant):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ('x',)  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    Either = _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]]  #184 (line in Coconut source)
else:  #184 (line in Coconut source)
    Either = _coconut_union_Either  #184 (line in Coconut source)

deriving(Ord, "Read")(Either)  #222 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #225 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #225 (line in Coconut source)
    _coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def either(left_func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_C_0], right_func: _coconut.typing.Callable[[_coconut_typevar_B_5], _coconut_typevar_C_0], e: Either[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> _coconut_typevar_C_0:  #225 (line in Coconut source)
        """
    either :: (a -> c) -> (b -> c) -> Either a b -> c
    """  #225 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #225 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(left_func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_C_0], right_func: _coconut.typing.Callable[[_coconut_typevar_B_5], _coconut_typevar_C_0], e: Either[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> None:  #225 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #225 (line in Coconut source)
            pass  #225 (line in Coconut source)
        elif _coconut.isinstance(e, Right):  #225 (line in Coconut source)
            pass  #225 (line in Coconut source)
        else:  #225 (line in Coconut source)
            _coconut.match_must_be_total(e)  #225 (line in Coconut source)

else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_mark_as_match  #228 (line in Coconut source)
    def either(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
        """
    either :: (a -> c) -> (b -> c) -> Either a b -> c
    """  #225 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #225 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #225 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #225 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #225 (line in Coconut source)
        if not _coconut_match_check_2:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #230 (line in Coconut source)
            _coconut_match_set_name_left_func = _coconut_sentinel  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                left_func = _coconut_sentinel  #230 (line in Coconut source)
                x = _coconut_sentinel  #230 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 3) and ("left_func" not in _coconut_match_kwargs):  #230 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("left_func")  #230 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[2]  #230 (line in Coconut source)
                _coconut_match_set_name_left_func = _coconut_match_temp_88  #230 (line in Coconut source)
                _coconut_match_temp_90 = Left  #230 (line in Coconut source)
                _coconut_match_temp_91 = _coconut.getattr(_coconut_match_temp_90, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_90, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_90)  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_2 = True  #230 (line in Coconut source)
            if _coconut_match_check_2:  #230 (line in Coconut source)
                _coconut_match_check_2 = False  #230 (line in Coconut source)
                if not _coconut_match_check_2:  #230 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #230 (line in Coconut source)
                    if (_coconut_match_temp_91) and (_coconut.isinstance(_coconut_match_temp_89, Left)):  #230 (line in Coconut source)
                        if TYPE_CHECKING:  #230 (line in Coconut source)
                            _coconut_match_temp_92 = _coconut_match_temp_89  #230 (line in Coconut source)
                        else:  #230 (line in Coconut source)
                            _coconut_match_temp_92 = _coconut_tuple_getitem(_coconut_match_temp_89, _coconut_all_fields)  #230 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_92) >= 1:  #230 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_92[0]  #230 (line in Coconut source)
                            _coconut_match_temp_93 = (_coconut.len(_coconut_match_temp_92) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_89, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_92) <= _coconut.len(_coconut.getattr(_coconut_match_temp_89, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_89, "_coconut_data_defaults", {}) and _coconut_match_temp_92[i] == _coconut.getattr(_coconut_match_temp_89, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_89, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_89, "__match_args__") else _coconut.len(_coconut_match_temp_92) == 1  #230 (line in Coconut source)
                            if _coconut_match_temp_93:  #230 (line in Coconut source)
                                _coconut_match_check_2 = True  #230 (line in Coconut source)
                    if _coconut_match_check_2:  #230 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #230 (line in Coconut source)
                            x = _coconut_match_set_name_x  #230 (line in Coconut source)

                if not _coconut_match_check_2 and not TYPE_CHECKING:  #230 (line in Coconut source)
                    if (not _coconut_match_temp_91) and (_coconut.isinstance(_coconut_match_temp_89, Left)):  #230 (line in Coconut source)
                        _coconut_match_temp_94 = _coconut_self_match(Left, _coconut_match_temp_89)  # type: _coconut.bool  #230 (line in Coconut source)
                        _coconut_match_check_2 = True  #230 (line in Coconut source)
                    if _coconut_match_check_2:  #230 (line in Coconut source)
                        _coconut_match_check_2 = False  #230 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #230 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #230 (line in Coconut source)
                            if _coconut_match_temp_94:  #230 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_89  #230 (line in Coconut source)
                                _coconut_match_check_2 = True  #230 (line in Coconut source)
                            if _coconut_match_check_2:  #230 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #230 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #230 (line in Coconut source)

                        if not _coconut_match_check_2:  #230 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #230 (line in Coconut source)
                            if not _coconut_match_temp_94:  #230 (line in Coconut source)
                                _coconut_match_temp_95 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #230 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_95, _coconut.tuple):  #230 (line in Coconut source)
                                    raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #230 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_95) < 1:  #230 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_95),))  #230 (line in Coconut source)
                                _coconut_match_temp_96 = _coconut.getattr(_coconut_match_temp_89, _coconut_match_temp_95[0], _coconut_sentinel)  #230 (line in Coconut source)
                                if _coconut_match_temp_96 is not _coconut_sentinel:  #230 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_96  #230 (line in Coconut source)
                                    _coconut_match_check_2 = True  #230 (line in Coconut source)
                            if _coconut_match_check_2:  #230 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #230 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #230 (line in Coconut source)




            if _coconut_match_check_2:  #230 (line in Coconut source)
                if _coconut_match_set_name_left_func is not _coconut_sentinel:  #230 (line in Coconut source)
                    left_func = _coconut_match_set_name_left_func  #230 (line in Coconut source)

            if _coconut_match_check_2:  #230 (line in Coconut source)

                    return _coconut_tail_call(left_func, x)  #230 (line in Coconut source)

        if not _coconut_match_check_2:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #231 (line in Coconut source)
            _coconut_match_set_name_right_func = _coconut_sentinel  #231 (line in Coconut source)
            if TYPE_CHECKING:  #231 (line in Coconut source)
                right_func = _coconut_sentinel  #231 (line in Coconut source)
                x = _coconut_sentinel  #231 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 3) and ("right_func" not in _coconut_match_kwargs):  #231 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("right_func")  #231 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[2]  #231 (line in Coconut source)
                _coconut_match_set_name_right_func = _coconut_match_temp_97  #231 (line in Coconut source)
                _coconut_match_temp_99 = Right  #231 (line in Coconut source)
                _coconut_match_temp_100 = _coconut.getattr(_coconut_match_temp_99, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_99, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_99)  #231 (line in Coconut source)
                if not _coconut_match_kwargs:  #231 (line in Coconut source)
                    _coconut_match_check_2 = True  #231 (line in Coconut source)
            if _coconut_match_check_2:  #231 (line in Coconut source)
                _coconut_match_check_2 = False  #231 (line in Coconut source)
                if not _coconut_match_check_2:  #231 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #231 (line in Coconut source)
                    if (_coconut_match_temp_100) and (_coconut.isinstance(_coconut_match_temp_98, Right)):  #231 (line in Coconut source)
                        if TYPE_CHECKING:  #231 (line in Coconut source)
                            _coconut_match_temp_101 = _coconut_match_temp_98  #231 (line in Coconut source)
                        else:  #231 (line in Coconut source)
                            _coconut_match_temp_101 = _coconut_tuple_getitem(_coconut_match_temp_98, _coconut_all_fields)  #231 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_101) >= 1:  #231 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_101[0]  #231 (line in Coconut source)
                            _coconut_match_temp_102 = (_coconut.len(_coconut_match_temp_101) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_98, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_101) <= _coconut.len(_coconut.getattr(_coconut_match_temp_98, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_98, "_coconut_data_defaults", {}) and _coconut_match_temp_101[i] == _coconut.getattr(_coconut_match_temp_98, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_98, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_98, "__match_args__") else _coconut.len(_coconut_match_temp_101) == 1  #231 (line in Coconut source)
                            if _coconut_match_temp_102:  #231 (line in Coconut source)
                                _coconut_match_check_2 = True  #231 (line in Coconut source)
                    if _coconut_match_check_2:  #231 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #231 (line in Coconut source)
                            x = _coconut_match_set_name_x  #231 (line in Coconut source)

                if not _coconut_match_check_2 and not TYPE_CHECKING:  #231 (line in Coconut source)
                    if (not _coconut_match_temp_100) and (_coconut.isinstance(_coconut_match_temp_98, Right)):  #231 (line in Coconut source)
                        _coconut_match_temp_103 = _coconut_self_match(Right, _coconut_match_temp_98)  # type: _coconut.bool  #231 (line in Coconut source)
                        _coconut_match_check_2 = True  #231 (line in Coconut source)
                    if _coconut_match_check_2:  #231 (line in Coconut source)
                        _coconut_match_check_2 = False  #231 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #231 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #231 (line in Coconut source)
                            if _coconut_match_temp_103:  #231 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_98  #231 (line in Coconut source)
                                _coconut_match_check_2 = True  #231 (line in Coconut source)
                            if _coconut_match_check_2:  #231 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #231 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #231 (line in Coconut source)

                        if not _coconut_match_check_2:  #231 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #231 (line in Coconut source)
                            if not _coconut_match_temp_103:  #231 (line in Coconut source)
                                _coconut_match_temp_104 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #231 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_104, _coconut.tuple):  #231 (line in Coconut source)
                                    raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #231 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_104) < 1:  #231 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_104),))  #231 (line in Coconut source)
                                _coconut_match_temp_105 = _coconut.getattr(_coconut_match_temp_98, _coconut_match_temp_104[0], _coconut_sentinel)  #231 (line in Coconut source)
                                if _coconut_match_temp_105 is not _coconut_sentinel:  #231 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_105  #231 (line in Coconut source)
                                    _coconut_match_check_2 = True  #231 (line in Coconut source)
                            if _coconut_match_check_2:  #231 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #231 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #231 (line in Coconut source)




            if _coconut_match_check_2:  #231 (line in Coconut source)
                if _coconut_match_set_name_right_func is not _coconut_sentinel:  #231 (line in Coconut source)
                    right_func = _coconut_match_set_name_right_func  #231 (line in Coconut source)

            if _coconut_match_check_2:  #231 (line in Coconut source)

                    return _coconut_tail_call(right_func, x)  #231 (line in Coconut source)


# Char and String:


        if _coconut_match_check_2 is False:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def either[A, B, C]:', _coconut_match_args)  #225 (line in Coconut source)




Char = str  #236 (line in Coconut source)
String = str  #237 (line in Coconut source)


# Tuples:


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #243 (line in Coconut source)

def fst(pair: (_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_6])) -> _coconut_typevar_A_6:  #243 (line in Coconut source)
    """
    fst :: (a, b) -> a
    """  #246 (line in Coconut source)
    return pair[0]  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fst)  #243 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #250 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #250 (line in Coconut source)

def snd(pair: (_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_7])) -> _coconut_typevar_B_7:  #250 (line in Coconut source)
    """
    snd :: (a, b) -> b
    """  #253 (line in Coconut source)
    return pair[1]  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snd)  #250 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #257 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #257 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #257 (line in Coconut source)

def curry(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_8])], _coconut_typevar_C_1]) -> _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_B_8], _coconut_typevar_C_1]:  #257 (line in Coconut source)
    """
    curry :: ((a, b) -> c) -> a -> b -> c
    -- curry a function of a pair into a function of two arguments
    --  (see also curried to curry a Python function Haskell-style)
    """  #262 (line in Coconut source)
    return lambda x, y: func((x, y))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curry)  #257 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #266 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #266 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #266 (line in Coconut source)

def uncurry(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_9], _coconut_typevar_C_2]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_9])], _coconut_typevar_C_2]:  #266 (line in Coconut source)
    """
    uncurry :: (a -> b -> c) -> (a, b) -> c
    -- uncurry a function of two arguments into a function of a pair
    --  (see also uncurried to uncurry a Haskell-style function)
    """  #271 (line in Coconut source)
    return lambda pair: (func)(*pair)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurry)  #266 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #275 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #275 (line in Coconut source)

def swap(pair: (_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_10])) -> (_coconut.typing.Tuple[_coconut_typevar_B_10, _coconut_typevar_A_10]):  #275 (line in Coconut source)
    """
    import Data.Tuple
    swap :: (a, b) -> (b, a)
    """  #279 (line in Coconut source)
    return (pair[1], pair[0])  #280 (line in Coconut source)


# Miscellaneous functions:


#: id :: a -> a
#: -- Coconut's ident
if not TYPE_CHECKING: _coconut_lazy_annotate_def(swap)  #275 (line in Coconut source)


id = ident  #288 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #291 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #291 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #291 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def dot(f: _coconut.typing.Callable[[_coconut_typevar_B_11], _coconut_typevar_C_3], g: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_11]) -> _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_C_3]:  #291 (line in Coconut source)
    """
    dot :: (b -> c) -> (a -> b) -> a -> c
    dot = (.)
    -- Coconut's f .. g
    """  #296 (line in Coconut source)
    return _coconut_tail_call(_coconut_forward_compose, g, f)  #297 (line in Coconut source)


#: apply :: (a -> b) -> a -> b
#: apply = ($)
#: -- Coconut's call; see of for application that curries like Haskell's
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dot)  #291 (line in Coconut source)


apply = call  #303 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #306 (line in Coconut source)
def until(cond: _coconut.typing.Callable[[_coconut_typevar_A_12], bool], func: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_A_12], x: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #306 (line in Coconut source)
    """
    until :: (a -> Bool) -> (a -> a) -> a -> a
    """  #309 (line in Coconut source)
    while True:  #306 (line in Coconut source)
        if cond(x):  #310 (line in Coconut source)
            return x  #311 (line in Coconut source)
        try:  #312 (line in Coconut source)
            _coconut_tre_check_0 = until is _coconut_recursive_func_0  #312 (line in Coconut source)
        except _coconut.NameError:  #312 (line in Coconut source)
            _coconut_tre_check_0 = False  #312 (line in Coconut source)
        if _coconut_tre_check_0:  #312 (line in Coconut source)
            (cond, func, x,) = (cond, func, func(x),)  #312 (line in Coconut source)
            continue  #312 (line in Coconut source)
        else:  #312 (line in Coconut source)
            return _coconut_tail_call(until, cond, func, func(x))  #312 (line in Coconut source)
        return None  #306 (line in Coconut source)


_coconut_recursive_func_0 = until  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(until)  #306 (line in Coconut source)


class ErrorCall(Exception):  #315 (line in Coconut source)
    """
    The exception raised by error and undefined.
    """  #318 (line in Coconut source)


class NonTermination(Exception):  #321 (line in Coconut source)
    """
    The exception raised when a value depends on itself (GHC's <<loop>>),
    as when mfix's knot is forced too early.
    """  #325 (line in Coconut source)
    def __str__(self) -> str:  #326 (line in Coconut source)
        return "<<loop>>"  #326 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #326 (line in Coconut source)

class FixIOException(Exception):  #329 (line in Coconut source)
    """
    The exception raised when fixIO's result is used before the action
    finishes.
    """  #333 (line in Coconut source)
    def __str__(self) -> str:  #334 (line in Coconut source)
        return "cyclic evaluation in fixIO"  #334 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #334 (line in Coconut source)

_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #348 (line in Coconut source)
class _Knot():  #337 (line in Coconut source)
    """
    A thunk for a value that's still being computed: mfix passes one to
    its function and ties it to the result, and forcing it before then
    raises the exception it was made with.
    """  #342 (line in Coconut source)
    __slots__ = ("_value", "_exc")  #343 (line in Coconut source)

    def __init__(self, exc: type=NonTermination) -> None:  #345 (line in Coconut source)
        self._exc = exc  # NOQA (a knot is tied once, after it's made)  #346 (line in Coconut source)


    def tie(self, value: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #348 (line in Coconut source)
        self._value = value  # NOQA (a knot is tied once, after it's made)  #349 (line in Coconut source)
        return value  #350 (line in Coconut source)


    def __call__(self) -> T.Any:  #352 (line in Coconut source)
        if not (hasattr)(self, "_value"):  #353 (line in Coconut source)
            raise self._exc()  #354 (line in Coconut source)
        return self._value  #355 (line in Coconut source)


    def __repr__(self) -> str:  #357 (line in Coconut source)
        return "<knot>"  #357 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #357 (line in Coconut source)

def error(msg: str) -> T.NoReturn:  #360 (line in Coconut source)
    """
    error :: [Char] -> a
    """  #363 (line in Coconut source)
    raise ErrorCall(msg)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(error)  #360 (line in Coconut source)


def errorWithoutStackTrace(msg: str) -> T.NoReturn:  #367 (line in Coconut source)
    """
    errorWithoutStackTrace :: [Char] -> a
    """  #370 (line in Coconut source)
    raise ErrorCall(msg) from None  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorWithoutStackTrace)  #367 (line in Coconut source)


class _Undefined():  #374 (line in Coconut source)
    """
    undefined :: a
    -- undefined raises ErrorCall whenever it is used
    """  #378 (line in Coconut source)
    __slots__ = ()  #379 (line in Coconut source)

    def __repr__(self) -> str:  #381 (line in Coconut source)
        return "undefined"  #381 (line in Coconut source)


    def _raise(self, *args: T.Any, **kwargs: T.Any) -> T.NoReturn:  #383 (line in Coconut source)
        raise ErrorCall("Prelude.undefined")  #384 (line in Coconut source)


    __call__ = __bool__ = __eq__ = __hash__ = __iter__ = __len__ = __getitem__ = _raise  #386 (line in Coconut source)

    def __getattr__(self, name: str) -> T.NoReturn:  #388 (line in Coconut source)
        raise ErrorCall("Prelude.undefined")  #389 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #389 (line in Coconut source)

undefined: T.Any = _Undefined()  #392 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #392 (line in Coconut source)


_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #395 (line in Coconut source)

def seq(x: object, y: _coconut_typevar_B_12) -> _coconut_typevar_B_12:  #395 (line in Coconut source)
    """
    seq :: a -> b -> b
    -- seq doesn't need to do anything, since Python is already strict
    """  #399 (line in Coconut source)
    return y  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #395 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #403 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #403 (line in Coconut source)

@_coconut_tco  #403 (line in Coconut source)
def cbv(func: _coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_B_13], arg: _coconut_typevar_A_14) -> _coconut_typevar_B_13:  #403 (line in Coconut source)
    """
    cbv :: (a -> b) -> a -> b
    cbv = ($!)
    """  #407 (line in Coconut source)
    return _coconut_tail_call(func, arg)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cbv)  #403 (line in Coconut source)


__all__ = ["Bool", "not_", "otherwise", "Eq", "Ord", "Ordering", "LT", "EQ", "GT", "lt", "eq", "gt", "compare", "max", "min", "Maybe", "Nothing", "Just", "nothing", "maybe", "Either", "Left", "Right", "either", "Char", "String", "fst", "snd", "curry", "uncurry", "swap", "id", "dot", "apply", "until", "ErrorCall", "NonTermination", "FixIOException", "error", "errorWithoutStackTrace", "undefined", "seq", "cbv"]  #411 (line in Coconut source)
