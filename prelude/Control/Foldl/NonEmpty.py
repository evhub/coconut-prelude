#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x85cf6271

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Control/Foldl/NonEmpty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Foldl.NonEmpty (the foldl package): folds over at least one element,
which don't need an initial accumulator, so that maximum and head give an
element rather than a Maybe.

    import prelude.Control.Foldl.NonEmpty as L1
    L1.fold1(L1.maximum, [3, 1, 4]) == 4
    L1.fold1(L1.maximum - L1.minimum, [3, 1, 4]) == 3    # one pass
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

import prelude.Control.Foldl as _L  #13 (line in Coconut source)
from prelude.base.arithmetic import LiftedNum  #14 (line in Coconut source)
from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.classes import liftA2  #15 (line in Coconut source)
from prelude.base.classes import mappend  #15 (line in Coconut source)
from prelude.base.classes import mempty  #15 (line in Coconut source)
from prelude.base.newtype import Wrapper  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.base.types import gt  #17 (line in Coconut source)
from prelude.Control.Foldl import Fold  #18 (line in Coconut source)
from prelude.Control.Lens.Fold import folded  #19 (line in Coconut source)
from prelude.Control.Lens.Fold import toListOf  #19 (line in Coconut source)
from prelude.Control.Lens.Type import Fold as _Optic  #20 (line in Coconut source)
from prelude.Data.Foldable1 import toNonEmpty  #21 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #22 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_Fold1(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #25 (line in Coconut source)
        __match_args__ = ('start',)  #25 (line in Coconut source)
        def __new__(cls, start: '_coconut.typing.Callable[[_coconut_typevar_A_0], Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]]'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def start(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_Fold1(_coconut.typing.NamedTuple("Fold1", [("start", '_coconut.typing.Callable[[_coconut_typevar_A_0], Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class Fold1(_coconut_data_fields_Fold1[_coconut_typevar_A_0, _coconut_typevar_B_0], LiftedNum, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #25 (line in Coconut source)
    """
    data Fold1 a b = Fold1 (a -> Fold a b)
    -- the fold to go on with after the first element
    """  #29 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('start',)  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        start: _coconut.typing.Callable[[_coconut_typevar_A_0], Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]) -> Fold1[_coconut_typevar_A_0, T.Any]:  #31 (line in Coconut source)
        return Fold1(_coconut_base_compose(self.start, (_coconut_partial(fmap, func), 0, False)))  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    def __pure__(x: T.Any) -> Fold1[T.Any, T.Any]:  #34 (line in Coconut source)
        return Fold1(lambda _: Fold.__pure__(x))  #34 (line in Coconut source)


    def __ap__(self, other: Fold1[_coconut_typevar_A_0, T.Any]) -> Fold1[_coconut_typevar_A_0, T.Any]:  #36 (line in Coconut source)
        return Fold1(  #36 (line in Coconut source)
            lambda x: self.start(x).__ap__(other.start(x)))  #37 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __mappend__(self, other: Fold1[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> Fold1[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #40 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def __mempty__() -> Fold1[T.Any, T.Any]:  #43 (line in Coconut source)
        return _coconut_tail_call_of(Fold1.__pure__)(mempty)  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Fold1[T.Any, T.Any]:  #45 (line in Coconut source)
        return _coconut_tail_call_of(premap)(f, fmap(g, self))  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start',))  #45 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #48 (line in Coconut source)

def Fold1_(begin: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], step: _coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any]) -> Fold1[_coconut_typevar_A_1, T.Any]:  #48 (line in Coconut source)
    """
    Fold1_ :: (a -> x) -> (x -> a -> x) -> (x -> b) -> Fold1 a b
    -- a fold whose accumulator starts as a function of the first element
    """  #52 (line in Coconut source)
    return Fold1(lambda x: Fold(step, begin(x), done))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Fold1_)  #48 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def fold1(f: Fold1[_coconut_typevar_A_2, _coconut_typevar_B_1], xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut_typevar_B_1:  #56 (line in Coconut source)
    """
    fold1 :: Foldable1 f => Fold1 a b -> f a -> b
    -- raises an ErrorCall if xs is empty
    """  #60 (line in Coconut source)
    first, rest = toNonEmpty(xs)  #61 (line in Coconut source)
    return _coconut_tail_call_of(_L.fold)(f.start(first), rest)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold1)  #56 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #65 (line in Coconut source)

def fromFold(f: Fold[_coconut_typevar_A_3, _coconut_typevar_B_2]) -> Fold1[_coconut_typevar_A_3, _coconut_typevar_B_2]:  #65 (line in Coconut source)
    """
    fromFold :: Fold a b -> Fold1 a b
    """  #68 (line in Coconut source)
    return Fold1(_coconut_partial(_advance, f))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFold)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def toFold(f: Fold1[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #72 (line in Coconut source)
    """
    toFold :: Fold1 a b -> Fold a (Maybe b)
    -- Nothing for no elements
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(Fold)(  #77 (line in Coconut source)
        lambda m, x: Just(_advance(m.x, x) if (isinstance)(m, Just) else f.start(x)),  #78 (line in Coconut source)
        nothing,  #79 (line in Coconut source)
        _coconut_partial(fmap, _result))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFold)  #72 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def _advance(f: Fold[_coconut_typevar_A_4, _coconut_typevar_B_3], x: _coconut_typevar_A_4) -> Fold[_coconut_typevar_A_4, _coconut_typevar_B_3]:  #84 (line in Coconut source)
    return _coconut_tail_call_of(Fold)(f.step, f.step(f.begin, x), f.done)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #84 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def _result(f: Fold[_coconut_typevar_A_5, _coconut_typevar_B_4]) -> _coconut_typevar_B_4:  #87 (line in Coconut source)
    return _coconut_tail_call_of(f.done)(f.begin)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #87 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _picking(step: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Fold1[T.Any, T.Any]:  #90 (line in Coconut source)
    return _coconut_tail_call_of(Fold1_)(ident, step, ident)  #90 (line in Coconut source)


#: sconcat :: Semigroup a => Fold1 a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_picking)  #90 (line in Coconut source)


sconcat: Fold1[T.Any, T.Any] = _picking(mappend)  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)

#: head :: Fold1 a a
head: Fold1[T.Any, T.Any] = _picking(lambda x, _: x)  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)

#: last :: Fold1 a a
last: Fold1[T.Any, T.Any] = _picking(lambda _, x: x)  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)

#: maximum :: Ord a => Fold1 a a
maximum: Fold1[T.Any, T.Any] = _picking(max)  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)

#: minimum :: Ord a => Fold1 a a
minimum: Fold1[T.Any, T.Any] = _picking(min)  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def maximumBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Fold1[T.Any, T.Any]:  #109 (line in Coconut source)
    """
    maximumBy :: (a -> a -> Ordering) -> Fold1 a a
    -- the last one, if there are several
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(_picking)(lambda x, y: x if cmp(x, y) == gt else y)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def minimumBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Fold1[T.Any, T.Any]:  #117 (line in Coconut source)
    """
    minimumBy :: (a -> a -> Ordering) -> Fold1 a a
    -- the first one, if there are several
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(_picking)(lambda x, y: y if cmp(x, y) == gt else x)  #122 (line in Coconut source)


#: nonEmpty :: Fold1 a (NonEmpty a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #117 (line in Coconut source)


nonEmpty: Fold1[T.Any, NonEmpty[T.Any]] = Fold1(lambda x: (fmap)(_coconut_partial(NonEmpty, x), _L.list))  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def purely(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], f: Fold1[T.Any, T.Any]) -> T.Any:  #129 (line in Coconut source)
    """
    purely :: (forall x. (a -> x) -> (x -> a -> x) -> (x -> b) -> r) -> Fold1 a b -> r
    -- for functions that take the parts of a fold separately
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.start, _advance, _result)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely)  #129 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def purely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: Fold1[T.Any, T.Any]) -> T.Any:  #137 (line in Coconut source)
    """
    purely_ :: (forall x. (a -> x) -> (x -> a -> x) -> x) -> Fold1 a b -> b
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(purely)(lambda begin, step, done: done(func(begin, step)), f)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely_)  #137 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #144 (line in Coconut source)

def premap(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_5], f: Fold1[_coconut_typevar_B_5, _coconut_typevar_R_0]) -> Fold1[_coconut_typevar_A_6, _coconut_typevar_R_0]:  #144 (line in Coconut source)
    """
    premap :: (a -> b) -> Fold1 b r -> Fold1 a r
    """  #147 (line in Coconut source)
    return Fold1(_coconut_base_compose(func, (f.start, 0, False), (_coconut_partial(_L.premap, func), 0, False)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premap)  #144 (line in Coconut source)


class FromMaybe(_coconut.typing.NamedTuple("FromMaybe", [("appFromMaybe", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #151 (line in Coconut source)
    """
    newtype FromMaybe b = FromMaybe { appFromMaybe :: Maybe b -> b }
    -- a Semigroup of the steps of a fold with no initial accumulator, which
    --  composes them like functions, so that the one on the right runs first
    """  #156 (line in Coconut source)

    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ('appFromMaybe',)  #151 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #151 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #151 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        appFromMaybe: _coconut.typing.Callable[[T.Any], T.Any]  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (appFromMaybe,) = _coconut.data_field_getters(1)  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)

    def __mappend__(self, other: FromMaybe) -> FromMaybe:  #158 (line in Coconut source)
        return FromMaybe(_coconut_base_compose(other.appFromMaybe, (Just, 0, False), (self.appFromMaybe, 0, False)))  #159 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('appFromMaybe',))  #159 (line in Coconut source)

if TYPE_CHECKING:  #162 (line in Coconut source)
    Handler1 = _coconut.TypeAliasType("Handler1", '_Optic')  # type: _coconut.typing.TypeAlias  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    Handler1 = _coconut_type_alias('Handler1', '_Optic', _coconut.globals())  #162 (line in Coconut source)



def handles(l: _Optic, f: Fold1[T.Any, T.Any]) -> Fold1[T.Any, T.Any]:  #165 (line in Coconut source)
    """
    handles :: Handler1 a b -> Fold1 b r -> Fold1 a r
    -- f on the foci of an optic, which has to have some in the first element
    """  #169 (line in Coconut source)
    return Fold1(_coconut_partial(_start_handling, l, f))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handles)  #165 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _start_handling(l: _Optic, f: Fold1[T.Any, T.Any], s: T.Any) -> Fold[T.Any, T.Any]:  #173 (line in Coconut source)
    first, rest = toNonEmpty(toListOf(l, s))  #174 (line in Coconut source)
    return _coconut_tail_call_of(_L.handles)(l, reduce(_advance, rest, f.start(first)))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_handling)  #173 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def foldOver(l: _Optic, f: Fold1[T.Any, T.Any], s: T.Any) -> T.Any:  #178 (line in Coconut source)
    """
    foldOver :: Handler1 s a -> Fold1 a b -> s -> b
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(fold1)(f, toListOf(l, s))  #182 (line in Coconut source)


#: folded1 :: (Contravariant f, Apply f, Foldable1 t) => (a -> f a) -> t a -> f (t a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldOver)  #178 (line in Coconut source)


folded1: _Optic = folded  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)


__all__ = [  #189 (line in Coconut source)
    "Fold1",  #190 (line in Coconut source)
    "Fold1_",  #191 (line in Coconut source)
    "fold1",  #192 (line in Coconut source)
    "fromFold",  #193 (line in Coconut source)
    "toFold",  #194 (line in Coconut source)
    "sconcat",  #195 (line in Coconut source)
    "head",  #196 (line in Coconut source)
    "last",  #197 (line in Coconut source)
    "maximum",  #198 (line in Coconut source)
    "maximumBy",  #199 (line in Coconut source)
    "minimum",  #200 (line in Coconut source)
    "minimumBy",  #201 (line in Coconut source)
    "nonEmpty",  #202 (line in Coconut source)
    "purely",  #203 (line in Coconut source)
    "purely_",  #204 (line in Coconut source)
    "premap",  #205 (line in Coconut source)
    "FromMaybe",  #206 (line in Coconut source)
    "Handler1",  #207 (line in Coconut source)
    "handles",  #208 (line in Coconut source)
    "foldOver",  #209 (line in Coconut source)
    "folded1"]  #210 (line in Coconut source)
