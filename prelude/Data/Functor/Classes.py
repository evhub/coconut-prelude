#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb10693c6

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Functor/Classes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Classes: equality, ordering, and showing lifted to the
elements of a Functor (Eq1, Ord1, Show1) or Bifunctor (Eq2, Ord2, Show2),
and helpers for writing Read instances.

They work for any Functor (or Bifunctor) with Eq, Ord, or Show, the way
GHC's derived instances do: each element is wrapped in a value that
compares (or shows) itself with the given function, and the wrapped
structures are then compared (or shown) as usual.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.base.types import Ordering  #14 (line in Coconut source)
from prelude.base.types import lt  #14 (line in Coconut source)
from prelude.base.types import eq  #14 (line in Coconut source)
from prelude.base.types import gt  #14 (line in Coconut source)
from prelude.base.types import compare  #14 (line in Coconut source)
from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.show import ShowS  #16 (line in Coconut source)
from prelude.base.show import showsPrec  #16 (line in Coconut source)
from prelude.base.show import showList  #16 (line in Coconut source)
from prelude.base.show import showParen  #16 (line in Coconut source)
from prelude.base.show import showString  #16 (line in Coconut source)
from prelude.base.show import showChar  #16 (line in Coconut source)
from prelude.base.read import ReadS  #17 (line in Coconut source)
from prelude.base.read import lex  #17 (line in Coconut source)
from prelude.base.read import readsPrec  #17 (line in Coconut source)
from prelude.base.read import readParen  #17 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #18 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import ReadPrec  #19 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import prec  #19 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import step  #19 (line in Coconut source)
from prelude.Text.Read import Ident  #20 (line in Coconut source)
from prelude.Text.Read import expectP  #20 (line in Coconut source)
from prelude.Text.Read import parens  #20 (line in Coconut source)


class _EqSide(_coconut.NamedTuple("_EqSide", [("rel", '_coconut.typing.Callable[[T.Any, T.Any], bool]'), ("x", 'T.Any'), ("left", 'bool')])):  #23 (line in Coconut source)
    """An element of one side of liftEq, equal to the other side's when rel says so."""  #24 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('rel', 'x', 'left')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        rel: _coconut.typing.Callable[[T.Any, T.Any], bool]  #23 (line in Coconut source)
        x: T.Any  #23 (line in Coconut source)
        left: bool  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rel, x, left,) = _coconut.data_field_getters(3)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #26 (line in Coconut source)
        return bool(self.rel(self.x, other.x) if self.left else self.rel(other.x, self.x))  # type: ignore  #27 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #29 (line in Coconut source)
        return not self == other  #29 (line in Coconut source)


    def __hash__(self) -> int:  #31 (line in Coconut source)
        return 0  #31 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rel', 'x', 'left'))  #31 (line in Coconut source)

if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields__OrdSide(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("_OrdSide", [("cmp", '_coconut.typing.Callable[[T.Any, T.Any], Ordering]'), ("x", 'T.Any'), ("left", 'bool')])):  #34 (line in Coconut source)
        pass  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_data_fields__OrdSide = _coconut.NamedTuple("_OrdSide", [("cmp", '_coconut.typing.Callable[[T.Any, T.Any], Ordering]'), ("x", 'T.Any'), ("left", 'bool')])  #34 (line in Coconut source)
class _OrdSide(_coconut_data_fields__OrdSide):  #34 (line in Coconut source)
    """An element of one side of liftCompare, ordered against the other side's by cmp."""  #35 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('cmp', 'x', 'left')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering]  #34 (line in Coconut source)
        x: T.Any  #34 (line in Coconut source)
        left: bool  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cmp, x, left,) = _coconut.data_field_getters(3)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    @_coconut_tco  #37 (line in Coconut source)
    def _order(self, other: _OrdSide) -> Ordering:  #37 (line in Coconut source)
        if self.left:  #38 (line in Coconut source)
            return _coconut_tail_call_of(self.cmp)(self.x, other.x)  #38 (line in Coconut source)
        return _coconut_tail_call_of(self.cmp)(other.x, self.x)  #38 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  # type: ignore  #40 (line in Coconut source)
        return self._order(other) == eq  # type: ignore  #40 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #42 (line in Coconut source)
        return not self == other  #42 (line in Coconut source)


    def __lt__(self, other: _OrdSide) -> bool:  # type: ignore[override]  #44 (line in Coconut source)
        return self._order(other) == (lt if self.left else gt)  # type: ignore[override]  #44 (line in Coconut source)


    def __gt__(self, other: _OrdSide) -> bool:  # type: ignore[override]  #46 (line in Coconut source)
        return self._order(other) == (gt if self.left else lt)  # type: ignore[override]  #46 (line in Coconut source)


    def __le__(self, other: _OrdSide) -> bool:  # type: ignore[override]  #48 (line in Coconut source)
        return not self > other  # type: ignore[override]  #48 (line in Coconut source)


    def __ge__(self, other: _OrdSide) -> bool:  # type: ignore[override]  #50 (line in Coconut source)
        return not self < other  # type: ignore[override]  #50 (line in Coconut source)


    def __hash__(self) -> int:  #52 (line in Coconut source)
        return 0  #52 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cmp', 'x', 'left'))  #52 (line in Coconut source)

class _ShowSide(_coconut.NamedTuple("_ShowSide", [("sp", '_coconut.typing.Callable[[int, T.Any], ShowS]'), ("x", 'T.Any')])):  #55 (line in Coconut source)
    """An element of liftShowsPrec, shown by sp."""  #56 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('sp', 'x')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        sp: _coconut.typing.Callable[[int, T.Any], ShowS]  #55 (line in Coconut source)
        x: T.Any  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sp, x,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

    @_coconut_tco  #57 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #57 (line in Coconut source)
        return _coconut_tail_call_of(self.sp)(d, self.x)  #57 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sp', 'x'))  #57 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #60 (line in Coconut source)

def liftEq(rel: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_B_0], bool], xs: T.Any, ys: T.Any) -> bool:  #60 (line in Coconut source)
    """
    liftEq :: Eq1 f => (a -> b -> Bool) -> f a -> f b -> Bool
    """  #63 (line in Coconut source)
    return fmap(_coconut_complex_partial(_EqSide, {0: rel, 2: True}, 3, ()), xs) == fmap(_coconut_complex_partial(_EqSide, {0: rel, 2: False}, 3, ()), ys)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftEq)  #60 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def liftCompare(cmp: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_B_1], Ordering], xs: T.Any, ys: T.Any) -> Ordering:  #67 (line in Coconut source)
    """
    liftCompare :: Ord1 f => (a -> b -> Ordering) -> f a -> f b -> Ordering
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(compare)(fmap(_coconut_complex_partial(_OrdSide, {0: cmp, 2: True}, 3, ()), xs), fmap(_coconut_complex_partial(_OrdSide, {0: cmp, 2: False}, 3, ()), ys))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftCompare)  #67 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def liftShowsPrec(sp: _coconut.typing.Callable[[int, _coconut_typevar_A_2], ShowS], sl: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_A_2]], ShowS], d: int, xs: T.Any) -> ShowS:  #74 (line in Coconut source)
        """
    liftShowsPrec :: Show1 f => (Int -> a -> ShowS) -> ([a] -> ShowS) -> Int -> f a -> ShowS
    -- a list is shown with the given showList, anything else by showing
    --  its elements with the given showsPrec
    """  #74 (line in Coconut source)

        _coconut_case_item_0 = xs  #81 (line in Coconut source)
        if _coconut.bool():  #81 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_sentinel  #81 (line in Coconut source)
            return sl(_coconut_case_xs_0)  #81 (line in Coconut source)
        _coconut_case_xs_1 = _coconut_sentinel  #82 (line in Coconut source)
        return showsPrec(d, fmap(_coconut_partial(_ShowSide, sp), _coconut_case_xs_1))  #82 (line in Coconut source)


else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('0 sp, sl, d, xs', {"d": 'int', "xs": 'T.Any', "return": 'ShowS'})  #74 (line in Coconut source)
    def liftShowsPrec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """
    liftShowsPrec :: Show1 f => (Int -> a -> ShowS) -> ([a] -> ShowS) -> Int -> f a -> ShowS
    -- a list is shown with the given showList, anything else by showing
    --  its elements with the given showsPrec
    """  #74 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
        if not _coconut_match_check_0:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("sl" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("xs" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_set_name_sl = _coconut_match_args[1]  #81 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("xs")  #81 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, (list, str)):  #81 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_0  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                sl = _coconut_match_set_name_sl  #81 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #81 (line in Coconut source)

                return _coconut_tail_call_of(sl)(xs)  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("sp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("xs" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_set_name_sp = _coconut_match_args[0]  #82 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("d")  #82 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("xs")  #82 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_1  #82 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_2  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                sp = _coconut_match_set_name_sp  #82 (line in Coconut source)
                d = _coconut_match_set_name_d  #82 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #82 (line in Coconut source)

                return _coconut_tail_call_of(showsPrec)(d, fmap(_coconut_partial(_ShowSide, sp), xs))  #82 (line in Coconut source)



        if _coconut_match_check_0 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def liftShowsPrec[A]', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #85 (line in Coconut source)

def liftEq2(  #85 (line in Coconut source)
    rel1: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_2], bool],  #86 (line in Coconut source)
    rel2: _coconut.typing.Callable[[_coconut_typevar_C_0, _coconut_typevar_D_0], bool],  #87 (line in Coconut source)
    x: T.Any,  #88 (line in Coconut source)
    y: T.Any  #89 (line in Coconut source)
    ) -> bool:  #90 (line in Coconut source)
    """
    liftEq2 :: Eq2 f => (a -> b -> Bool) -> (c -> d -> Bool) -> f a c -> f b d -> Bool
    """  #93 (line in Coconut source)
    return bimap(_coconut_complex_partial(_EqSide, {0: rel1, 2: True}, 3, ()), _coconut_complex_partial(_EqSide, {0: rel2, 2: True}, 3, ()), x) == bimap(  #94 (line in Coconut source)
        _coconut_complex_partial(_EqSide, {0: rel1, 2: False}, 3, ()), _coconut_complex_partial(_EqSide, {0: rel2, 2: False}, 3, ()), y)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftEq2)  #85 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def liftCompare2(  #99 (line in Coconut source)
    cmp1: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_3], Ordering],  #100 (line in Coconut source)
    cmp2: _coconut.typing.Callable[[_coconut_typevar_C_1, _coconut_typevar_D_1], Ordering],  #101 (line in Coconut source)
    x: T.Any,  #102 (line in Coconut source)
    y: T.Any  #103 (line in Coconut source)
    ) -> Ordering:  #104 (line in Coconut source)
    """
    liftCompare2 :: Ord2 f => (a -> b -> Ordering) -> (c -> d -> Ordering) -> f a c -> f b d -> Ordering
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(compare)(  #108 (line in Coconut source)
        bimap(_coconut_complex_partial(_OrdSide, {0: cmp1, 2: True}, 3, ()), _coconut_complex_partial(_OrdSide, {0: cmp2, 2: True}, 3, ()), x),  #109 (line in Coconut source)
        bimap(_coconut_complex_partial(_OrdSide, {0: cmp1, 2: False}, 3, ()), _coconut_complex_partial(_OrdSide, {0: cmp2, 2: False}, 3, ()), y))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftCompare2)  #99 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #114 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def liftShowsPrec2(  #114 (line in Coconut source)
    sp1: _coconut.typing.Callable[[int, _coconut_typevar_A_5], ShowS],  #115 (line in Coconut source)
    sp2: _coconut.typing.Callable[[int, _coconut_typevar_B_4], ShowS],  #116 (line in Coconut source)
    d: int,  #117 (line in Coconut source)
    x: T.Any  #118 (line in Coconut source)
    ) -> ShowS:  #119 (line in Coconut source)
    """
    liftShowsPrec2 :: Show2 f => (Int -> a -> ShowS) -> … -> (Int -> b -> ShowS) -> … -> Int -> f a b -> ShowS
    -- (without the showList arguments, which only lists need)
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(showsPrec)(d, bimap(_coconut_partial(_ShowSide, sp1), _coconut_partial(_ShowSide, sp2), x))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftShowsPrec2)  #114 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def eq1(xs: T.Any, ys: T.Any) -> bool:  #127 (line in Coconut source)
    """
    eq1 :: (Eq1 f, Eq a) => f a -> f a -> Bool
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(liftEq)((_coconut.operator.eq), xs, ys)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eq1)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def compare1(xs: T.Any, ys: T.Any) -> Ordering:  #134 (line in Coconut source)
    """
    compare1 :: (Ord1 f, Ord a) => f a -> f a -> Ordering
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(liftCompare)(compare, xs, ys)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compare1)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def showsPrec1(d: int, xs: T.Any) -> ShowS:  #141 (line in Coconut source)
    """
    showsPrec1 :: (Show1 f, Show a) => Int -> f a -> ShowS
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(liftShowsPrec)(showsPrec, showList, d, xs)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsPrec1)  #141 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def eq2(x: T.Any, y: T.Any) -> bool:  #148 (line in Coconut source)
    """
    eq2 :: (Eq2 f, Eq a, Eq b) => f a b -> f a b -> Bool
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(liftEq2)((_coconut.operator.eq), (_coconut.operator.eq), x, y)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eq2)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def compare2(x: T.Any, y: T.Any) -> Ordering:  #155 (line in Coconut source)
    """
    compare2 :: (Ord2 f, Ord a, Ord b) => f a b -> f a b -> Ordering
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(liftCompare2)(compare, compare, x, y)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compare2)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def showsPrec2(d: int, x: T.Any) -> ShowS:  #162 (line in Coconut source)
    """
    showsPrec2 :: (Show2 f, Show a, Show b) => Int -> f a b -> ShowS
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(liftShowsPrec2)(showsPrec, showsPrec, d, x)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsPrec2)  #162 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def showsUnaryWith(sp: _coconut.typing.Callable[[int, _coconut_typevar_A_6], ShowS], name: str, d: int, x: _coconut_typevar_A_6) -> ShowS:  #169 (line in Coconut source)
    """
    showsUnaryWith :: (Int -> a -> ShowS) -> String -> Int -> a -> ShowS
    -- e.g. showsUnaryWith(showsPrec, "Just", 11, 3)("") == "(Just 3)"
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(showParen)(d > 10, _coconut_forward_compose(sp(11, x), showChar(" "), showString(name)))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsUnaryWith)  #169 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #177 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #177 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def showsBinaryWith(  #177 (line in Coconut source)
    sp1: _coconut.typing.Callable[[int, _coconut_typevar_A_7], ShowS],  #178 (line in Coconut source)
    sp2: _coconut.typing.Callable[[int, _coconut_typevar_B_5], ShowS],  #179 (line in Coconut source)
    name: str,  #180 (line in Coconut source)
    d: int,  #181 (line in Coconut source)
    x: _coconut_typevar_A_7,  #182 (line in Coconut source)
    y:  #183 (line in Coconut source)
    _coconut_typevar_B_5) -> ShowS:  #184 (line in Coconut source)
    """
    showsBinaryWith :: (Int -> a -> ShowS) -> (Int -> b -> ShowS) -> String -> Int -> a -> b -> ShowS
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(showParen)(  #188 (line in Coconut source)
        d > 10,  #189 (line in Coconut source)
        _coconut_forward_compose(sp2(11, y), showChar(" "), sp1(11, x), showChar(" "), showString(name)))  #190 (line in Coconut source)


# Reading:


#: readsPrec1 :: (Read1 f, Read a) => Int -> ReadS (f a)
#: -- (reads already works out the type of what it reads from the syntax)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsBinaryWith)  #177 (line in Coconut source)


readsPrec1 = readsPrec  #199 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def readsData(reader: _coconut.typing.Callable[[str], ReadS[_coconut_typevar_A_8]], d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_8, str])]:  #202 (line in Coconut source)
    """
    readsData :: (String -> ReadS a) -> Int -> ReadS a
    -- reads a constructor application, parenthesized if it has to be, from
    --  a parser for what follows each constructor name; e.g.
    --      readsData(name => s => (
    --          [*readsUnaryWith(readsPrec, "A", A, name, s), *readsUnaryWith(readsPrec, "B", B, name, s)]
    --      ), d, s)
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(readParen(  #211 (line in Coconut source)
        d > 10, lambda r: [result for name, rest in lex(r) for result in reader(name)(rest)])  #212 (line in Coconut source)
        )(s)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsData)  #202 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #216 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #216 (line in Coconut source)

def readsUnaryWith(  #216 (line in Coconut source)
    rp: _coconut.typing.Callable[[int, str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_9, str])]],  #217 (line in Coconut source)
    name: str,  #218 (line in Coconut source)
    cons: _coconut.typing.Callable[[_coconut_typevar_A_9], _coconut_typevar_R_0],  #219 (line in Coconut source)
    found: str,  #220 (line in Coconut source)
    s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_R_0,  #221 (line in Coconut source)
    str])]:  #222 (line in Coconut source)
    """
    readsUnaryWith :: (Int -> ReadS a) -> String -> (a -> t) -> String -> ReadS t
    -- the argument of the unary constructor cons, if the name that was
    --  found is its name
    """  #227 (line in Coconut source)
    return [(cons(x), rest) for x, rest in rp(11, s)] if found == name else []  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsUnaryWith)  #216 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #231 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #231 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #231 (line in Coconut source)

def readsBinaryWith(  #231 (line in Coconut source)
    rp1: _coconut.typing.Callable[[int, str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_10, str])]],  #232 (line in Coconut source)
    rp2: _coconut.typing.Callable[[int, str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_B_6, str])]],  #233 (line in Coconut source)
    name: str,  #234 (line in Coconut source)
    cons: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_B_6], _coconut_typevar_R_1],  #235 (line in Coconut source)
    found: str,  #236 (line in Coconut source)
    s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_R_1,  #237 (line in Coconut source)
    str])]:  #238 (line in Coconut source)
    """
    readsBinaryWith :: (Int -> ReadS a) -> (Int -> ReadS b) -> String -> (a -> b -> t) -> String -> ReadS t
    """  #241 (line in Coconut source)
    return (  #242 (line in Coconut source)
        [(cons(x, y), rest2) for x, rest1 in rp1(11, s) for y, rest2 in rp2(11, rest1)]  #243 (line in Coconut source)
        if found == name  #244 (line in Coconut source)
        else [])  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsBinaryWith)  #231 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def readData(reader: ReadPrec[_coconut_typevar_A_11]) -> ReadPrec[_coconut_typevar_A_11]:  #249 (line in Coconut source)
    """
    readData :: ReadPrec a -> ReadPrec a
    -- readsData for a ReadPrec, made with readUnaryWith and readBinaryWith
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(parens)(prec(10, reader))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readData)  #249 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #257 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #260 (line in Coconut source)
def readUnaryWith(rp: ReadPrec[_coconut_typevar_A_12], name: str, cons: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_R_2]) -> ReadPrec[_coconut_typevar_R_2]:  #257 (line in Coconut source)
    """
    readUnaryWith :: ReadPrec a -> String -> (a -> t) -> ReadPrec t
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(expectP(Ident(name)).__bind__)(lambda _: step(rp).__fmap__(cons))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readUnaryWith)  #257 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #264 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #264 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def readBinaryWith(  #264 (line in Coconut source)
    rp1: ReadPrec[_coconut_typevar_A_13],  #265 (line in Coconut source)
    rp2: ReadPrec[_coconut_typevar_B_7],  #266 (line in Coconut source)
    name: str,  #267 (line in Coconut source)
    cons: _coconut.typing.Callable[[_coconut_typevar_A_13, _coconut_typevar_B_7], _coconut_typevar_R_3]  #268 (line in Coconut source)
    ) -> ReadPrec[_coconut_typevar_R_3]:  #269 (line in Coconut source)
    """
    readBinaryWith :: ReadPrec a -> ReadPrec b -> String -> (a -> b -> t) -> ReadPrec t
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(expectP(Ident(name)).__bind__)(  #273 (line in Coconut source)
        lambda _: step(rp1).__bind__(lambda x: step(rp2).__fmap__(lambda y: cons(x, y))))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readBinaryWith)  #264 (line in Coconut source)


__all__ = [  #278 (line in Coconut source)
    "liftEq",  #279 (line in Coconut source)
    "liftCompare",  #280 (line in Coconut source)
    "liftShowsPrec",  #281 (line in Coconut source)
    "liftEq2",  #282 (line in Coconut source)
    "liftCompare2",  #283 (line in Coconut source)
    "liftShowsPrec2",  #284 (line in Coconut source)
    "eq1",  #285 (line in Coconut source)
    "compare1",  #286 (line in Coconut source)
    "showsPrec1",  #287 (line in Coconut source)
    "eq2",  #288 (line in Coconut source)
    "compare2",  #289 (line in Coconut source)
    "showsPrec2",  #290 (line in Coconut source)
    "showsUnaryWith",  #291 (line in Coconut source)
    "showsBinaryWith",  #292 (line in Coconut source)
    "readsPrec1",  #293 (line in Coconut source)
    "readsData",  #294 (line in Coconut source)
    "readsUnaryWith",  #295 (line in Coconut source)
    "readsBinaryWith",  #296 (line in Coconut source)
    "readData",  #297 (line in Coconut source)
    "readUnaryWith",  #298 (line in Coconut source)
    "readBinaryWith"]  #299 (line in Coconut source)
