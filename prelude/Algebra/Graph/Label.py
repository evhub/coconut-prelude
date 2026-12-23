#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfebf2186

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Algebra/Graph/Label.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Label (from the algebraic-graphs package): labels for the
edges of Algebra.Graph.Labelled's graphs.

A label is a Semiring: <+> puts together the labels of two edges between the
same vertices (it's mappend, whose mempty, or zero, means that there's no
edge), and <.> the labels of two edges one after the other, whose one is the
label of a path that goes nowhere. If it has a star too, then the closure of
a graph finds the label of all of the paths between any two vertices:

    Distance          the length of the shortest path
    Capacity          the greatest capacity of any path
    Count             the number of paths
    Any               whether there's a path
    Label             a regular expression of the paths
    PowerSet, Minimum all of the paths, or the least of them
    Optimum           the best paths by one label, with another one of those

These are instances of Data.Semiring's classes, whose plus is <+>.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #22 (line in Coconut source)

from prelude.base.classes import asTypeOf  #24 (line in Coconut source)
from prelude.base.classes import mappend  #24 (line in Coconut source)
from prelude.base.classes import mempty  #24 (line in Coconut source)
from prelude.base.instances import instance  #25 (line in Coconut source)
from prelude.base.newtype import Newtype  #26 (line in Coconut source)
from prelude.base.show import showParen  #27 (line in Coconut source)
from prelude.base.show import showsPrec  #27 (line in Coconut source)
from prelude.base.show import showString  #27 (line in Coconut source)
from prelude.base.show import show  #27 (line in Coconut source)
from prelude.base.types import Just  #28 (line in Coconut source)
from prelude.base.types import Maybe  #28 (line in Coconut source)
from prelude.base.types import nothing  #28 (line in Coconut source)
from prelude.util import deriving  #29 (line in Coconut source)
from prelude.Data.Monoid import Any  #30 (line in Coconut source)
from prelude.Data.Semiring import one  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Data.Semiring import plus  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Data.Semiring import times  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Data.Sequence import Seq  #32 (line in Coconut source)
from prelude.Data.Star import star  # NOQA (re-exported)  #33 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)

@_coconut_tco  #40 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #40 (line in Coconut source)
    """(<+>) :: Semigroup a => a -> a -> a -- mappend"""  #41 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(x, y)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U3e)  #40 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def _coconut_op_U3c_U2e_U3e(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #45 (line in Coconut source)
    """(<.>) :: Semiring a => a -> a -> a -- times"""  #46 (line in Coconut source)
    return _coconut_tail_call_of(times)(x, y)  #47 (line in Coconut source)


#: zero :: Monoid a => a -- mempty
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U3e)  #45 (line in Coconut source)


zero: T.Any = mempty  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


class _Semiring():  #54 (line in Coconut source)
    """What a Monoid needs to be one of Data.Semiring's too."""  #55 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)

    @_coconut_tco  #58 (line in Coconut source)
    def __plus__(self, other: T.Any) -> T.Any:  #58 (line in Coconut source)
        return _coconut_tail_call_of(mappend)(self, other)  #58 (line in Coconut source)


    @_coconut_tco  # type: ignore  #60 (line in Coconut source)
    def __zero__(self) -> T.Any:  # type: ignore  #60 (line in Coconut source)
        return _coconut_tail_call_of(self.__mempty__)()  # type: ignore  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore  #60 (line in Coconut source)

@instance(Any)  #63 (line in Coconut source)
class _SemiringAny():  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __plus__(self: T.Any, other: Any) -> Any:  #65 (line in Coconut source)
        return _coconut_tail_call_of(mappend)(self, other)  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __times__(self: T.Any, other: Any) -> Any:  #67 (line in Coconut source)
        return _coconut_tail_call_of(Any)(self.getAny and other.getAny)  #67 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def __zero__() -> Any:  #70 (line in Coconut source)
        return _coconut_tail_call_of(Any)(False)  #70 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def __one__() -> Any:  #73 (line in Coconut source)
        return _coconut_tail_call_of(Any)(True)  #73 (line in Coconut source)


    @staticmethod  #75 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def __star__() -> Any:  #76 (line in Coconut source)
        return _coconut_tail_call_of(Any)(True)  #76 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #76 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.data_ops, _coconut.typing.Tuple['_coconut.typing.Optional[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #80 (line in Coconut source)
        __match_args__ = ('finite',)  #80 (line in Coconut source)
        def __new__(cls, finite: '_coconut.typing.Optional[_coconut_typevar_A_2]'):  #80 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def finite(self) -> '_coconut.typing.Optional[_coconut_typevar_A_2]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.NamedTuple("NonNegative", [("finite", '_coconut.typing.Optional[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #80 (line in Coconut source)
        __slots__ = ()  #80 (line in Coconut source)
@derive_data_methods  #79 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #80 (line in Coconut source)
    """
    data NonNegative a -- a number that's at least 0, or infinite (where finite is None)
    """  #83 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('finite',)  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        finite: _coconut.typing.Optional[_coconut_typevar_A_2]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (finite,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

    @_coconut_tco  #84 (line in Coconut source)
    def __show__(self) -> str:  #84 (line in Coconut source)
        if self.finite is None:  #84 (line in Coconut source)
            return "infinite"  #84 (line in Coconut source)
        return _coconut_tail_call_of(show)(self.finite)  #84 (line in Coconut source)


    def __lt__(self, other: tuple) -> bool:  #86 (line in Coconut source)
        return _amount(self) < _amount(other)  #86 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #88 (line in Coconut source)
    def __add__(self, other: T.Any) -> NonNegative[T.Any]:  # type: ignore[override]  #88 (line in Coconut source)
        return _coconut_tail_call_of(_lifted)((_coconut.operator.add), self, other)  # type: ignore[override]  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __radd__(self, other: T.Any) -> NonNegative[T.Any]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(_lifted)((_coconut.operator.add), self, other)  #90 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #92 (line in Coconut source)
    def __mul__(self, other: T.Any) -> NonNegative[T.Any]:  # type: ignore[override]  #92 (line in Coconut source)
# (0 times infinity is 0)
        if 0 in (self.finite, _nonnegative(other).finite):  #94 (line in Coconut source)
            return _coconut_tail_call_of(unsafeFinite)(0)  #94 (line in Coconut source)
        return _coconut_tail_call_of(_lifted)((_coconut.operator.mul), self, other)  #94 (line in Coconut source)


    def __rmul__(self, other: T.Any) -> NonNegative[T.Any]:  # type: ignore[override]  #96 (line in Coconut source)
        return self * other  # type: ignore[override]  #96 (line in Coconut source)


    @staticmethod  #98 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def __minBound__() -> NonNegative[T.Any]:  #99 (line in Coconut source)
        return _coconut_tail_call_of(unsafeFinite)(0)  #99 (line in Coconut source)


    @staticmethod  #101 (line in Coconut source)
    def __maxBound__() -> NonNegative[T.Any]:  #102 (line in Coconut source)
        return infinite  #102 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('finite',))  #102 (line in Coconut source)

def _amount(x: T.Any) -> T.Any:  #105 (line in Coconut source)
    return float("inf") if x.finite is None else x.finite  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_amount)  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _nonnegative(x: T.Any) -> NonNegative[T.Any]:  #108 (line in Coconut source)
    """Where a number is one that has to be nonnegative, as a literal is in Haskell."""  #109 (line in Coconut source)
    if (isinstance)(x, NonNegative):  #110 (line in Coconut source)
        return x  #111 (line in Coconut source)
    if x < 0:  #112 (line in Coconut source)
        raise ValueError("NonNegative values cannot be negative")  #113 (line in Coconut source)
    return _coconut_tail_call_of(NonNegative)(x)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonnegative)  #108 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _lifted(op: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: NonNegative[T.Any], y: T.Any) -> NonNegative[T.Any]:  #117 (line in Coconut source)
    other = _nonnegative(y)  #118 (line in Coconut source)
    if x.finite is None or other.finite is None:  #119 (line in Coconut source)
        return infinite  #119 (line in Coconut source)
    return _coconut_tail_call_of(NonNegative)(op(x.finite, other.finite))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lifted)  #117 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def finite(x: _coconut_typevar_A_3) -> Maybe[NonNegative[_coconut_typevar_A_3]]:  #122 (line in Coconut source)
    """finite :: (Num a, Ord a) => a -> Maybe (NonNegative a) -- Nothing for a negative number"""  #123 (line in Coconut source)
    if x < 0:  # type: ignore  #124 (line in Coconut source)
        return nothing  # type: ignore  #124 (line in Coconut source)
    return _coconut_tail_call_of(Just)(NonNegative(x))  # type: ignore  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finite)  #122 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def finiteWord(x: int) -> NonNegative[int]:  #127 (line in Coconut source)
    """finiteWord :: Word -> NonNegative Word"""  #128 (line in Coconut source)
    return _coconut_tail_call_of(_nonnegative)(x)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finiteWord)  #127 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def unsafeFinite(x: _coconut_typevar_A_4) -> NonNegative[_coconut_typevar_A_4]:  #132 (line in Coconut source)
    """unsafeFinite :: a -> NonNegative a -- without a check"""  #133 (line in Coconut source)
    return _coconut_tail_call_of(NonNegative)(x)  #134 (line in Coconut source)


#: infinite :: NonNegative a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFinite)  #132 (line in Coconut source)


infinite: NonNegative[T.Any] = NonNegative(None)  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def getFinite(x: NonNegative[_coconut_typevar_A_5]) -> Maybe[_coconut_typevar_A_5]:  #141 (line in Coconut source)
    """getFinite :: NonNegative a -> Maybe a"""  #142 (line in Coconut source)
    if x.finite is None:  #143 (line in Coconut source)
        return nothing  #143 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x.finite)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFinite)  #141 (line in Coconut source)


class _Amount(_Semiring):  #146 (line in Coconut source)
    """The labels that are a NonNegative."""  #147 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    _infinity: str  #149 (line in Coconut source)

    @_coconut_tco  #151 (line in Coconut source)
    def __show__(self: T.Any) -> str:  #151 (line in Coconut source)
        if self.amount.finite is None:  #151 (line in Coconut source)
            return self._infinity  #151 (line in Coconut source)
        return _coconut_tail_call_of(show)(self.amount.finite)  #151 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #151 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #155 (line in Coconut source)
if TYPE_CHECKING:  #155 (line in Coconut source)
    class _coconut_data_fields_Distance(_coconut.typing.Tuple['NonNegative[_coconut_typevar_A_6]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6]):  #155 (line in Coconut source)
        __match_args__ = ('amount',)  #155 (line in Coconut source)
        def __new__(cls, amount: 'NonNegative[_coconut_typevar_A_6]'):  #155 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #155 (line in Coconut source)
        @_coconut.property  #155 (line in Coconut source)
        def amount(self) -> 'NonNegative[_coconut_typevar_A_6]':  #155 (line in Coconut source)
            raise _coconut.NotImplementedError()  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    class _coconut_data_fields_Distance(_coconut.typing.NamedTuple("Distance", [("amount", 'NonNegative[_coconut_typevar_A_6]')]), _coconut.typing.Generic[_coconut_typevar_A_6]):  #155 (line in Coconut source)
        __slots__ = ()  #155 (line in Coconut source)
@derive_data_methods  #154 (line in Coconut source)
class Distance(_coconut_data_fields_Distance[_coconut_typevar_A_6], _Amount, _coconut.typing.Generic[_coconut_typevar_A_6]):  #155 (line in Coconut source)
    """
    newtype Distance a -- of the shortest path, where zero is infinitely far
    """  #158 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('amount',)  #155 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #155 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #155 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        amount: NonNegative[_coconut_typevar_A_6]  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)
    _infinity = "distance infinite"  #159 (line in Coconut source)

    def __lt__(self, other: tuple) -> bool:  #161 (line in Coconut source)
        return self.amount < other[0]  #161 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> Distance[_coconut_typevar_A_6]:  #163 (line in Coconut source)
        return min(self, other)  #163 (line in Coconut source)


    @staticmethod  #165 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def __mempty__() -> Distance[T.Any]:  #166 (line in Coconut source)
        return _coconut_tail_call_of(Distance)(infinite)  #166 (line in Coconut source)


    @_coconut_tco  #168 (line in Coconut source)
    def __times__(self, other: T.Any) -> Distance[_coconut_typevar_A_6]:  #168 (line in Coconut source)
        return _coconut_tail_call_of(Distance)(self.amount + other.amount)  #168 (line in Coconut source)


    @staticmethod  #170 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def __one__() -> Distance[T.Any]:  #171 (line in Coconut source)
        return _coconut_tail_call_of(distance)(0)  #171 (line in Coconut source)


    @_coconut_tco  #173 (line in Coconut source)
    def __star__(self) -> Distance[T.Any]:  #173 (line in Coconut source)
        return _coconut_tail_call_of(distance)(0)  #173 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #173 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def distance(x: _coconut.typing.Union[NonNegative[_coconut_typevar_A_7], _coconut_typevar_A_7]) -> Distance[_coconut_typevar_A_7]:  #176 (line in Coconut source)
    """distance :: NonNegative a -> Distance a"""  #177 (line in Coconut source)
    return _coconut_tail_call_of(Distance)(_nonnegative(x))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distance)  #176 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #181 (line in Coconut source)

def getDistance(x: Distance[_coconut_typevar_A_8]) -> NonNegative[_coconut_typevar_A_8]:  #181 (line in Coconut source)
    """getDistance :: Distance a -> NonNegative a"""  #182 (line in Coconut source)
    return x.amount  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDistance)  #181 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #187 (line in Coconut source)
if TYPE_CHECKING:  #187 (line in Coconut source)
    class _coconut_data_fields_Capacity(_coconut.typing.Tuple['NonNegative[_coconut_typevar_A_9]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #187 (line in Coconut source)
        __match_args__ = ('amount',)  #187 (line in Coconut source)
        def __new__(cls, amount: 'NonNegative[_coconut_typevar_A_9]'):  #187 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #187 (line in Coconut source)
        @_coconut.property  #187 (line in Coconut source)
        def amount(self) -> 'NonNegative[_coconut_typevar_A_9]':  #187 (line in Coconut source)
            raise _coconut.NotImplementedError()  #187 (line in Coconut source)
else:  #187 (line in Coconut source)
    class _coconut_data_fields_Capacity(_coconut.typing.NamedTuple("Capacity", [("amount", 'NonNegative[_coconut_typevar_A_9]')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #187 (line in Coconut source)
        __slots__ = ()  #187 (line in Coconut source)
@derive_data_methods  #186 (line in Coconut source)
class Capacity(_coconut_data_fields_Capacity[_coconut_typevar_A_9], _Amount, _coconut.typing.Generic[_coconut_typevar_A_9]):  #187 (line in Coconut source)
    """
    newtype Capacity a -- of the widest path, whose capacity is that of its narrowest edge
    """  #190 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('amount',)  #187 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #187 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #187 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        amount: NonNegative[_coconut_typevar_A_9]  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)
    _infinity = "capacity infinite"  #191 (line in Coconut source)

    def __lt__(self, other: tuple) -> bool:  #193 (line in Coconut source)
        return self.amount < other[0]  #193 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> Capacity[_coconut_typevar_A_9]:  #195 (line in Coconut source)
        return max(self, other)  #195 (line in Coconut source)


    @staticmethod  #197 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def __mempty__() -> Capacity[T.Any]:  #198 (line in Coconut source)
        return _coconut_tail_call_of(capacity)(0)  #198 (line in Coconut source)


    def __times__(self, other: T.Any) -> Capacity[_coconut_typevar_A_9]:  #200 (line in Coconut source)
        return min(self, other)  #200 (line in Coconut source)


    @staticmethod  #202 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def __one__() -> Capacity[T.Any]:  #203 (line in Coconut source)
        return _coconut_tail_call_of(Capacity)(infinite)  #203 (line in Coconut source)


    @_coconut_tco  #205 (line in Coconut source)
    def __star__(self) -> Capacity[T.Any]:  #205 (line in Coconut source)
        return _coconut_tail_call_of(Capacity)(infinite)  #205 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #205 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #208 (line in Coconut source)

@_coconut_tco  #208 (line in Coconut source)
def capacity(x: _coconut.typing.Union[NonNegative[_coconut_typevar_A_10], _coconut_typevar_A_10]) -> Capacity[_coconut_typevar_A_10]:  #208 (line in Coconut source)
    """capacity :: NonNegative a -> Capacity a"""  #209 (line in Coconut source)
    return _coconut_tail_call_of(Capacity)(_nonnegative(x))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capacity)  #208 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #213 (line in Coconut source)

def getCapacity(x: Capacity[_coconut_typevar_A_11]) -> NonNegative[_coconut_typevar_A_11]:  #213 (line in Coconut source)
    """getCapacity :: Capacity a -> NonNegative a"""  #214 (line in Coconut source)
    return x.amount  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCapacity)  #213 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #219 (line in Coconut source)
if TYPE_CHECKING:  #219 (line in Coconut source)
    class _coconut_data_fields_Count(_coconut.typing.Tuple['NonNegative[_coconut_typevar_A_12]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_12]):  #219 (line in Coconut source)
        __match_args__ = ('amount',)  #219 (line in Coconut source)
        def __new__(cls, amount: 'NonNegative[_coconut_typevar_A_12]'):  #219 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #219 (line in Coconut source)
        @_coconut.property  #219 (line in Coconut source)
        def amount(self) -> 'NonNegative[_coconut_typevar_A_12]':  #219 (line in Coconut source)
            raise _coconut.NotImplementedError()  #219 (line in Coconut source)
else:  #219 (line in Coconut source)
    class _coconut_data_fields_Count(_coconut.typing.NamedTuple("Count", [("amount", 'NonNegative[_coconut_typevar_A_12]')]), _coconut.typing.Generic[_coconut_typevar_A_12]):  #219 (line in Coconut source)
        __slots__ = ()  #219 (line in Coconut source)
@derive_data_methods  #218 (line in Coconut source)
class Count(_coconut_data_fields_Count[_coconut_typevar_A_12], _Amount, _coconut.typing.Generic[_coconut_typevar_A_12]):  #219 (line in Coconut source)
    """
    newtype Count a -- of the paths
    """  #222 (line in Coconut source)
    __slots__ = ()  #219 (line in Coconut source)
    _coconut_is_data = True  #219 (line in Coconut source)
    __match_args__ = ('amount',)  #219 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #219 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #219 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #219 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #219 (line in Coconut source)
    def __eq__(self, other):  #219 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #219 (line in Coconut source)
    def __hash__(self):  #219 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        amount: NonNegative[_coconut_typevar_A_12]  #219 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #219 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #219 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #219 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #219 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #219 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #219 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #219 (line in Coconut source)
    _infinity = "count infinite"  #223 (line in Coconut source)

    def __lt__(self, other: tuple) -> bool:  #225 (line in Coconut source)
        return self.amount < other[0]  #225 (line in Coconut source)


    @_coconut_tco  #227 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> Count[_coconut_typevar_A_12]:  #227 (line in Coconut source)
        return _coconut_tail_call_of(Count)(self.amount + other.amount)  #227 (line in Coconut source)


    @staticmethod  #229 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    def __mempty__() -> Count[T.Any]:  #230 (line in Coconut source)
        return _coconut_tail_call_of(count)(0)  #230 (line in Coconut source)


    @_coconut_tco  #232 (line in Coconut source)
    def __times__(self, other: T.Any) -> Count[_coconut_typevar_A_12]:  #232 (line in Coconut source)
        return _coconut_tail_call_of(Count)(self.amount * other.amount)  #232 (line in Coconut source)


    @staticmethod  #234 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    def __one__() -> Count[T.Any]:  #235 (line in Coconut source)
        return _coconut_tail_call_of(count)(1)  #235 (line in Coconut source)


    @_coconut_tco  #237 (line in Coconut source)
    def __star__(self) -> Count[T.Any]:  #237 (line in Coconut source)
        if self.amount.finite != 0:  #237 (line in Coconut source)
            return _coconut_tail_call_of(Count)(infinite)  #237 (line in Coconut source)
        return _coconut_tail_call_of(count)(1)  #237 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #237 (line in Coconut source)

_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #240 (line in Coconut source)

@_coconut_tco  #240 (line in Coconut source)
def count(x: _coconut.typing.Union[NonNegative[_coconut_typevar_A_13], _coconut_typevar_A_13]) -> Count[_coconut_typevar_A_13]:  #240 (line in Coconut source)
    """count :: NonNegative a -> Count a"""  #241 (line in Coconut source)
    return _coconut_tail_call_of(Count)(_nonnegative(x))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #240 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #245 (line in Coconut source)

def getCount(x: Count[_coconut_typevar_A_14]) -> NonNegative[_coconut_typevar_A_14]:  #245 (line in Coconut source)
    """getCount :: Count a -> NonNegative a"""  #246 (line in Coconut source)
    return x.amount  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCount)  #245 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #251 (line in Coconut source)
if TYPE_CHECKING:  #251 (line in Coconut source)
    class _coconut_data_fields_Minimum(_coconut.typing.Tuple['Maybe[_coconut_typevar_A_15]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_15]):  #251 (line in Coconut source)
        __match_args__ = ('found',)  #251 (line in Coconut source)
        def __new__(cls, found: 'Maybe[_coconut_typevar_A_15]'):  #251 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #251 (line in Coconut source)
        @_coconut.property  #251 (line in Coconut source)
        def found(self) -> 'Maybe[_coconut_typevar_A_15]':  #251 (line in Coconut source)
            raise _coconut.NotImplementedError()  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    class _coconut_data_fields_Minimum(_coconut.typing.NamedTuple("Minimum", [("found", 'Maybe[_coconut_typevar_A_15]')]), _coconut.typing.Generic[_coconut_typevar_A_15]):  #251 (line in Coconut source)
        __slots__ = ()  #251 (line in Coconut source)
@derive_data_methods  #250 (line in Coconut source)
class Minimum(_coconut_data_fields_Minimum[_coconut_typevar_A_15], _Semiring, _coconut.typing.Generic[_coconut_typevar_A_15]):  #251 (line in Coconut source)
    """
    newtype Minimum a -- the least of some values of a Monoid, which <.> puts together; zero is noMinimum
    """  #254 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ('found',)  #251 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        found: Maybe[_coconut_typevar_A_15]  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (found,) = _coconut.data_field_getters(1)  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)

    @_coconut_tco  # type: ignore  #255 (line in Coconut source)
    def __show__(self) -> str:  # type: ignore  #255 (line in Coconut source)
        if self.found == nothing:  # type: ignore  #255 (line in Coconut source)
            return "one"  # type: ignore  #255 (line in Coconut source)
        return _coconut_tail_call_of(show)(self.found.x)  # type: ignore  #255 (line in Coconut source)


    def __lt__(self, other: tuple) -> bool:  #257 (line in Coconut source)
        if (isinstance)(self.found, Just):  #258 (line in Coconut source)
            return not (isinstance)(other[0], Just) or (((asTypeOf)(self.found.x, other[0].x)) < ((asTypeOf)(other[0].x, self.found.x)))  # type: ignore  #259 (line in Coconut source)
        return False  #262 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> Minimum[_coconut_typevar_A_15]:  #264 (line in Coconut source)
        return min(self, other)  #264 (line in Coconut source)


    @staticmethod  #266 (line in Coconut source)
    def __mempty__() -> Minimum[T.Any]:  #267 (line in Coconut source)
        return noMinimum  #267 (line in Coconut source)


    @_coconut_tco  #269 (line in Coconut source)
    def __times__(self, other: T.Any) -> Minimum[_coconut_typevar_A_15]:  #269 (line in Coconut source)
        if (isinstance)(self.found, Just) and other.found != nothing:  #272 (line in Coconut source)
            return _coconut_tail_call_of(minimum_)(  #270 (line in Coconut source)
                mappend(self.found.x, other.found.x))  #271 (line in Coconut source)
        return noMinimum  #272 (line in Coconut source)


    @_coconut_tco  #274 (line in Coconut source)
    def __one__(self) -> Minimum[T.Any]:  #274 (line in Coconut source)
        return _coconut_tail_call_of(minimum_)((asTypeOf)(mempty, self.found.x) if (isinstance)(self.found, Just) else mempty)  #275 (line in Coconut source)


    @_coconut_tco  #277 (line in Coconut source)
    def __star__(self) -> Minimum[T.Any]:  #277 (line in Coconut source)
        """Since mempty is the least value of a Monoid like list or str, this is one."""  #278 (line in Coconut source)
        return _coconut_tail_call_of(self.__one__)()  #279 (line in Coconut source)


#: noMinimum :: Minimum a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('found',))  #279 (line in Coconut source)

noMinimum: Minimum[T.Any] = Minimum(nothing)  #283 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #283 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #286 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def minimum_(x: _coconut_typevar_A_16) -> Minimum[_coconut_typevar_A_16]:  #286 (line in Coconut source)
    """pure, for a Minimum"""  #287 (line in Coconut source)
    return _coconut_tail_call_of(Minimum)(Just(x))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum_)  #286 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #291 (line in Coconut source)

def getMinimum(x: Minimum[_coconut_typevar_A_17]) -> Maybe[_coconut_typevar_A_17]:  #291 (line in Coconut source)
    """getMinimum :: Minimum a -> Maybe a"""  #292 (line in Coconut source)
    return x.found  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMinimum)  #291 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #296 (line in Coconut source)
if TYPE_CHECKING:  #296 (line in Coconut source)
    class _coconut_data_fields_PowerSet(_coconut.typing.Tuple['T.FrozenSet[_coconut_typevar_A_18]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_18]):  #296 (line in Coconut source)
        __match_args__ = ('getPowerSet',)  #296 (line in Coconut source)
        def __new__(cls, getPowerSet: 'T.FrozenSet[_coconut_typevar_A_18]'):  #296 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #296 (line in Coconut source)
        @_coconut.property  #296 (line in Coconut source)
        def getPowerSet(self) -> 'T.FrozenSet[_coconut_typevar_A_18]':  #296 (line in Coconut source)
            raise _coconut.NotImplementedError()  #296 (line in Coconut source)
else:  #296 (line in Coconut source)
    class _coconut_data_fields_PowerSet(_coconut.typing.NamedTuple("PowerSet", [("getPowerSet", 'T.FrozenSet[_coconut_typevar_A_18]')]), _coconut.typing.Generic[_coconut_typevar_A_18]):  #296 (line in Coconut source)
        __slots__ = ()  #296 (line in Coconut source)
class PowerSet(_coconut_data_fields_PowerSet[_coconut_typevar_A_18], Newtype, _Semiring, _coconut.typing.Generic[_coconut_typevar_A_18]):  #296 (line in Coconut source)
    """
    newtype PowerSet a = PowerSet {getPowerSet :: Set a}
    -- all of some values of a Monoid, which <.> puts together in every way
    """  #300 (line in Coconut source)
    __slots__ = ()  #296 (line in Coconut source)
    _coconut_is_data = True  #296 (line in Coconut source)
    __match_args__ = ('getPowerSet',)  #296 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #296 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #296 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #296 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #296 (line in Coconut source)
    def __eq__(self, other):  #296 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #296 (line in Coconut source)
    def __hash__(self):  #296 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #296 (line in Coconut source)
    if not TYPE_CHECKING:  #296 (line in Coconut source)
        getPowerSet: T.FrozenSet[_coconut_typevar_A_18]  #296 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #296 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #296 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #296 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #296 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #296 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPowerSet,) = _coconut.data_field_getters(1)  #296 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #296 (line in Coconut source)

    def __mappend__(self, other: T.Any) -> PowerSet[_coconut_typevar_A_18]:  #301 (line in Coconut source)
        return PowerSet(self.getPowerSet | other.getPowerSet)  #301 (line in Coconut source)


    @staticmethod  #303 (line in Coconut source)
    def __mempty__() -> PowerSet[T.Any]:  #304 (line in Coconut source)
        return PowerSet(_coconut.frozenset())  #304 (line in Coconut source)


    def __times__(self, other: T.Any) -> PowerSet[_coconut_typevar_A_18]:  #306 (line in Coconut source)
        return PowerSet(_coconut.frozenset([*(mappend(x, y) for x in self.getPowerSet for y in other.getPowerSet)]))  #307 (line in Coconut source)


    def __one__(self) -> PowerSet[T.Any]:  #309 (line in Coconut source)
        return PowerSet(_coconut.frozenset([(asTypeOf)(mempty, next(iter(self.getPowerSet), mempty))]))  #309 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPowerSet',))  #309 (line in Coconut source)

_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #312 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #335 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Label: 'Label[_coconut.typing.Any]'  #312 (line in Coconut source)
class _coconut_union_Label(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_19]):  #312 (line in Coconut source)
    """
    data Label a -- a free semiring with a star, which is a regular expression
    """  #315 (line in Coconut source)
    __slots__ = ()  #312 (line in Coconut source)
    if TYPE_CHECKING:  #312 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Label[_coconut.typing.Any]], ...]]'  #312 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Label[_coconut.typing.Any]]]'  #312 (line in Coconut source)
    else:  #312 (line in Coconut source)
        _coconut_union_variants = ('Zero', 'One', 'Symbol', 'Either_', 'Then', 'Star')  #312 (line in Coconut source)

    if TYPE_CHECKING:  #324 (line in Coconut source)
        @_coconut_tco  #324 (line in Coconut source)
        def __showsPrec__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]], d: int) -> (_coconut.typing.Callable[[str], str]):  # pyright: ignore[reportGeneralTypeIssues]  #324 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #324 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]], d: int) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #324 (line in Coconut source)
            if _coconut.isinstance(self, Zero) or _coconut.isinstance(self, One) or _coconut.isinstance(self, Symbol) or _coconut.isinstance(self, Either_) or _coconut.isinstance(self, Then) or _coconut.isinstance(self, Star):  #324 (line in Coconut source)
                pass  #324 (line in Coconut source)
            else:  #324 (line in Coconut source)
                _coconut.match_must_be_total(self)  #324 (line in Coconut source)

    else:  #324 (line in Coconut source)
        @_coconut_tco  #324 (line in Coconut source)
        @_coconut_match_params('1 self, d', {"d": 'int', "return": '(_coconut.typing.Callable[[str], str])'}, classdict=_coconut.locals())  #325 (line in Coconut source)
        def __showsPrec__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #324 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #324 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #324 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #324 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #324 (line in Coconut source)
            if TYPE_CHECKING:  #324 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #324 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #324 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #324 (line in Coconut source)
            if not _coconut_match_check_0:  #326 (line in Coconut source)
                if _coconut_match_args_len == 2:  #326 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #326 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Zero):  #326 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Zero and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Zero, 'Zero', 0)  #326 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #326 (line in Coconut source)
                            if not _coconut_match_kwargs:  #326 (line in Coconut source)
                                _coconut_match_check_0 = True  #326 (line in Coconut source)
                if _coconut_match_check_0:  #326 (line in Coconut source)

                    return _coconut_tail_call_of(showString)("0")  #326 (line in Coconut source)

            if not _coconut_match_check_0:  #327 (line in Coconut source)
                if TYPE_CHECKING:  #327 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #327 (line in Coconut source)
                if _coconut_match_args_len == 2:  #327 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #327 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, One):  #327 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is One and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, One, 'One', 0)  #327 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #327 (line in Coconut source)
                            if not _coconut_match_kwargs:  #327 (line in Coconut source)
                                _coconut_match_check_0 = True  #327 (line in Coconut source)
                if _coconut_match_check_0:  #327 (line in Coconut source)

                    return _coconut_tail_call_of(showString)("1")  #327 (line in Coconut source)

            if not _coconut_match_check_0:  #328 (line in Coconut source)
                if TYPE_CHECKING:  #328 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #328 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #328 (line in Coconut source)
                    x = _coconut_sentinel  #328 (line in Coconut source)
                if _coconut_match_args_len == 2:  #328 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #328 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Symbol):  #328 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Symbol and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Symbol, 'Symbol', 1)  #328 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #328 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #328 (line in Coconut source)
                            if not _coconut_match_kwargs:  #328 (line in Coconut source)
                                _coconut_match_check_0 = True  #328 (line in Coconut source)
                if _coconut_match_check_0:  #328 (line in Coconut source)
                    x = _coconut_match_set_name_x  #328 (line in Coconut source)

                    return _coconut_tail_call_of(showString)(show(x))  #328 (line in Coconut source)

            if not _coconut_match_check_0:  #329 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #329 (line in Coconut source)
                if TYPE_CHECKING:  #329 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #329 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #329 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #329 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #329 (line in Coconut source)
                    x = _coconut_sentinel  #329 (line in Coconut source)
                    y = _coconut_sentinel  #329 (line in Coconut source)
                    d = _coconut_sentinel  #329 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #329 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #329 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Either_):  #329 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Either_ and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, Either_, 'Either_', 2)  #329 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_7  #329 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #329 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #329 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_8[1]  #329 (line in Coconut source)
                            if not _coconut_match_kwargs:  #329 (line in Coconut source)
                                _coconut_match_check_0 = True  #329 (line in Coconut source)
                if _coconut_match_check_0:  #329 (line in Coconut source)
                    x = _coconut_match_set_name_x  #329 (line in Coconut source)
                    y = _coconut_match_set_name_y  #329 (line in Coconut source)
                    d = _coconut_match_set_name_d  #329 (line in Coconut source)

                    return _coconut_tail_call_of(showParen)(d >= 6, lambda s: showsPrec(6, x)(" | " + showsPrec(6, y)(s)))  #329 (line in Coconut source)

            if not _coconut_match_check_0:  #330 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #330 (line in Coconut source)
                if TYPE_CHECKING:  #330 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #330 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #330 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #330 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #330 (line in Coconut source)
                    x = _coconut_sentinel  #330 (line in Coconut source)
                    y = _coconut_sentinel  #330 (line in Coconut source)
                    d = _coconut_sentinel  #330 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #330 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #330 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Then):  #330 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Then and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, Then, 'Then', 2)  #330 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_10  #330 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #330 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #330 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_11[1]  #330 (line in Coconut source)
                            if not _coconut_match_kwargs:  #330 (line in Coconut source)
                                _coconut_match_check_0 = True  #330 (line in Coconut source)
                if _coconut_match_check_0:  #330 (line in Coconut source)
                    x = _coconut_match_set_name_x  #330 (line in Coconut source)
                    y = _coconut_match_set_name_y  #330 (line in Coconut source)
                    d = _coconut_match_set_name_d  #330 (line in Coconut source)

                    return _coconut_tail_call_of(showParen)(d >= 7, lambda s: showsPrec(7, x)(" ; " + showsPrec(7, y)(s)))  #330 (line in Coconut source)

            if not _coconut_match_check_0:  #331 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #331 (line in Coconut source)
                if TYPE_CHECKING:  #331 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #331 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #331 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #331 (line in Coconut source)
                    x = _coconut_sentinel  #331 (line in Coconut source)
                    d = _coconut_sentinel  #331 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #331 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #331 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #331 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Star):  #331 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Star and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Star, 'Star', 1)  #331 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_13  #331 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #331 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_14[0]  #331 (line in Coconut source)
                            if not _coconut_match_kwargs:  #331 (line in Coconut source)
                                _coconut_match_check_0 = True  #331 (line in Coconut source)
                if _coconut_match_check_0:  #331 (line in Coconut source)
                    x = _coconut_match_set_name_x  #331 (line in Coconut source)
                    d = _coconut_match_set_name_d  #331 (line in Coconut source)

                    return _coconut_tail_call_of(showParen)(d >= 8, lambda s: showsPrec(8, x)("*" + s))  #331 (line in Coconut source)


            if _coconut_match_check_0 is False:  #324 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __showsPrec__:', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)




    @_coconut_tco  #333 (line in Coconut source)
    def __repr__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #333 (line in Coconut source)
        return _coconut_tail_call_of(show)(self)  #333 (line in Coconut source)


    if TYPE_CHECKING:  #335 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]], func: _coconut.typing.Callable[[_coconut_typevar_A_19], _coconut_typevar_B_0]) -> Label[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #335 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #335 (line in Coconut source)
    else:  #335 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #335 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #335 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #335 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #335 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #335 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #335 (line in Coconut source)
            if TYPE_CHECKING:  #335 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #335 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #335 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #335 (line in Coconut source)
            if not _coconut_match_check_1:  #337 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #337 (line in Coconut source)
                if TYPE_CHECKING:  #337 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #337 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #337 (line in Coconut source)
                    x = _coconut_sentinel  #337 (line in Coconut source)
                    func = _coconut_sentinel  #337 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #337 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #337 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #337 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Symbol):  #337 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Symbol and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, Symbol, 'Symbol', 1)  #337 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_16  #337 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #337 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_17[0]  #337 (line in Coconut source)
                            if not _coconut_match_kwargs:  #337 (line in Coconut source)
                                _coconut_match_check_1 = True  #337 (line in Coconut source)
                if _coconut_match_check_1:  #337 (line in Coconut source)
                    x = _coconut_match_set_name_x  #337 (line in Coconut source)
                    func = _coconut_match_set_name_func  #337 (line in Coconut source)

                    return Symbol(func(x))  #337 (line in Coconut source)

            if not _coconut_match_check_1:  #338 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #338 (line in Coconut source)
                if TYPE_CHECKING:  #338 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #338 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #338 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #338 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #338 (line in Coconut source)
                    x = _coconut_sentinel  #338 (line in Coconut source)
                    y = _coconut_sentinel  #338 (line in Coconut source)
                    func = _coconut_sentinel  #338 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #338 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #338 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Either_):  #338 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Either_ and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, Either_, 'Either_', 2)  #338 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_19  #338 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #338 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #338 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_20[1]  #338 (line in Coconut source)
                            if not _coconut_match_kwargs:  #338 (line in Coconut source)
                                _coconut_match_check_1 = True  #338 (line in Coconut source)
                if _coconut_match_check_1:  #338 (line in Coconut source)
                    x = _coconut_match_set_name_x  #338 (line in Coconut source)
                    y = _coconut_match_set_name_y  #338 (line in Coconut source)
                    func = _coconut_match_set_name_func  #338 (line in Coconut source)

                    return Either_(x.__fmap__(func), y.__fmap__(func))  #338 (line in Coconut source)

            if not _coconut_match_check_1:  #339 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #339 (line in Coconut source)
                if TYPE_CHECKING:  #339 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #339 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #339 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #339 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #339 (line in Coconut source)
                    x = _coconut_sentinel  #339 (line in Coconut source)
                    y = _coconut_sentinel  #339 (line in Coconut source)
                    func = _coconut_sentinel  #339 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #339 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #339 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Then):  #339 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Then and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, Then, 'Then', 2)  #339 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_22  #339 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #339 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_23[0]  #339 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_23[1]  #339 (line in Coconut source)
                            if not _coconut_match_kwargs:  #339 (line in Coconut source)
                                _coconut_match_check_1 = True  #339 (line in Coconut source)
                if _coconut_match_check_1:  #339 (line in Coconut source)
                    x = _coconut_match_set_name_x  #339 (line in Coconut source)
                    y = _coconut_match_set_name_y  #339 (line in Coconut source)
                    func = _coconut_match_set_name_func  #339 (line in Coconut source)

                    return Then(x.__fmap__(func), y.__fmap__(func))  #339 (line in Coconut source)

            if not _coconut_match_check_1:  #340 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #340 (line in Coconut source)
                if TYPE_CHECKING:  #340 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #340 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #340 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #340 (line in Coconut source)
                    x = _coconut_sentinel  #340 (line in Coconut source)
                    func = _coconut_sentinel  #340 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #340 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #340 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Star):  #340 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Star and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, Star, 'Star', 1)  #340 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_25  #340 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #340 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #340 (line in Coconut source)
                            if not _coconut_match_kwargs:  #340 (line in Coconut source)
                                _coconut_match_check_1 = True  #340 (line in Coconut source)
                if _coconut_match_check_1:  #340 (line in Coconut source)
                    x = _coconut_match_set_name_x  #340 (line in Coconut source)
                    func = _coconut_match_set_name_func  #340 (line in Coconut source)

                    return Star(x.__fmap__(func))  #340 (line in Coconut source)

            if not _coconut_match_check_1:  # type: ignore  #341 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #341 (line in Coconut source)
                if TYPE_CHECKING:  # type: ignore  #341 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  # type: ignore  #341 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #341 (line in Coconut source)
                    x = _coconut_sentinel  # type: ignore  #341 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  # type: ignore  #341 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  # type: ignore  #341 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #341 (line in Coconut source)
                        _coconut_match_check_1 = True  # type: ignore  #341 (line in Coconut source)
                if _coconut_match_check_1:  # type: ignore  #341 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #341 (line in Coconut source)

                    return x  # type: ignore  #341 (line in Coconut source)


            if _coconut_match_check_1 is False:  #335 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args, _coconut_match_kwargs)  #335 (line in Coconut source)




    if TYPE_CHECKING:  #343 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #343 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #343 (line in Coconut source)
    else:  #343 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #343 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #343 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #343 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #343 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #343 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #343 (line in Coconut source)
            if TYPE_CHECKING:  #343 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #343 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #343 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #343 (line in Coconut source)
            if not _coconut_match_check_2:  #345 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
                if TYPE_CHECKING:  #345 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #345 (line in Coconut source)
                    y = _coconut_sentinel  #345 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #345 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #345 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, Zero):  #345 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Zero and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, Zero, 'Zero', 0)  #345 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_28  #345 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #345 (line in Coconut source)
                            if not _coconut_match_kwargs:  #345 (line in Coconut source)
                                _coconut_match_check_2 = True  #345 (line in Coconut source)
                if _coconut_match_check_2:  #345 (line in Coconut source)
                    y = _coconut_match_set_name_y  #345 (line in Coconut source)

                    return y  #345 (line in Coconut source)

            if not _coconut_match_check_2:  #346 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #346 (line in Coconut source)
                if TYPE_CHECKING:  #346 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #346 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #346 (line in Coconut source)
                    x = _coconut_sentinel  #346 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #346 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #346 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #346 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Zero):  #346 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Zero and _coconut.len(_coconut_match_temp_30) == 0 else _coconut_match_data_fields(_coconut_match_temp_30, Zero, 'Zero', 0)  #346 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #346 (line in Coconut source)
                            if not _coconut_match_kwargs:  #346 (line in Coconut source)
                                _coconut_match_check_2 = True  #346 (line in Coconut source)
                if _coconut_match_check_2:  #346 (line in Coconut source)
                    x = _coconut_match_set_name_x  #346 (line in Coconut source)

                    return x  #346 (line in Coconut source)

            if not _coconut_match_check_2:  #347 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #347 (line in Coconut source)
                if TYPE_CHECKING:  #347 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #347 (line in Coconut source)
                if _coconut_match_args_len == 2:  #347 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #347 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #347 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_32, One)) and (_coconut.isinstance(_coconut_match_temp_33, One)):  #347 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is One and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, One, 'One', 0)  #347 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is One and _coconut.len(_coconut_match_temp_33) == 0 else _coconut_match_data_fields(_coconut_match_temp_33, One, 'One', 0)  #347 (line in Coconut source)
                        if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_35 is not None):  #347 (line in Coconut source)
                            if not _coconut_match_kwargs:  #347 (line in Coconut source)
                                _coconut_match_check_2 = True  #347 (line in Coconut source)
                if _coconut_match_check_2:  #347 (line in Coconut source)

                    return One()  #347 (line in Coconut source)

            if not _coconut_match_check_2:  #348 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #348 (line in Coconut source)
                if TYPE_CHECKING:  #348 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #348 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #348 (line in Coconut source)
                    x = _coconut_sentinel  #348 (line in Coconut source)
                if _coconut_match_args_len == 2:  #348 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #348 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1]  #348 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_36, One)) and (_coconut.isinstance(_coconut_match_temp_37, Star)):  #348 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is One and _coconut.len(_coconut_match_temp_36) == 0 else _coconut_match_data_fields(_coconut_match_temp_36, One, 'One', 0)  #348 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Star and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, Star, 'Star', 1)  #348 (line in Coconut source)
                        if (_coconut_match_temp_38 is not None) and (_coconut_match_temp_39 is not None):  #348 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_39[0]  #348 (line in Coconut source)
                            if not _coconut_match_kwargs:  #348 (line in Coconut source)
                                _coconut_match_check_2 = True  #348 (line in Coconut source)
                if _coconut_match_check_2:  #348 (line in Coconut source)
                    x = _coconut_match_set_name_x  #348 (line in Coconut source)

                    return Star(x)  #348 (line in Coconut source)

            if not _coconut_match_check_2:  #349 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #349 (line in Coconut source)
                if TYPE_CHECKING:  #349 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #349 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #349 (line in Coconut source)
                    x = _coconut_sentinel  #349 (line in Coconut source)
                if _coconut_match_args_len == 2:  #349 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #349 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[1]  #349 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_40, Star)) and (_coconut.isinstance(_coconut_match_temp_41, One)):  #349 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Star and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, Star, 'Star', 1)  #349 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is One and _coconut.len(_coconut_match_temp_41) == 0 else _coconut_match_data_fields(_coconut_match_temp_41, One, 'One', 0)  #349 (line in Coconut source)
                        if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_43 is not None):  #349 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_42[0]  #349 (line in Coconut source)
                            if not _coconut_match_kwargs:  #349 (line in Coconut source)
                                _coconut_match_check_2 = True  #349 (line in Coconut source)
                if _coconut_match_check_2:  #349 (line in Coconut source)
                    x = _coconut_match_set_name_x  #349 (line in Coconut source)

                    return Star(x)  #349 (line in Coconut source)

            if not _coconut_match_check_2:  #350 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #350 (line in Coconut source)
                if TYPE_CHECKING:  #350 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #350 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #350 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #350 (line in Coconut source)
                    x = _coconut_sentinel  #350 (line in Coconut source)
                    y = _coconut_sentinel  #350 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #350 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #350 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_44  #350 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_45  #350 (line in Coconut source)
                    if not _coconut_match_kwargs:  #350 (line in Coconut source)
                        _coconut_match_check_2 = True  #350 (line in Coconut source)
                if _coconut_match_check_2:  #350 (line in Coconut source)
                    x = _coconut_match_set_name_x  #350 (line in Coconut source)
                    y = _coconut_match_set_name_y  #350 (line in Coconut source)

                    return Either_(x, y)  #350 (line in Coconut source)


            if _coconut_match_check_2 is False:  #343 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args, _coconut_match_kwargs)  #343 (line in Coconut source)




    @staticmethod  #352 (line in Coconut source)
    def __mempty__() -> T.Any:  #353 (line in Coconut source)
        return Zero()  #353 (line in Coconut source)


    @_coconut_tco  #355 (line in Coconut source)
    def __plus__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #355 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #355 (line in Coconut source)


    if TYPE_CHECKING:  #357 (line in Coconut source)
        def __times__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #357 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #357 (line in Coconut source)
    else:  #357 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #357 (line in Coconut source)
        def __times__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #357 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #357 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #357 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #357 (line in Coconut source)
            if TYPE_CHECKING:  #357 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #357 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #357 (line in Coconut source)
            if not _coconut_match_check_3:  #359 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #359 (line in Coconut source)
                if TYPE_CHECKING:  #359 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #359 (line in Coconut source)
                    y = _coconut_sentinel  #359 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #359 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0]  #359 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #359 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, One):  #359 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is One and _coconut.len(_coconut_match_temp_46) == 0 else _coconut_match_data_fields(_coconut_match_temp_46, One, 'One', 0)  #359 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_47  #359 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #359 (line in Coconut source)
                            if not _coconut_match_kwargs:  #359 (line in Coconut source)
                                _coconut_match_check_3 = True  #359 (line in Coconut source)
                if _coconut_match_check_3:  #359 (line in Coconut source)
                    y = _coconut_match_set_name_y  #359 (line in Coconut source)

                    return y  #359 (line in Coconut source)

            if not _coconut_match_check_3:  #360 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #360 (line in Coconut source)
                if TYPE_CHECKING:  #360 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #360 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #360 (line in Coconut source)
                    x = _coconut_sentinel  #360 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #360 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #360 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[1]  #360 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_49, One):  #360 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is One and _coconut.len(_coconut_match_temp_49) == 0 else _coconut_match_data_fields(_coconut_match_temp_49, One, 'One', 0)  #360 (line in Coconut source)
                        if _coconut_match_temp_50 is not None:  #360 (line in Coconut source)
                            if not _coconut_match_kwargs:  #360 (line in Coconut source)
                                _coconut_match_check_3 = True  #360 (line in Coconut source)
                if _coconut_match_check_3:  #360 (line in Coconut source)
                    x = _coconut_match_set_name_x  #360 (line in Coconut source)

                    return x  #360 (line in Coconut source)

            if not _coconut_match_check_3:  #361 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #361 (line in Coconut source)
                if TYPE_CHECKING:  #361 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #361 (line in Coconut source)
                if _coconut_match_args_len == 2:  #361 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[0]  #361 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_51, Zero):  #361 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Zero and _coconut.len(_coconut_match_temp_51) == 0 else _coconut_match_data_fields(_coconut_match_temp_51, Zero, 'Zero', 0)  #361 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #361 (line in Coconut source)
                            if not _coconut_match_kwargs:  #361 (line in Coconut source)
                                _coconut_match_check_3 = True  #361 (line in Coconut source)
                if _coconut_match_check_3:  #361 (line in Coconut source)

                    return Zero()  #361 (line in Coconut source)

            if not _coconut_match_check_3:  #362 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #362 (line in Coconut source)
                if TYPE_CHECKING:  #362 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #362 (line in Coconut source)
                if _coconut_match_args_len == 2:  #362 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[1]  #362 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, Zero):  #362 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Zero and _coconut.len(_coconut_match_temp_53) == 0 else _coconut_match_data_fields(_coconut_match_temp_53, Zero, 'Zero', 0)  #362 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #362 (line in Coconut source)
                            if not _coconut_match_kwargs:  #362 (line in Coconut source)
                                _coconut_match_check_3 = True  #362 (line in Coconut source)
                if _coconut_match_check_3:  #362 (line in Coconut source)

                    return Zero()  #362 (line in Coconut source)

            if not _coconut_match_check_3:  #363 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #363 (line in Coconut source)
                if TYPE_CHECKING:  #363 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #363 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #363 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #363 (line in Coconut source)
                    x = _coconut_sentinel  #363 (line in Coconut source)
                    y = _coconut_sentinel  #363 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #363 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #363 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #363 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_55  #363 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_56  #363 (line in Coconut source)
                    if not _coconut_match_kwargs:  #363 (line in Coconut source)
                        _coconut_match_check_3 = True  #363 (line in Coconut source)
                if _coconut_match_check_3:  #363 (line in Coconut source)
                    x = _coconut_match_set_name_x  #363 (line in Coconut source)
                    y = _coconut_match_set_name_y  #363 (line in Coconut source)

                    return Then(x, y)  #363 (line in Coconut source)


            if _coconut_match_check_3 is False:  #357 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __times__:', _coconut_match_args, _coconut_match_kwargs)  #357 (line in Coconut source)




    @staticmethod  #365 (line in Coconut source)
    def __zero__() -> T.Any:  #366 (line in Coconut source)
        return Zero()  #366 (line in Coconut source)


    @staticmethod  #368 (line in Coconut source)
    def __one__() -> T.Any:  #369 (line in Coconut source)
        return One()  #369 (line in Coconut source)


    if TYPE_CHECKING:  #371 (line in Coconut source)
        @_coconut_tco  #371 (line in Coconut source)
        def __star__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #371 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #371 (line in Coconut source)
    else:  #371 (line in Coconut source)
        @_coconut_tco  #371 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'T.Any'}, classdict=_coconut.locals())  #372 (line in Coconut source)
        def __star__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #371 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #371 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #371 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #371 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #371 (line in Coconut source)
            if TYPE_CHECKING:  #371 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #371 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #371 (line in Coconut source)
            if not _coconut_match_check_4:  #373 (line in Coconut source)
                if _coconut_match_args_len == 1:  #373 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #373 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, Zero):  #373 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Zero and _coconut.len(_coconut_match_temp_57) == 0 else _coconut_match_data_fields(_coconut_match_temp_57, Zero, 'Zero', 0)  #373 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #373 (line in Coconut source)
                            if not _coconut_match_kwargs:  #373 (line in Coconut source)
                                _coconut_match_check_4 = True  #373 (line in Coconut source)
                if _coconut_match_check_4:  #373 (line in Coconut source)

                    return One()  #373 (line in Coconut source)

            if not _coconut_match_check_4:  #374 (line in Coconut source)
                if TYPE_CHECKING:  #374 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #374 (line in Coconut source)
                if _coconut_match_args_len == 1:  #374 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0]  #374 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, One):  #374 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is One and _coconut.len(_coconut_match_temp_59) == 0 else _coconut_match_data_fields(_coconut_match_temp_59, One, 'One', 0)  #374 (line in Coconut source)
                        if _coconut_match_temp_60 is not None:  #374 (line in Coconut source)
                            if not _coconut_match_kwargs:  #374 (line in Coconut source)
                                _coconut_match_check_4 = True  #374 (line in Coconut source)
                if _coconut_match_check_4:  #374 (line in Coconut source)

                    return One()  #374 (line in Coconut source)

            if not _coconut_match_check_4:  #375 (line in Coconut source)
                if TYPE_CHECKING:  #375 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #375 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #375 (line in Coconut source)
                    x = _coconut_sentinel  #375 (line in Coconut source)
                if _coconut_match_args_len == 1:  #375 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0]  #375 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, Star):  #375 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is Star and _coconut.len(_coconut_match_temp_61) == 1 else _coconut_match_data_fields(_coconut_match_temp_61, Star, 'Star', 1)  #375 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  #375 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_62[0]  #375 (line in Coconut source)
                            if not _coconut_match_kwargs:  #375 (line in Coconut source)
                                _coconut_match_check_4 = True  #375 (line in Coconut source)
                if _coconut_match_check_4:  #375 (line in Coconut source)
                    x = _coconut_match_set_name_x  #375 (line in Coconut source)

                    return _coconut_tail_call_of(star)(x)  #375 (line in Coconut source)

            if not _coconut_match_check_4:  #376 (line in Coconut source)
                if TYPE_CHECKING:  #376 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #376 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #376 (line in Coconut source)
                    x = _coconut_sentinel  #376 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #376 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #376 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_63  #376 (line in Coconut source)
                    if not _coconut_match_kwargs:  #376 (line in Coconut source)
                        _coconut_match_check_4 = True  #376 (line in Coconut source)
                if _coconut_match_check_4:  #376 (line in Coconut source)
                    x = _coconut_match_set_name_x  #376 (line in Coconut source)

                    return Star(x)  #376 (line in Coconut source)


#: type RegularExpression a = Label a

            if _coconut_match_check_4 is False:  #371 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __star__:', _coconut_match_args, _coconut_match_kwargs)  #371 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #312 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Label'))(_coconut_union_Label)  #312 (line in Coconut source)
class Zero(_coconut_union_Label[_coconut_typevar_A_19], _coconut.collections.namedtuple("Zero", ()), _coconut.union_variant):  #316 (line in Coconut source)
    __slots__ = ()  #316 (line in Coconut source)
    _coconut_is_data = True  #316 (line in Coconut source)
    __match_args__ = ()  #316 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #316 (line in Coconut source)
    def __eq__(self, other):  #316 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #316 (line in Coconut source)
    def __hash__(self):  #316 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #316 (line in Coconut source)
    if not TYPE_CHECKING:  #316 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #316 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #316 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #316 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #316 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #316 (line in Coconut source)

class One(_coconut_union_Label[_coconut_typevar_A_19], _coconut.collections.namedtuple("One", ()), _coconut.union_variant):  #317 (line in Coconut source)
    __slots__ = ()  #317 (line in Coconut source)
    _coconut_is_data = True  #317 (line in Coconut source)
    __match_args__ = ()  #317 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #317 (line in Coconut source)
    def __eq__(self, other):  #317 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #317 (line in Coconut source)
    def __hash__(self):  #317 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #317 (line in Coconut source)
    if not TYPE_CHECKING:  #317 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #317 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #317 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #317 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #317 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #317 (line in Coconut source)

if TYPE_CHECKING:  #318 (line in Coconut source)
    class _coconut_data_fields_Symbol(_coconut.typing.Tuple['_coconut_typevar_A_19'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #318 (line in Coconut source)
        __match_args__ = ('x',)  #318 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_19'):  #318 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #318 (line in Coconut source)
        @_coconut.property  #318 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_19':  #318 (line in Coconut source)
            raise _coconut.NotImplementedError()  #318 (line in Coconut source)
else:  #318 (line in Coconut source)
    class _coconut_data_fields_Symbol(_coconut.typing.NamedTuple("Symbol", [("x", '_coconut_typevar_A_19')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #318 (line in Coconut source)
        __slots__ = ()  #318 (line in Coconut source)
class Symbol(_coconut_union_Label[_coconut_typevar_A_19], _coconut_data_fields_Symbol[_coconut_typevar_A_19], _coconut.union_variant):  #318 (line in Coconut source)
    __slots__ = ()  #318 (line in Coconut source)
    _coconut_is_data = True  #318 (line in Coconut source)
    __match_args__ = ('x',)  #318 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #318 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #318 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #318 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #318 (line in Coconut source)
    def __eq__(self, other):  #318 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #318 (line in Coconut source)
    def __hash__(self):  #318 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #318 (line in Coconut source)
    if not TYPE_CHECKING:  #318 (line in Coconut source)
        x: _coconut_typevar_A_19  #318 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #318 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #318 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #318 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #318 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #318 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #318 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #318 (line in Coconut source)
if TYPE_CHECKING:  #319 (line in Coconut source)
    class _coconut_data_fields_Either_(_coconut.typing.Tuple['Label[_coconut_typevar_A_19]', 'Label[_coconut_typevar_A_19]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #319 (line in Coconut source)
        __match_args__ = ('first', 'second')  #319 (line in Coconut source)
        def __new__(cls, first: 'Label[_coconut_typevar_A_19]', second: 'Label[_coconut_typevar_A_19]'):  #319 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #319 (line in Coconut source)
        @_coconut.property  #319 (line in Coconut source)
        def first(self) -> 'Label[_coconut_typevar_A_19]':  #319 (line in Coconut source)
            raise _coconut.NotImplementedError()  #319 (line in Coconut source)
        @_coconut.property  #319 (line in Coconut source)
        def second(self) -> 'Label[_coconut_typevar_A_19]':  #319 (line in Coconut source)
            raise _coconut.NotImplementedError()  #319 (line in Coconut source)
else:  #319 (line in Coconut source)
    class _coconut_data_fields_Either_(_coconut.typing.NamedTuple("Either_", [("first", 'Label[_coconut_typevar_A_19]'), ("second", 'Label[_coconut_typevar_A_19]')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #319 (line in Coconut source)
        __slots__ = ()  #319 (line in Coconut source)
class Either_(_coconut_union_Label[_coconut_typevar_A_19], _coconut_data_fields_Either_[_coconut_typevar_A_19], _coconut.union_variant):  #319 (line in Coconut source)
    __slots__ = ()  #319 (line in Coconut source)
    _coconut_is_data = True  #319 (line in Coconut source)
    __match_args__ = ('first', 'second')  #319 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #319 (line in Coconut source)
    def __eq__(self, other):  #319 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #319 (line in Coconut source)
    def __hash__(self):  #319 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #319 (line in Coconut source)
    if not TYPE_CHECKING:  #319 (line in Coconut source)
        first: Label[_coconut_typevar_A_19]  #319 (line in Coconut source)
        second: Label[_coconut_typevar_A_19]  #319 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #319 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #319 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #319 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #319 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #319 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #319 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #319 (line in Coconut source)
if TYPE_CHECKING:  #320 (line in Coconut source)
    class _coconut_data_fields_Then(_coconut.typing.Tuple['Label[_coconut_typevar_A_19]', 'Label[_coconut_typevar_A_19]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #320 (line in Coconut source)
        __match_args__ = ('first', 'second')  #320 (line in Coconut source)
        def __new__(cls, first: 'Label[_coconut_typevar_A_19]', second: 'Label[_coconut_typevar_A_19]'):  #320 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #320 (line in Coconut source)
        @_coconut.property  #320 (line in Coconut source)
        def first(self) -> 'Label[_coconut_typevar_A_19]':  #320 (line in Coconut source)
            raise _coconut.NotImplementedError()  #320 (line in Coconut source)
        @_coconut.property  #320 (line in Coconut source)
        def second(self) -> 'Label[_coconut_typevar_A_19]':  #320 (line in Coconut source)
            raise _coconut.NotImplementedError()  #320 (line in Coconut source)
else:  #320 (line in Coconut source)
    class _coconut_data_fields_Then(_coconut.typing.NamedTuple("Then", [("first", 'Label[_coconut_typevar_A_19]'), ("second", 'Label[_coconut_typevar_A_19]')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #320 (line in Coconut source)
        __slots__ = ()  #320 (line in Coconut source)
class Then(_coconut_union_Label[_coconut_typevar_A_19], _coconut_data_fields_Then[_coconut_typevar_A_19], _coconut.union_variant):  #320 (line in Coconut source)
    __slots__ = ()  #320 (line in Coconut source)
    _coconut_is_data = True  #320 (line in Coconut source)
    __match_args__ = ('first', 'second')  #320 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #320 (line in Coconut source)
    def __eq__(self, other):  #320 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #320 (line in Coconut source)
    def __hash__(self):  #320 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #320 (line in Coconut source)
    if not TYPE_CHECKING:  #320 (line in Coconut source)
        first: Label[_coconut_typevar_A_19]  #320 (line in Coconut source)
        second: Label[_coconut_typevar_A_19]  #320 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #320 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #320 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #320 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #320 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #320 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #320 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #320 (line in Coconut source)
if TYPE_CHECKING:  #321 (line in Coconut source)
    class _coconut_data_fields_Star(_coconut.typing.Tuple['Label[_coconut_typevar_A_19]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #321 (line in Coconut source)
        __match_args__ = ('x',)  #321 (line in Coconut source)
        def __new__(cls, x: 'Label[_coconut_typevar_A_19]'):  #321 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #321 (line in Coconut source)
        @_coconut.property  #321 (line in Coconut source)
        def x(self) -> 'Label[_coconut_typevar_A_19]':  #321 (line in Coconut source)
            raise _coconut.NotImplementedError()  #321 (line in Coconut source)
else:  #321 (line in Coconut source)
    class _coconut_data_fields_Star(_coconut.typing.NamedTuple("Star", [("x", 'Label[_coconut_typevar_A_19]')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #321 (line in Coconut source)
        __slots__ = ()  #321 (line in Coconut source)
class Star(_coconut_union_Label[_coconut_typevar_A_19], _coconut_data_fields_Star[_coconut_typevar_A_19], _coconut.union_variant):  #321 (line in Coconut source)
    __slots__ = ()  #321 (line in Coconut source)
    _coconut_is_data = True  #321 (line in Coconut source)
    __match_args__ = ('x',)  #321 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #321 (line in Coconut source)
    def __eq__(self, other):  #321 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #321 (line in Coconut source)
    def __hash__(self):  #321 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #321 (line in Coconut source)
    if not TYPE_CHECKING:  #321 (line in Coconut source)
        x: Label[_coconut_typevar_A_19]  #321 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #321 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #321 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #321 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #321 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #321 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #321 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #321 (line in Coconut source)

if TYPE_CHECKING:  #312 (line in Coconut source)
    Label = _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]]  #312 (line in Coconut source)
else:  #312 (line in Coconut source)
    _coconut_union_Label.__union_variants__ = (Zero, One, Symbol, Either_, Then, Star)  #312 (line in Coconut source)
    _coconut_union_Label.__union__ = _coconut_union_Label  #312 (line in Coconut source)
    Label = _coconut_union_Label  #312 (line in Coconut source)

_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #380 (line in Coconut source)
if TYPE_CHECKING:  #380 (line in Coconut source)
    RegularExpression = _coconut.TypeAliasType("RegularExpression", 'Label[_coconut_typevar_A_20]', type_params=(_coconut_typevar_A_20,))  # type: _coconut.typing.TypeAlias  #380 (line in Coconut source)
else:  #380 (line in Coconut source)
    RegularExpression = _coconut_type_alias('RegularExpression', 'Label[_coconut_typevar_A_20]', _coconut.globals(), None, None, (_coconut_typevar_A_20,))  #380 (line in Coconut source)



_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #383 (line in Coconut source)

def symbol(x: _coconut_typevar_A_21) -> Label[_coconut_typevar_A_21]:  #383 (line in Coconut source)
    """symbol :: a -> Label a"""  #384 (line in Coconut source)
    return Symbol(x)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol)  #383 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #388 (line in Coconut source)

def symbols(xs: _coconut.typing.Iterable[_coconut_typevar_A_22]) -> Label[_coconut_typevar_A_22]:  #388 (line in Coconut source)
    """symbols :: Foldable t => t a -> Label a -- any one of these"""  #389 (line in Coconut source)
    return reduce(lambda below, x: mappend(Symbol(x), below), reversed(list(xs)), Zero())  # type: ignore  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbols)  #388 (line in Coconut source)


def isZero(x: Label[T.Any]) -> bool:  #393 (line in Coconut source)
    """isZero :: Label a -> Bool"""  #394 (line in Coconut source)
    return (isinstance)(x, Zero)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isZero)  #393 (line in Coconut source)


_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #398 (line in Coconut source)
_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #398 (line in Coconut source)
if TYPE_CHECKING:  #398 (line in Coconut source)
    class _coconut_data_fields_Optimum(_coconut.typing.Tuple['_coconut_typevar_O_0', '_coconut_typevar_A_23'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_A_23]):  #398 (line in Coconut source)
        __match_args__ = ('getOptimum', 'getArgument')  #398 (line in Coconut source)
        def __new__(cls, getOptimum: '_coconut_typevar_O_0', getArgument: '_coconut_typevar_A_23'):  #398 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #398 (line in Coconut source)
        @_coconut.property  #398 (line in Coconut source)
        def getOptimum(self) -> '_coconut_typevar_O_0':  #398 (line in Coconut source)
            raise _coconut.NotImplementedError()  #398 (line in Coconut source)
        @_coconut.property  #398 (line in Coconut source)
        def getArgument(self) -> '_coconut_typevar_A_23':  #398 (line in Coconut source)
            raise _coconut.NotImplementedError()  #398 (line in Coconut source)
else:  #398 (line in Coconut source)
    class _coconut_data_fields_Optimum(_coconut.typing.NamedTuple("Optimum", [("getOptimum", '_coconut_typevar_O_0'), ("getArgument", '_coconut_typevar_A_23')]), _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_A_23]):  #398 (line in Coconut source)
        __slots__ = ()  #398 (line in Coconut source)
class Optimum(_coconut_data_fields_Optimum[_coconut_typevar_O_0, _coconut_typevar_A_23], _Semiring, _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_A_23]):  #398 (line in Coconut source)
    """
    data Optimum o a = Optimum {getOptimum :: o, getArgument :: a}
    -- an argument for which something is optimal, such as the shortest path
    --  with its length; where two are equally good, their arguments are
    --  combined
    """  #404 (line in Coconut source)
    __slots__ = ()  #398 (line in Coconut source)
    _coconut_is_data = True  #398 (line in Coconut source)
    __match_args__ = ('getOptimum', 'getArgument')  #398 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #398 (line in Coconut source)
    def __eq__(self, other):  #398 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #398 (line in Coconut source)
    def __hash__(self):  #398 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #398 (line in Coconut source)
    if not TYPE_CHECKING:  #398 (line in Coconut source)
        getOptimum: _coconut_typevar_O_0  #398 (line in Coconut source)
        getArgument: _coconut_typevar_A_23  #398 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #398 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #398 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #398 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #398 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #398 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOptimum, getArgument,) = _coconut.data_field_getters(2)  #398 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #398 (line in Coconut source)
    __record_syntax__ = True  #405 (line in Coconut source)

    @_coconut_tco  #407 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> Optimum[_coconut_typevar_O_0, _coconut_typevar_A_23]:  #407 (line in Coconut source)
        if self.getOptimum == other.getOptimum:  #408 (line in Coconut source)
            return _coconut_tail_call_of(self._replace)(getArgument=mappend(self.getArgument, other.getArgument))  #409 (line in Coconut source)
        return self if mappend(self.getOptimum, other.getOptimum) == self.getOptimum else other  #410 (line in Coconut source)


    def __mempty__(self) -> Optimum[_coconut_typevar_O_0, _coconut_typevar_A_23]:  #412 (line in Coconut source)
        return Optimum((asTypeOf)(mempty, self.getOptimum), (asTypeOf)(mempty, self.getArgument))  #413 (line in Coconut source)


    def __times__(self, other: T.Any) -> Optimum[_coconut_typevar_O_0, _coconut_typevar_A_23]:  #415 (line in Coconut source)
        return Optimum(times(self.getOptimum, other.getOptimum), times(self.getArgument, other.getArgument))  #416 (line in Coconut source)


    def __one__(self) -> Optimum[_coconut_typevar_O_0, _coconut_typevar_A_23]:  #418 (line in Coconut source)
        return Optimum((asTypeOf)(one, self.getOptimum), (asTypeOf)(one, self.getArgument))  #418 (line in Coconut source)


    def __star__(self) -> Optimum[_coconut_typevar_O_0, _coconut_typevar_A_23]:  #420 (line in Coconut source)
        """Going around is no better than not, unless it doesn't make a difference to the optimum."""  #421 (line in Coconut source)
        nowhere = self.__one__()  #422 (line in Coconut source)
        if self.getOptimum != nowhere.getOptimum == mappend(nowhere.getOptimum, self.getOptimum):  #423 (line in Coconut source)
            return nowhere  #424 (line in Coconut source)
        return Optimum(star(self.getOptimum), star(self.getArgument))  #425 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOptimum', 'getArgument'))  #425 (line in Coconut source)

deriving("Ord")(Optimum)  #428 (line in Coconut source)


#: type Path a = [(a, a)]
_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #432 (line in Coconut source)
if TYPE_CHECKING:  #432 (line in Coconut source)
    Path = _coconut.TypeAliasType("Path", 'T.List[(_coconut.typing.Tuple[_coconut_typevar_A_24, _coconut_typevar_A_24])]', type_params=(_coconut_typevar_A_24,))  # type: _coconut.typing.TypeAlias  #432 (line in Coconut source)
else:  #432 (line in Coconut source)
    Path = _coconut_type_alias('Path', 'T.List[(_coconut.typing.Tuple[_coconut_typevar_A_24, _coconut_typevar_A_24])]', _coconut.globals(), None, None, (_coconut_typevar_A_24,))  #432 (line in Coconut source)


#: type ShortestPath e a = Optimum (Distance e) (Minimum (Path a))
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #435 (line in Coconut source)
_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #435 (line in Coconut source)
if TYPE_CHECKING:  #435 (line in Coconut source)
    ShortestPath = _coconut.TypeAliasType("ShortestPath", 'Optimum[Distance[_coconut_typevar_E_0], Minimum[Path[_coconut_typevar_A_25]]]', type_params=(_coconut_typevar_E_0, _coconut_typevar_A_25,))  # type: _coconut.typing.TypeAlias  #435 (line in Coconut source)
else:  #435 (line in Coconut source)
    ShortestPath = _coconut_type_alias('ShortestPath', 'Optimum[Distance[_coconut_typevar_E_0], Minimum[Path[_coconut_typevar_A_25]]]', _coconut.globals(), None, None, (_coconut_typevar_E_0, _coconut_typevar_A_25,))  #435 (line in Coconut source)


#: type AllShortestPaths e a = Optimum (Distance e) (PowerSet (Path a)) -- where a path is a Seq, since a set's elements have to be hashable
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #438 (line in Coconut source)
_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #438 (line in Coconut source)
if TYPE_CHECKING:  #438 (line in Coconut source)
    AllShortestPaths = _coconut.TypeAliasType("AllShortestPaths", 'Optimum[Distance[_coconut_typevar_E_1], PowerSet[Seq[(_coconut.typing.Tuple[_coconut_typevar_A_26, _coconut_typevar_A_26])]]]', type_params=(_coconut_typevar_E_1, _coconut_typevar_A_26,))  # type: _coconut.typing.TypeAlias  #438 (line in Coconut source)
else:  #438 (line in Coconut source)
    AllShortestPaths = _coconut_type_alias('AllShortestPaths', 'Optimum[Distance[_coconut_typevar_E_1], PowerSet[Seq[(_coconut.typing.Tuple[_coconut_typevar_A_26, _coconut_typevar_A_26])]]]', _coconut.globals(), None, None, (_coconut_typevar_E_1, _coconut_typevar_A_26,))  #438 (line in Coconut source)


#: type CountShortestPaths e = Optimum (Distance e) (Count Integer)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #441 (line in Coconut source)
if TYPE_CHECKING:  #441 (line in Coconut source)
    CountShortestPaths = _coconut.TypeAliasType("CountShortestPaths", 'Optimum[Distance[_coconut_typevar_E_2], Count[int]]', type_params=(_coconut_typevar_E_2,))  # type: _coconut.typing.TypeAlias  #441 (line in Coconut source)
else:  #441 (line in Coconut source)
    CountShortestPaths = _coconut_type_alias('CountShortestPaths', 'Optimum[Distance[_coconut_typevar_E_2], Count[int]]', _coconut.globals(), None, None, (_coconut_typevar_E_2,))  #441 (line in Coconut source)


#: type WidestPath e a = Optimum (Capacity e) (Minimum (Path a))
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #444 (line in Coconut source)
_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #444 (line in Coconut source)
if TYPE_CHECKING:  #444 (line in Coconut source)
    WidestPath = _coconut.TypeAliasType("WidestPath", 'Optimum[Capacity[_coconut_typevar_E_3], Minimum[Path[_coconut_typevar_A_27]]]', type_params=(_coconut_typevar_E_3, _coconut_typevar_A_27,))  # type: _coconut.typing.TypeAlias  #444 (line in Coconut source)
else:  #444 (line in Coconut source)
    WidestPath = _coconut_type_alias('WidestPath', 'Optimum[Capacity[_coconut_typevar_E_3], Minimum[Path[_coconut_typevar_A_27]]]', _coconut.globals(), None, None, (_coconut_typevar_E_3, _coconut_typevar_A_27,))  #444 (line in Coconut source)



__all__ = [  #447 (line in Coconut source)
    "zero",  #448 (line in Coconut source)
    "NonNegative",  #449 (line in Coconut source)
    "finite",  #450 (line in Coconut source)
    "finiteWord",  #451 (line in Coconut source)
    "unsafeFinite",  #452 (line in Coconut source)
    "infinite",  #453 (line in Coconut source)
    "getFinite",  #454 (line in Coconut source)
    "Distance",  #455 (line in Coconut source)
    "distance",  #456 (line in Coconut source)
    "getDistance",  #457 (line in Coconut source)
    "Capacity",  #458 (line in Coconut source)
    "capacity",  #459 (line in Coconut source)
    "getCapacity",  #460 (line in Coconut source)
    "Count",  #461 (line in Coconut source)
    "count",  #462 (line in Coconut source)
    "getCount",  #463 (line in Coconut source)
    "Minimum",  #464 (line in Coconut source)
    "noMinimum",  #465 (line in Coconut source)
    "minimum_",  #466 (line in Coconut source)
    "getMinimum",  #467 (line in Coconut source)
    "PowerSet",  #468 (line in Coconut source)
    "Label",  #469 (line in Coconut source)
    "symbol",  #470 (line in Coconut source)
    "symbols",  #471 (line in Coconut source)
    "isZero",  #472 (line in Coconut source)
    "Optimum",  #473 (line in Coconut source)
    "RegularExpression",  #474 (line in Coconut source)
    "Path",  #475 (line in Coconut source)
    "ShortestPath",  #476 (line in Coconut source)
    "AllShortestPaths",  #477 (line in Coconut source)
    "CountShortestPaths",  #478 (line in Coconut source)
    "WidestPath",  #479 (line in Coconut source)
    "Zero",  #480 (line in Coconut source)
    "One",  #481 (line in Coconut source)
    "Symbol",  #482 (line in Coconut source)
    "Either_",  #483 (line in Coconut source)
    "Then",  #484 (line in Coconut source)
    "Star", "_coconut_op_U3c_U2b_U3e", "_coconut_op_U3c_U2e_U3e",  #485 (line in Coconut source)
    "plus",  #488 (line in Coconut source)
    "times",  #489 (line in Coconut source)
    "one",  #490 (line in Coconut source)
    "star"]  #491 (line in Coconut source)
