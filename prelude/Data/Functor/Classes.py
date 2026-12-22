#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x221d811

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../../prelude-source/Data/Functor/Classes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Classes: equality, ordering, and showing lifted to the
elements of a Functor (Eq1, Ord1, Show1) or Bifunctor (Eq2, Ord2, Show2).

They work for any Functor (or Bifunctor) with Eq, Ord, or Show, the way
GHC's derived instances do: each element is wrapped in a value that
compares (or shows) itself with the given function, and the wrapped
structures are then compared (or shown) as usual.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.types import Ordering  #13 (line in Coconut source)
from prelude.base.types import lt  #13 (line in Coconut source)
from prelude.base.types import eq  #13 (line in Coconut source)
from prelude.base.types import gt  #13 (line in Coconut source)
from prelude.base.types import compare  #13 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.show import ShowS  #15 (line in Coconut source)
from prelude.base.show import showsPrec  #15 (line in Coconut source)
from prelude.base.show import showList  #15 (line in Coconut source)
from prelude.base.show import showParen  #15 (line in Coconut source)
from prelude.base.show import showString  #15 (line in Coconut source)
from prelude.base.show import showChar  #15 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #16 (line in Coconut source)


class _EqSide(_coconut.typing.NamedTuple("_EqSide", [("rel", '_coconut.typing.Callable[[T.Any, T.Any], bool]'), ("x", 'T.Any'), ("left", 'bool')])):  #19 (line in Coconut source)
    """An element of one side of liftEq, equal to the other side's when rel says so."""  #20 (line in Coconut source)

    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('rel', 'x', 'left')  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        rel: _coconut.typing.Callable[[T.Any, T.Any], bool]  #19 (line in Coconut source)
        x: T.Any  #19 (line in Coconut source)
        left: bool  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rel, x, left,) = _coconut.data_field_getters(3)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #22 (line in Coconut source)
        return bool(self.rel(self.x, other.x) if self.left else self.rel(other.x, self.x))  # type: ignore  #23 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #25 (line in Coconut source)
        return not self == other  #25 (line in Coconut source)


    def __hash__(self) -> int:  #27 (line in Coconut source)
        return 0  #27 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rel', 'x', 'left'))  #27 (line in Coconut source)

class _OrdSide(_coconut.typing.NamedTuple("_OrdSide", [("cmp", '_coconut.typing.Callable[[T.Any, T.Any], Ordering]'), ("x", 'T.Any'), ("left", 'bool')])):  #30 (line in Coconut source)
    """An element of one side of liftCompare, ordered against the other side's by cmp."""  #31 (line in Coconut source)

    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('cmp', 'x', 'left')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering]  #30 (line in Coconut source)
        x: T.Any  #30 (line in Coconut source)
        left: bool  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cmp, x, left,) = _coconut.data_field_getters(3)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def _order(self, other: _OrdSide) -> Ordering:  #33 (line in Coconut source)
        if self.left:  #34 (line in Coconut source)
            return _coconut_tail_call_of(self.cmp)(self.x, other.x)  #34 (line in Coconut source)
        return _coconut_tail_call_of(self.cmp)(other.x, self.x)  #34 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  # type: ignore  #36 (line in Coconut source)
        return self._order(other) == eq  # type: ignore  #36 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #38 (line in Coconut source)
        return not self == other  #38 (line in Coconut source)


    def __lt__(self, other: _OrdSide) -> bool:  # type: ignore[override]  #40 (line in Coconut source)
        return self._order(other) == (lt if self.left else gt)  # type: ignore[override]  #40 (line in Coconut source)


    def __gt__(self, other: _OrdSide) -> bool:  # type: ignore[override]  #42 (line in Coconut source)
        return self._order(other) == (gt if self.left else lt)  # type: ignore[override]  #42 (line in Coconut source)


    def __le__(self, other: _OrdSide) -> bool:  # type: ignore[override]  #44 (line in Coconut source)
        return not self > other  # type: ignore[override]  #44 (line in Coconut source)


    def __ge__(self, other: _OrdSide) -> bool:  # type: ignore[override]  #46 (line in Coconut source)
        return not self < other  # type: ignore[override]  #46 (line in Coconut source)


    def __hash__(self) -> int:  #48 (line in Coconut source)
        return 0  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cmp', 'x', 'left'))  #48 (line in Coconut source)

class _ShowSide(_coconut.typing.NamedTuple("_ShowSide", [("sp", '_coconut.typing.Callable[[int, T.Any], ShowS]'), ("x", 'T.Any')])):  #51 (line in Coconut source)
    """An element of liftShowsPrec, shown by sp."""  #52 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('sp', 'x')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        sp: _coconut.typing.Callable[[int, T.Any], ShowS]  #51 (line in Coconut source)
        x: T.Any  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sp, x,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

    @_coconut_tco  #53 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #53 (line in Coconut source)
        return _coconut_tail_call_of(self.sp)(d, self.x)  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sp', 'x'))  #53 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #56 (line in Coconut source)

def liftEq(rel: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_B_0], bool], xs: T.Any, ys: T.Any) -> bool:  #56 (line in Coconut source)
    """
    liftEq :: Eq1 f => (a -> b -> Bool) -> f a -> f b -> Bool
    """  #59 (line in Coconut source)
    return fmap(_coconut_complex_partial(_EqSide, {0: rel, 2: True}, 3, ()), xs) == fmap(_coconut_complex_partial(_EqSide, {0: rel, 2: False}, 3, ()), ys)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftEq)  #56 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def liftCompare(cmp: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_B_1], Ordering], xs: T.Any, ys: T.Any) -> Ordering:  #63 (line in Coconut source)
    """
    liftCompare :: Ord1 f => (a -> b -> Ordering) -> f a -> f b -> Ordering
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(compare)(fmap(_coconut_complex_partial(_OrdSide, {0: cmp, 2: True}, 3, ()), xs), fmap(_coconut_complex_partial(_OrdSide, {0: cmp, 2: False}, 3, ()), ys))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftCompare)  #63 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def liftShowsPrec(sp: _coconut.typing.Callable[[int, _coconut_typevar_A_2], ShowS], sl: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_A_2]], ShowS], d: int, xs: T.Any) -> ShowS:  #70 (line in Coconut source)
        """
    liftShowsPrec :: Show1 f => (Int -> a -> ShowS) -> ([a] -> ShowS) -> Int -> f a -> ShowS
    -- a list is shown with the given showList, anything else by showing
    --  its elements with the given showsPrec
    """  #70 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_mark_as_match  #75 (line in Coconut source)
    def liftShowsPrec(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """
    liftShowsPrec :: Show1 f => (Int -> a -> ShowS) -> ([a] -> ShowS) -> Int -> f a -> ShowS
    -- a list is shown with the given showList, anything else by showing
    --  its elements with the given showsPrec
    """  #70 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #70 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #70 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #70 (line in Coconut source)
        if TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #70 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #70 (line in Coconut source)
        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            _coconut_match_set_name_sl = _coconut_sentinel  #77 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                sl = _coconut_sentinel  #77 (line in Coconut source)
                xs = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("sl" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("xs" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_set_name_sl = _coconut_match_args[1]  #77 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("xs")  #77 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, (list, str)):  #77 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_0  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                if _coconut_match_set_name_sl is not _coconut_sentinel:  #77 (line in Coconut source)
                    sl = _coconut_match_set_name_sl  #77 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #77 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #77 (line in Coconut source)

            if _coconut_match_check_0:  #77 (line in Coconut source)

                    return _coconut_tail_call_of(sl)(xs)  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            _coconut_match_set_name_sp = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                sp = _coconut_sentinel  #78 (line in Coconut source)
                d = _coconut_sentinel  #78 (line in Coconut source)
                xs = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("sp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("xs" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_set_name_sp = _coconut_match_args[0]  #78 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("d")  #78 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("xs")  #78 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_1  #78 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_2  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                if _coconut_match_set_name_sp is not _coconut_sentinel:  #78 (line in Coconut source)
                    sp = _coconut_match_set_name_sp  #78 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #78 (line in Coconut source)
                    d = _coconut_match_set_name_d  #78 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #78 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #78 (line in Coconut source)

            if _coconut_match_check_0:  #78 (line in Coconut source)

                    return _coconut_tail_call_of(showsPrec)(d, fmap(_coconut_partial(_ShowSide, sp), xs))  #78 (line in Coconut source)



        if _coconut_match_check_0 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def liftShowsPrec[A]:', _coconut_match_args)  #70 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #81 (line in Coconut source)

def liftEq2(rel1: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_2], bool], rel2: _coconut.typing.Callable[[_coconut_typevar_C_0, _coconut_typevar_D_0], bool], x: T.Any, y: T.Any) -> bool:  #81 (line in Coconut source)
    """
    liftEq2 :: Eq2 f => (a -> b -> Bool) -> (c -> d -> Bool) -> f a c -> f b d -> Bool
    """  #84 (line in Coconut source)
    return bimap(_coconut_complex_partial(_EqSide, {0: rel1, 2: True}, 3, ()), _coconut_complex_partial(_EqSide, {0: rel2, 2: True}, 3, ()), x) == bimap(_coconut_complex_partial(_EqSide, {0: rel1, 2: False}, 3, ()), _coconut_complex_partial(_EqSide, {0: rel2, 2: False}, 3, ()), y)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftEq2)  #81 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #90 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #90 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #90 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def liftCompare2(cmp1: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_3], Ordering], cmp2: _coconut.typing.Callable[[_coconut_typevar_C_1, _coconut_typevar_D_1], Ordering], x: T.Any, y: T.Any) -> Ordering:  #90 (line in Coconut source)
    """
    liftCompare2 :: Ord2 f => (a -> b -> Ordering) -> (c -> d -> Ordering) -> f a c -> f b d -> Ordering
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(compare)(bimap(_coconut_complex_partial(_OrdSide, {0: cmp1, 2: True}, 3, ()), _coconut_complex_partial(_OrdSide, {0: cmp2, 2: True}, 3, ()), x), bimap(_coconut_complex_partial(_OrdSide, {0: cmp1, 2: False}, 3, ()), _coconut_complex_partial(_OrdSide, {0: cmp2, 2: False}, 3, ()), y))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftCompare2)  #90 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def liftShowsPrec2(sp1: _coconut.typing.Callable[[int, _coconut_typevar_A_5], ShowS], sp2: _coconut.typing.Callable[[int, _coconut_typevar_B_4], ShowS], d: int, x: T.Any) -> ShowS:  #100 (line in Coconut source)
    """
    liftShowsPrec2 :: Show2 f => (Int -> a -> ShowS) -> … -> (Int -> b -> ShowS) -> … -> Int -> f a b -> ShowS
    -- (without the showList arguments, which only lists need)
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(showsPrec)(d, bimap(_coconut_partial(_ShowSide, sp1), _coconut_partial(_ShowSide, sp2), x))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftShowsPrec2)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def eq1(xs: T.Any, ys: T.Any) -> bool:  #108 (line in Coconut source)
    """
    eq1 :: (Eq1 f, Eq a) => f a -> f a -> Bool
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(liftEq)((_coconut.operator.eq), xs, ys)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eq1)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def compare1(xs: T.Any, ys: T.Any) -> Ordering:  #115 (line in Coconut source)
    """
    compare1 :: (Ord1 f, Ord a) => f a -> f a -> Ordering
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(liftCompare)(compare, xs, ys)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compare1)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def showsPrec1(d: int, xs: T.Any) -> ShowS:  #122 (line in Coconut source)
    """
    showsPrec1 :: (Show1 f, Show a) => Int -> f a -> ShowS
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(liftShowsPrec)(showsPrec, showList, d, xs)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsPrec1)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def eq2(x: T.Any, y: T.Any) -> bool:  #129 (line in Coconut source)
    """
    eq2 :: (Eq2 f, Eq a, Eq b) => f a b -> f a b -> Bool
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(liftEq2)((_coconut.operator.eq), (_coconut.operator.eq), x, y)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eq2)  #129 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def compare2(x: T.Any, y: T.Any) -> Ordering:  #136 (line in Coconut source)
    """
    compare2 :: (Ord2 f, Ord a, Ord b) => f a b -> f a b -> Ordering
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(liftCompare2)(compare, compare, x, y)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compare2)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def showsPrec2(d: int, x: T.Any) -> ShowS:  #143 (line in Coconut source)
    """
    showsPrec2 :: (Show2 f, Show a, Show b) => Int -> f a b -> ShowS
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(liftShowsPrec2)(showsPrec, showsPrec, d, x)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsPrec2)  #143 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def showsUnaryWith(sp: _coconut.typing.Callable[[int, _coconut_typevar_A_6], ShowS], name: str, d: int, x: _coconut_typevar_A_6) -> ShowS:  #150 (line in Coconut source)
    """
    showsUnaryWith :: (Int -> a -> ShowS) -> String -> Int -> a -> ShowS
    -- e.g. showsUnaryWith(showsPrec, "Just", 11, 3)("") == "(Just 3)"
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(showParen)(d > 10, _coconut_forward_compose(sp(11, x), showChar(" "), showString(name)))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsUnaryWith)  #150 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def showsBinaryWith(sp1: _coconut.typing.Callable[[int, _coconut_typevar_A_7], ShowS], sp2: _coconut.typing.Callable[[int, _coconut_typevar_B_5], ShowS], name: str, d: int, x: _coconut_typevar_A_7, y: _coconut_typevar_B_5) -> ShowS:  #158 (line in Coconut source)
    """
    showsBinaryWith :: (Int -> a -> ShowS) -> (Int -> b -> ShowS) -> String -> Int -> a -> b -> ShowS
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(showParen)(d > 10, _coconut_forward_compose(sp2(11, y), showChar(" "), sp1(11, x), showChar(" "), showString(name)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsBinaryWith)  #158 (line in Coconut source)


__all__ = ["liftEq", "liftCompare", "liftShowsPrec", "liftEq2", "liftCompare2", "liftShowsPrec2", "eq1", "compare1", "showsPrec1", "eq2", "compare2", "showsPrec2", "showsUnaryWith", "showsBinaryWith"]  #165 (line in Coconut source)
