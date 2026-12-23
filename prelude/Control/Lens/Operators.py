#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4f1b17c

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Control/Lens/Operators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Operators: the operators for optics.

Custom operators bind more loosely than .. but more tightly than |>, so
s |> l .~ x reads like Haskell's s & l .~ x. For each operator that updates
a focus, such as +~, there's also:

    s |> l <+~ x       (new value of the focus, new s)
    s |> l <<+~ x      (old value of the focus, new s)
    l +~= x            does the same to the state of a State monad

(The last is += in Haskell, which Python already uses. (&) is |>, (<&>) is
in Data.Functor, (#) is review, and (.>) is just ..)

Custom operators all have the same precedence, so <. and <.> need
parentheses: s ^@.. (itraversed <.> itraversed).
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)

from prelude.base.classes import mappend  #21 (line in Coconut source)
from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #23 (line in Coconut source)
from prelude.Control.Lens.Cons import cons  #24 (line in Coconut source)
from prelude.Control.Lens.Cons import snoc  #24 (line in Coconut source)
from prelude.Control.Lens.Fold import toListOf  #25 (line in Coconut source)
from prelude.Control.Lens.Fold import itoListOf  #25 (line in Coconut source)
from prelude.Control.Lens.Fold import preview  #25 (line in Coconut source)
from prelude.Control.Lens.Fold import ipreview  #25 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #26 (line in Coconut source)
from prelude.Control.Lens.Getter import iview  #26 (line in Coconut source)
from prelude.Control.Lens.Indexed import icompose  #27 (line in Coconut source)
from prelude.Control.Lens.Indexed import indexBy  #27 (line in Coconut source)
from prelude.Control.Lens.Lens import overWith  #28 (line in Coconut source)
from prelude.Control.Lens.Lens import overNew  #28 (line in Coconut source)
from prelude.Control.Lens.Lens import overOld  #28 (line in Coconut source)
from prelude.Control.Lens.Lens import modifyingWith  #28 (line in Coconut source)
from prelude.Control.Lens.Setter import over  #29 (line in Coconut source)
from prelude.Control.Lens.Setter import iover  #29 (line in Coconut source)
from prelude.Control.Lens.Setter import assign  #29 (line in Coconut source)
from prelude.Control.Lens.Setter import modifying  #29 (line in Coconut source)
from prelude.Control.Lens.Setter import imodifying  #29 (line in Coconut source)
from prelude.Control.Lens.Setter import set  #29 (line in Coconut source)
from prelude.Control.Lens.Setter import iset  #29 (line in Coconut source)
from prelude.Control.Lens.Traversal import traverseOf  #30 (line in Coconut source)
from prelude.Control.Lens.Traversal import itraverseOf  #30 (line in Coconut source)
from prelude.Control.Lens.Type import Optic  #31 (line in Coconut source)
from prelude.Control.Lens.Type import Getter  #31 (line in Coconut source)
from prelude.Control.Lens.Type import Fold  #31 (line in Coconut source)
from prelude.Control.Lens.Type import Setter  #31 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #31 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #31 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedGetter  #31 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedFold  #31 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedSetter  #31 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedTraversal  #31 (line in Coconut source)
from prelude.Control.Monad.State import execState  #43 (line in Coconut source)




@_coconut_tco  #155 (line in Coconut source)
def _coconut_op_U5e_U2e(s: T.Any, l: Getter) -> T.Any:  #155 (line in Coconut source)
    """
    (^.) :: s -> Getter s a -> a
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(view)(l, s)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2e)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _coconut_op_U5e_U2e_U2e(s: T.Any, l: Fold) -> T.List[T.Any]:  #162 (line in Coconut source)
    """
    (^..) :: s -> Fold s a -> [a]
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(toListOf)(l, s)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2e_U2e)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _coconut_op_U5e_U3f(s: T.Any, l: Fold) -> Maybe[T.Any]:  #169 (line in Coconut source)
    """
    (^?) :: s -> Fold s a -> Maybe a
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(preview)(l, s)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U3f)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _coconut_op_U5e_U3f_U21(s: T.Any, l: Fold) -> T.Any:  #176 (line in Coconut source)
    """
    (^?!) :: s -> Fold s a -> a
    -- the first focus, which has to exist
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(preview(l, s))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U3f_U21)  #176 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def _coconut_op_U5e_U40_U2e(s: T.Any, l: IndexedGetter) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #184 (line in Coconut source)
    """
    (^@.) :: s -> IndexedGetter i s a -> (i, a)
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(iview)(l, s)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U40_U2e)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _coconut_op_U5e_U40_U2e_U2e(s: T.Any, l: IndexedFold) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #191 (line in Coconut source)
    """
    (^@..) :: s -> IndexedFold i s a -> [(i, a)]
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(itoListOf)(l, s)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U40_U2e_U2e)  #191 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def _coconut_op_U5e_U40_U3f(s: T.Any, l: IndexedFold) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #198 (line in Coconut source)
    """
    (^@?) :: s -> IndexedFold i s a -> Maybe (i, a)
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(ipreview)(l, s)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U40_U3f)  #198 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def _coconut_op_U5e_U40_U3f_U21(s: T.Any, l: IndexedFold) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #205 (line in Coconut source)
    """
    (^@?!) :: s -> IndexedFold i s a -> (i, a)
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(ipreview(l, s))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U40_U3f_U21)  #205 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def _coconut_op_U3c_U2e(l: Optic, r: Optic) -> Optic:  #212 (line in Coconut source)
    """
    (<.) :: IndexedTraversal i s t a b -> Traversal a b c d -> IndexedTraversal i s t c d
    -- l .. r with l's indices
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(indexBy)(l, r)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e)  #212 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _coconut_op_U3c_U2e_U3e(l: Optic, r: Optic) -> Optic:  #220 (line in Coconut source)
    """
    (<.>) :: IndexedTraversal i s t a b -> IndexedTraversal j a b c d -> IndexedTraversal (i, j) s t c d
    -- l .. r with pairs of both indices
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(icompose)(lambda i, j: (i, j), l, r)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U3e)  #220 (line in Coconut source)


def _coconut_op_U25_U25_U7e(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #228 (line in Coconut source)
    """
    (%%~) :: Traversal s t a b -> (a -> f b) -> s -> f t
    """  #231 (line in Coconut source)
    return _coconut_partial(traverseOf, l, func)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U25_U7e)  #228 (line in Coconut source)


def _coconut_op_U25_U25_U40_U7e(l: IndexedTraversal, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #235 (line in Coconut source)
    """
    (%%@~) :: IndexedTraversal i s t a b -> (i -> a -> f b) -> s -> f t
    """  #238 (line in Coconut source)
    return _coconut_partial(itraverseOf, l, func)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U25_U40_U7e)  #235 (line in Coconut source)


def _coconut_op_U25_U40_U7e(l: IndexedSetter, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #242 (line in Coconut source)
    """
    (%@~) :: IndexedSetter i s t a b -> (i -> a -> b) -> s -> t
    """  #245 (line in Coconut source)
    return _coconut_partial(iover, l, func)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U40_U7e)  #242 (line in Coconut source)


def _coconut_op_U2e_U40_U7e(l: IndexedSetter, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #249 (line in Coconut source)
    """
    (.@~) :: IndexedSetter i s t a b -> (i -> b) -> s -> t
    """  #252 (line in Coconut source)
    return _coconut_partial(iset, l, func)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U40_U7e)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _coconut_op_U25_U40_U7e_U3d(l: IndexedSetter, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #256 (line in Coconut source)
    """
    (%@~=) :: MonadState s m => IndexedSetter i s s a b -> (i -> a -> b) -> m ()
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(imodifying)(l, func)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U40_U7e_U3d)  #256 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def _coconut_op_U26_U7e(s: T.Any, m: T.Any) -> T.Any:  #263 (line in Coconut source)
    """
    (&~) :: s -> State s a -> s
    -- updates s with State operators: s &~ (_1 .~= 5)
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(execState)(m, s)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U7e)  #263 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _coconut_op_U3c_U7e(l: Setter, m: T.Any) -> T.Any:  #271 (line in Coconut source)
    """
    (<~) :: MonadState s m => Setter s s a b -> m b -> m ()
    -- sets part of the state to the result of an action
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, _coconut_partial(assign, l))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7e)  #271 (line in Coconut source)


def _coconut_op_U25_U7e(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #279 (line in Coconut source)
    """
    (%~) :: Setter s t a b -> (a -> b) -> s -> t
    -- applies a function to each focus
    """  #283 (line in Coconut source)
    return _coconut_partial(over, l, func)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U7e)  #279 (line in Coconut source)


def _coconut_op_U3c_U25_U7e(l: Lens, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #287 (line in Coconut source)
    """
    (<%~) :: Lens s t a b -> (a -> b) -> s -> (b, t)
    """  #290 (line in Coconut source)
    return _coconut_partial(overNew, l, func)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U25_U7e)  #287 (line in Coconut source)


def _coconut_op_U3c_U3c_U25_U7e(l: Lens, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #294 (line in Coconut source)
    """
    (<<%~) :: Lens s t a b -> (a -> b) -> s -> (a, t)
    """  #297 (line in Coconut source)
    return _coconut_partial(overOld, l, func)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U25_U7e)  #294 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _coconut_op_U25_U7e_U3d(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #301 (line in Coconut source)
    """
    (%~=) :: MonadState s m => Setter s s a b -> (a -> b) -> m ()
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, func)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U7e_U3d)  #301 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def _coconut_op_U3c_U25_U7e_U3d(l: Lens, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #308 (line in Coconut source)
    """
    (<%~=) :: MonadState s m => Lens s s a b -> (a -> b) -> m b
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose(func, ((lambda y: (y, y)), 0, False)))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U25_U7e_U3d)  #308 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def _coconut_op_U3c_U3c_U25_U7e_U3d(l: Lens, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #315 (line in Coconut source)
    """
    (<<%~=) :: MonadState s m => Lens s s a b -> (a -> b) -> m a
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, func(y)))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U25_U7e_U3d)  #315 (line in Coconut source)


def _coconut_op_U2e_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #322 (line in Coconut source)
    """
    (.~) :: Setter s t a b -> b -> s -> t
    -- sets each focus
    """  #326 (line in Coconut source)
    return _coconut_partial(set, l, x)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7e)  #322 (line in Coconut source)


def _coconut_op_U3c_U2e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #330 (line in Coconut source)
    """
    (<.~) :: Lens s t a b -> b -> s -> (b, t)
    """  #333 (line in Coconut source)
    return _coconut_partial(overNew, l, const(x))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U7e)  #330 (line in Coconut source)


def _coconut_op_U3c_U3c_U2e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #337 (line in Coconut source)
    """
    (<<.~) :: Lens s t a b -> b -> s -> (a, t)
    """  #340 (line in Coconut source)
    return _coconut_partial(overOld, l, const(x))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2e_U7e)  #337 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def _coconut_op_U2e_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #344 (line in Coconut source)
    """
    (.~=) :: MonadState s m => Setter s s a b -> b -> m ()
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(assign)(l, x)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7e_U3d)  #344 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def _coconut_op_U3c_U2e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #351 (line in Coconut source)
    """
    (<.~=) :: MonadState s m => Lens s s a b -> b -> m b
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose(const(x), ((lambda y: (y, y)), 0, False)))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U7e_U3d)  #351 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def _coconut_op_U3c_U3c_U2e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #358 (line in Coconut source)
    """
    (<<.~=) :: MonadState s m => Lens s s a b -> b -> m a
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, const(x)(y)))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2e_U7e_U3d)  #358 (line in Coconut source)


def _coconut_op_U3f_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #365 (line in Coconut source)
    """
    (?~) :: Setter s t a b -> b -> s -> t
    -- sets each focus to Just(x)
    """  #369 (line in Coconut source)
    return _coconut_partial(over, l, const(Just(x)))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3f_U7e)  #365 (line in Coconut source)


def _coconut_op_U3c_U3f_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #373 (line in Coconut source)
    """
    (<?~) :: Lens s t a (Maybe b) -> b -> s -> (b, t)
    """  #376 (line in Coconut source)
    return _coconut_partial(overWith, l, const((x, Just(x))))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U7e)  #373 (line in Coconut source)


def _coconut_op_U3c_U3c_U3f_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #380 (line in Coconut source)
    """
    (<<?~) :: Lens s t a b -> b -> s -> (a, t)
    """  #383 (line in Coconut source)
    return _coconut_partial(overOld, l, const(Just(x)))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3f_U7e)  #380 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def _coconut_op_U3f_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #387 (line in Coconut source)
    """
    (?~=) :: MonadState s m => Setter s s a b -> b -> m ()
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, const(Just(x)))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3f_U7e_U3d)  #387 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def _coconut_op_U3c_U3f_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #394 (line in Coconut source)
    """
    (<?~=) :: MonadState s m => Lens s s a b -> b -> m b
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, const((x, Just(x))))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U7e_U3d)  #394 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def _coconut_op_U3c_U3c_U3f_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #401 (line in Coconut source)
    """
    (<<?~=) :: MonadState s m => Lens s s a b -> b -> m a
    """  #404 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, const(Just(x))(y)))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3f_U7e_U3d)  #401 (line in Coconut source)


def _coconut_op_U2b_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #408 (line in Coconut source)
    """
    (+~) :: Setter s t a b -> a -> s -> t
    -- adds x to each focus
    """  #412 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U7e)  #408 (line in Coconut source)


def _coconut_op_U3c_U2b_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #416 (line in Coconut source)
    """
    (<+~) :: Lens s t a b -> a -> s -> (b, t)
    """  #419 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U7e)  #416 (line in Coconut source)


def _coconut_op_U3c_U3c_U2b_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #423 (line in Coconut source)
    """
    (<<+~) :: Lens s t a b -> a -> s -> (a, t)
    """  #426 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2b_U7e)  #423 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def _coconut_op_U2b_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #430 (line in Coconut source)
    """
    (+~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U7e_U3d)  #430 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def _coconut_op_U3c_U2b_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #437 (line in Coconut source)
    """
    (<+~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #440 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U7e_U3d)  #437 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def _coconut_op_U3c_U3c_U2b_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #444 (line in Coconut source)
    """
    (<<+~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #447 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))(y)))  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2b_U7e_U3d)  #444 (line in Coconut source)


def _coconut_op_U2d_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #451 (line in Coconut source)
    """
    (-~) :: Setter s t a b -> a -> s -> t
    -- subtracts x from each focus
    """  #455 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut_minus, {1: x}, 2, ())))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U7e)  #451 (line in Coconut source)


def _coconut_op_U3c_U2d_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #459 (line in Coconut source)
    """
    (<-~) :: Lens s t a b -> a -> s -> (b, t)
    """  #462 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut_minus, {1: x}, 2, ())))  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2d_U7e)  #459 (line in Coconut source)


def _coconut_op_U3c_U3c_U2d_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #466 (line in Coconut source)
    """
    (<<-~) :: Lens s t a b -> a -> s -> (a, t)
    """  #469 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut_minus, {1: x}, 2, ())))  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2d_U7e)  #466 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def _coconut_op_U2d_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #473 (line in Coconut source)
    """
    (-~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut_minus, {1: x}, 2, ())))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U7e_U3d)  #473 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def _coconut_op_U3c_U2d_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #480 (line in Coconut source)
    """
    (<-~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #483 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut_minus, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2d_U7e_U3d)  #480 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def _coconut_op_U3c_U3c_U2d_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #487 (line in Coconut source)
    """
    (<<-~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #490 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut_minus, {1: x}, 2, ()))(y)))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2d_U7e_U3d)  #487 (line in Coconut source)


def _coconut_op_U2a_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #494 (line in Coconut source)
    """
    (*~) :: Setter s t a b -> a -> s -> t
    -- multiplies each focus by x
    """  #498 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ())))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U7e)  #494 (line in Coconut source)


def _coconut_op_U3c_U2a_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #502 (line in Coconut source)
    """
    (<*~) :: Lens s t a b -> a -> s -> (b, t)
    """  #505 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ())))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2a_U7e)  #502 (line in Coconut source)


def _coconut_op_U3c_U3c_U2a_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #509 (line in Coconut source)
    """
    (<<*~) :: Lens s t a b -> a -> s -> (a, t)
    """  #512 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ())))  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2a_U7e)  #509 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def _coconut_op_U2a_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #516 (line in Coconut source)
    """
    (*~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #519 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ())))  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U7e_U3d)  #516 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def _coconut_op_U3c_U2a_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #523 (line in Coconut source)
    """
    (<*~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2a_U7e_U3d)  #523 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def _coconut_op_U3c_U3c_U2a_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #530 (line in Coconut source)
    """
    (<<*~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ()))(y)))  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2a_U7e_U3d)  #530 (line in Coconut source)


def _coconut_op_U2f_U2f_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #537 (line in Coconut source)
    """
    (//~) :: Setter s t a b -> a -> s -> t
    -- divides each focus by x (with /, not //)
    """  #541 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut.operator.truediv, {1: x}, 2, ())))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U2f_U7e)  #537 (line in Coconut source)


def _coconut_op_U3c_U2f_U2f_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #545 (line in Coconut source)
    """
    (<//~) :: Lens s t a b -> a -> s -> (b, t)
    """  #548 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut.operator.truediv, {1: x}, 2, ())))  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2f_U2f_U7e)  #545 (line in Coconut source)


def _coconut_op_U3c_U3c_U2f_U2f_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #552 (line in Coconut source)
    """
    (<<//~) :: Lens s t a b -> a -> s -> (a, t)
    """  #555 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut.operator.truediv, {1: x}, 2, ())))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2f_U2f_U7e)  #552 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def _coconut_op_U2f_U2f_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #559 (line in Coconut source)
    """
    (//~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut.operator.truediv, {1: x}, 2, ())))  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U2f_U7e_U3d)  #559 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def _coconut_op_U3c_U2f_U2f_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #566 (line in Coconut source)
    """
    (<//~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #569 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut.operator.truediv, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2f_U2f_U7e_U3d)  #566 (line in Coconut source)


@_coconut_tco  #573 (line in Coconut source)
def _coconut_op_U3c_U3c_U2f_U2f_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #573 (line in Coconut source)
    """
    (<<//~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #576 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut.operator.truediv, {1: x}, 2, ()))(y)))  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2f_U2f_U7e_U3d)  #573 (line in Coconut source)


def _coconut_op_U5e_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #580 (line in Coconut source)
    """
    (^~) :: Setter s t a b -> e -> s -> t
    -- raises each focus to the power x
    """  #584 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U7e)  #580 (line in Coconut source)


def _coconut_op_U3c_U5e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #588 (line in Coconut source)
    """
    (<^~) :: Lens s t a b -> e -> s -> (b, t)
    """  #591 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U5e_U7e)  #588 (line in Coconut source)


def _coconut_op_U3c_U3c_U5e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #595 (line in Coconut source)
    """
    (<<^~) :: Lens s t a b -> e -> s -> (a, t)
    """  #598 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U5e_U7e)  #595 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def _coconut_op_U5e_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #602 (line in Coconut source)
    """
    (^~=) :: MonadState s m => Setter s s a b -> e -> m ()
    """  #605 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U7e_U3d)  #602 (line in Coconut source)


@_coconut_tco  #609 (line in Coconut source)
def _coconut_op_U3c_U5e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #609 (line in Coconut source)
    """
    (<^~=) :: MonadState s m => Lens s s a b -> e -> m b
    """  #612 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U5e_U7e_U3d)  #609 (line in Coconut source)


@_coconut_tco  #616 (line in Coconut source)
def _coconut_op_U3c_U3c_U5e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #616 (line in Coconut source)
    """
    (<<^~=) :: MonadState s m => Lens s s a b -> e -> m a
    """  #619 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ()))(y)))  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U5e_U7e_U3d)  #616 (line in Coconut source)


def _coconut_op_U5e_U5e_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #623 (line in Coconut source)
    """
    (^^~) :: Setter s t a b -> e -> s -> t
    """  #626 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U5e_U7e)  #623 (line in Coconut source)


def _coconut_op_U3c_U5e_U5e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #630 (line in Coconut source)
    """
    (<^^~) :: Lens s t a b -> e -> s -> (b, t)
    """  #633 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U5e_U5e_U7e)  #630 (line in Coconut source)


def _coconut_op_U3c_U3c_U5e_U5e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #637 (line in Coconut source)
    """
    (<<^^~) :: Lens s t a b -> e -> s -> (a, t)
    """  #640 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U5e_U5e_U7e)  #637 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def _coconut_op_U5e_U5e_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #644 (line in Coconut source)
    """
    (^^~=) :: MonadState s m => Setter s s a b -> e -> m ()
    """  #647 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U5e_U7e_U3d)  #644 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def _coconut_op_U3c_U5e_U5e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #651 (line in Coconut source)
    """
    (<^^~=) :: MonadState s m => Lens s s a b -> e -> m b
    """  #654 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U5e_U5e_U7e_U3d)  #651 (line in Coconut source)


@_coconut_tco  #658 (line in Coconut source)
def _coconut_op_U3c_U3c_U5e_U5e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #658 (line in Coconut source)
    """
    (<<^^~=) :: MonadState s m => Lens s s a b -> e -> m a
    """  #661 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ()))(y)))  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U5e_U5e_U7e_U3d)  #658 (line in Coconut source)


def _coconut_op_U2a_U2a_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #665 (line in Coconut source)
    """
    (**~) :: Setter s t a b -> a -> s -> t
    """  #668 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U2a_U7e)  #665 (line in Coconut source)


def _coconut_op_U3c_U2a_U2a_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #672 (line in Coconut source)
    """
    (<**~) :: Lens s t a b -> a -> s -> (b, t)
    """  #675 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2a_U2a_U7e)  #672 (line in Coconut source)


def _coconut_op_U3c_U3c_U2a_U2a_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #679 (line in Coconut source)
    """
    (<<**~) :: Lens s t a b -> a -> s -> (a, t)
    """  #682 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2a_U2a_U7e)  #679 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def _coconut_op_U2a_U2a_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #686 (line in Coconut source)
    """
    (**~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #689 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U2a_U7e_U3d)  #686 (line in Coconut source)


@_coconut_tco  #693 (line in Coconut source)
def _coconut_op_U3c_U2a_U2a_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #693 (line in Coconut source)
    """
    (<**~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #696 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2a_U2a_U7e_U3d)  #693 (line in Coconut source)


@_coconut_tco  #700 (line in Coconut source)
def _coconut_op_U3c_U3c_U2a_U2a_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #700 (line in Coconut source)
    """
    (<<**~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #703 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ()))(y)))  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2a_U2a_U7e_U3d)  #700 (line in Coconut source)


def _coconut_op_U7c_U7c_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #707 (line in Coconut source)
    """
    (||~) :: Setter s t a b -> Bool -> s -> t
    -- each focus or x
    """  #711 (line in Coconut source)
    return _coconut_lambda_partial(over, l, (lambda y: y or x))  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U7e)  #707 (line in Coconut source)


def _coconut_op_U3c_U7c_U7c_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #715 (line in Coconut source)
    """
    (<||~) :: Lens s t a b -> Bool -> s -> (b, t)
    """  #718 (line in Coconut source)
    return _coconut_lambda_partial(overNew, l, (lambda y: y or x))  #719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U7c_U7e)  #715 (line in Coconut source)


def _coconut_op_U3c_U3c_U7c_U7c_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #722 (line in Coconut source)
    """
    (<<||~) :: Lens s t a b -> Bool -> s -> (a, t)
    """  #725 (line in Coconut source)
    return _coconut_lambda_partial(overOld, l, (lambda y: y or x))  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U7c_U7c_U7e)  #722 (line in Coconut source)


@_coconut_tco  #729 (line in Coconut source)
def _coconut_op_U7c_U7c_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #729 (line in Coconut source)
    """
    (||~=) :: MonadState s m => Setter s s a b -> Bool -> m ()
    """  #732 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (lambda y: y or x))  #733 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U7e_U3d)  #729 (line in Coconut source)


@_coconut_tco  #736 (line in Coconut source)
def _coconut_op_U3c_U7c_U7c_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #736 (line in Coconut source)
    """
    (<||~=) :: MonadState s m => Lens s s a b -> Bool -> m b
    """  #739 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((lambda y: y or x), ((lambda y: (y, y)), 0, False)))  #740 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U7c_U7e_U3d)  #736 (line in Coconut source)


@_coconut_tco  #743 (line in Coconut source)
def _coconut_op_U3c_U3c_U7c_U7c_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #743 (line in Coconut source)
    """
    (<<||~=) :: MonadState s m => Lens s s a b -> Bool -> m a
    """  #746 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (lambda y: y or x)(y)))  #747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U7c_U7c_U7e_U3d)  #743 (line in Coconut source)


def _coconut_op_U26_U26_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #750 (line in Coconut source)
    """
    (&&~) :: Setter s t a b -> Bool -> s -> t
    -- each focus and x
    """  #754 (line in Coconut source)
    return _coconut_lambda_partial(over, l, (lambda y: y and x))  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U26_U7e)  #750 (line in Coconut source)


def _coconut_op_U3c_U26_U26_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #758 (line in Coconut source)
    """
    (<&&~) :: Lens s t a b -> Bool -> s -> (b, t)
    """  #761 (line in Coconut source)
    return _coconut_lambda_partial(overNew, l, (lambda y: y and x))  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U26_U26_U7e)  #758 (line in Coconut source)


def _coconut_op_U3c_U3c_U26_U26_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #765 (line in Coconut source)
    """
    (<<&&~) :: Lens s t a b -> Bool -> s -> (a, t)
    """  #768 (line in Coconut source)
    return _coconut_lambda_partial(overOld, l, (lambda y: y and x))  #769 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U26_U26_U7e)  #765 (line in Coconut source)


@_coconut_tco  #772 (line in Coconut source)
def _coconut_op_U26_U26_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #772 (line in Coconut source)
    """
    (&&~=) :: MonadState s m => Setter s s a b -> Bool -> m ()
    """  #775 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (lambda y: y and x))  #776 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U26_U7e_U3d)  #772 (line in Coconut source)


@_coconut_tco  #779 (line in Coconut source)
def _coconut_op_U3c_U26_U26_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #779 (line in Coconut source)
    """
    (<&&~=) :: MonadState s m => Lens s s a b -> Bool -> m b
    """  #782 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((lambda y: y and x), ((lambda y: (y, y)), 0, False)))  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U26_U26_U7e_U3d)  #779 (line in Coconut source)


@_coconut_tco  #786 (line in Coconut source)
def _coconut_op_U3c_U3c_U26_U26_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #786 (line in Coconut source)
    """
    (<<&&~=) :: MonadState s m => Lens s s a b -> Bool -> m a
    """  #789 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (lambda y: y and x)(y)))  #790 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U26_U26_U7e_U3d)  #786 (line in Coconut source)


def _coconut_op_U3c_U3e_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #793 (line in Coconut source)
    """
    (<>~) :: Setter s t a b -> a -> s -> t
    -- appends x to each focus
    """  #797 (line in Coconut source)
    return _coconut_partial(over, l, _coconut_complex_partial(mappend, {1: x}, 2, ()))  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3e_U7e)  #793 (line in Coconut source)


def _coconut_op_U3c_U3c_U3e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #801 (line in Coconut source)
    """
    (<<>~) :: Lens s t a b -> a -> s -> (b, t)
    """  #804 (line in Coconut source)
    return _coconut_partial(overNew, l, _coconut_complex_partial(mappend, {1: x}, 2, ()))  #805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3e_U7e)  #801 (line in Coconut source)


def _coconut_op_U3c_U3c_U3c_U3e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #808 (line in Coconut source)
    """
    (<<<>~) :: Lens s t a b -> a -> s -> (a, t)
    """  #811 (line in Coconut source)
    return _coconut_partial(overOld, l, _coconut_complex_partial(mappend, {1: x}, 2, ()))  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3c_U3e_U7e)  #808 (line in Coconut source)


@_coconut_tco  #815 (line in Coconut source)
def _coconut_op_U3c_U3e_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #815 (line in Coconut source)
    """
    (<>~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #818 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, _coconut_complex_partial(mappend, {1: x}, 2, ()))  #819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3e_U7e_U3d)  #815 (line in Coconut source)


@_coconut_tco  #822 (line in Coconut source)
def _coconut_op_U3c_U3c_U3e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #822 (line in Coconut source)
    """
    (<<>~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #825 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose(_coconut_complex_partial(mappend, {1: x}, 2, ()), ((lambda y: (y, y)), 0, False)))  #826 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3e_U7e_U3d)  #822 (line in Coconut source)


@_coconut_tco  #829 (line in Coconut source)
def _coconut_op_U3c_U3c_U3c_U3e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #829 (line in Coconut source)
    """
    (<<<>~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #832 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, _coconut_complex_partial(mappend, {1: x}, 2, ())(y)))  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3c_U3e_U7e_U3d)  #829 (line in Coconut source)


def _coconut_op_U3c_U7c_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #836 (line in Coconut source)
    """
    (<|~) :: Setter s t a b -> a -> s -> t
    -- adds x to the start of each focus
    """  #840 (line in Coconut source)
    return _coconut_partial(over, l, _coconut_partial(cons, x))  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U7e)  #836 (line in Coconut source)


def _coconut_op_U3c_U3c_U7c_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #844 (line in Coconut source)
    """
    (<<|~) :: Lens s t a b -> a -> s -> (b, t)
    """  #847 (line in Coconut source)
    return _coconut_partial(overNew, l, _coconut_partial(cons, x))  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U7c_U7e)  #844 (line in Coconut source)


def _coconut_op_U3c_U3c_U3c_U7c_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #851 (line in Coconut source)
    """
    (<<<|~) :: Lens s t a b -> a -> s -> (a, t)
    """  #854 (line in Coconut source)
    return _coconut_partial(overOld, l, _coconut_partial(cons, x))  #855 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3c_U7c_U7e)  #851 (line in Coconut source)


@_coconut_tco  #858 (line in Coconut source)
def _coconut_op_U3c_U7c_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #858 (line in Coconut source)
    """
    (<|~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #861 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, _coconut_partial(cons, x))  #862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U7e_U3d)  #858 (line in Coconut source)


@_coconut_tco  #865 (line in Coconut source)
def _coconut_op_U3c_U3c_U7c_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #865 (line in Coconut source)
    """
    (<<|~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #868 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose(_coconut_partial(cons, x), ((lambda y: (y, y)), 0, False)))  #869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U7c_U7e_U3d)  #865 (line in Coconut source)


@_coconut_tco  #872 (line in Coconut source)
def _coconut_op_U3c_U3c_U3c_U7c_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #872 (line in Coconut source)
    """
    (<<<|~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #875 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, _coconut_partial(cons, x)(y)))  #876 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3c_U7c_U7e_U3d)  #872 (line in Coconut source)


def _coconut_op_U7c_U3e_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #879 (line in Coconut source)
    """
    (|>~) :: Setter s t a b -> a -> s -> t
    -- adds x to the end of each focus
    """  #883 (line in Coconut source)
    return _coconut_partial(over, l, _coconut_complex_partial(snoc, {1: x}, 2, ()))  #884 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U3e_U7e)  #879 (line in Coconut source)


def _coconut_op_U3c_U7c_U3e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #887 (line in Coconut source)
    """
    (<|>~) :: Lens s t a b -> a -> s -> (b, t)
    """  #890 (line in Coconut source)
    return _coconut_partial(overNew, l, _coconut_complex_partial(snoc, {1: x}, 2, ()))  #891 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U3e_U7e)  #887 (line in Coconut source)


def _coconut_op_U3c_U3c_U7c_U3e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #894 (line in Coconut source)
    """
    (<<|>~) :: Lens s t a b -> a -> s -> (a, t)
    """  #897 (line in Coconut source)
    return _coconut_partial(overOld, l, _coconut_complex_partial(snoc, {1: x}, 2, ()))  #898 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U7c_U3e_U7e)  #894 (line in Coconut source)


@_coconut_tco  #901 (line in Coconut source)
def _coconut_op_U7c_U3e_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #901 (line in Coconut source)
    """
    (|>~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #904 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, _coconut_complex_partial(snoc, {1: x}, 2, ()))  #905 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U3e_U7e_U3d)  #901 (line in Coconut source)


@_coconut_tco  #908 (line in Coconut source)
def _coconut_op_U3c_U7c_U3e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #908 (line in Coconut source)
    """
    (<|>~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #911 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose(_coconut_complex_partial(snoc, {1: x}, 2, ()), ((lambda y: (y, y)), 0, False)))  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U3e_U7e_U3d)  #908 (line in Coconut source)


@_coconut_tco  #915 (line in Coconut source)
def _coconut_op_U3c_U3c_U7c_U3e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #915 (line in Coconut source)
    """
    (<<|>~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #918 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, _coconut_complex_partial(snoc, {1: x}, 2, ())(y)))  #919 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U7c_U3e_U7e_U3d)  #915 (line in Coconut source)


__all__ = ["_coconut_op_U5e_U2e", "_coconut_op_U5e_U2e_U2e", "_coconut_op_U5e_U3f", "_coconut_op_U5e_U3f_U21", "_coconut_op_U5e_U40_U2e", "_coconut_op_U5e_U40_U2e_U2e", "_coconut_op_U5e_U40_U3f", "_coconut_op_U5e_U40_U3f_U21", "_coconut_op_U3c_U2e", "_coconut_op_U3c_U2e_U3e", "_coconut_op_U25_U25_U7e", "_coconut_op_U25_U25_U40_U7e", "_coconut_op_U25_U40_U7e", "_coconut_op_U2e_U40_U7e", "_coconut_op_U25_U40_U7e_U3d", "_coconut_op_U26_U7e", "_coconut_op_U3c_U7e", "_coconut_op_U25_U7e", "_coconut_op_U3c_U25_U7e", "_coconut_op_U3c_U3c_U25_U7e", "_coconut_op_U25_U7e_U3d", "_coconut_op_U3c_U25_U7e_U3d", "_coconut_op_U3c_U3c_U25_U7e_U3d", "_coconut_op_U2e_U7e", "_coconut_op_U3c_U2e_U7e", "_coconut_op_U3c_U3c_U2e_U7e", "_coconut_op_U2e_U7e_U3d", "_coconut_op_U3c_U2e_U7e_U3d", "_coconut_op_U3c_U3c_U2e_U7e_U3d", "_coconut_op_U3f_U7e", "_coconut_op_U3c_U3f_U7e", "_coconut_op_U3c_U3c_U3f_U7e", "_coconut_op_U3f_U7e_U3d", "_coconut_op_U3c_U3f_U7e_U3d", "_coconut_op_U3c_U3c_U3f_U7e_U3d", "_coconut_op_U2b_U7e", "_coconut_op_U3c_U2b_U7e", "_coconut_op_U3c_U3c_U2b_U7e", "_coconut_op_U2b_U7e_U3d", "_coconut_op_U3c_U2b_U7e_U3d", "_coconut_op_U3c_U3c_U2b_U7e_U3d", "_coconut_op_U2d_U7e", "_coconut_op_U3c_U2d_U7e", "_coconut_op_U3c_U3c_U2d_U7e", "_coconut_op_U2d_U7e_U3d", "_coconut_op_U3c_U2d_U7e_U3d", "_coconut_op_U3c_U3c_U2d_U7e_U3d", "_coconut_op_U2a_U7e", "_coconut_op_U3c_U2a_U7e", "_coconut_op_U3c_U3c_U2a_U7e", "_coconut_op_U2a_U7e_U3d", "_coconut_op_U3c_U2a_U7e_U3d", "_coconut_op_U3c_U3c_U2a_U7e_U3d", "_coconut_op_U2f_U2f_U7e", "_coconut_op_U3c_U2f_U2f_U7e", "_coconut_op_U3c_U3c_U2f_U2f_U7e", "_coconut_op_U2f_U2f_U7e_U3d", "_coconut_op_U3c_U2f_U2f_U7e_U3d", "_coconut_op_U3c_U3c_U2f_U2f_U7e_U3d", "_coconut_op_U5e_U7e", "_coconut_op_U3c_U5e_U7e", "_coconut_op_U3c_U3c_U5e_U7e", "_coconut_op_U5e_U7e_U3d", "_coconut_op_U3c_U5e_U7e_U3d", "_coconut_op_U3c_U3c_U5e_U7e_U3d", "_coconut_op_U5e_U5e_U7e", "_coconut_op_U3c_U5e_U5e_U7e", "_coconut_op_U3c_U3c_U5e_U5e_U7e", "_coconut_op_U5e_U5e_U7e_U3d", "_coconut_op_U3c_U5e_U5e_U7e_U3d", "_coconut_op_U3c_U3c_U5e_U5e_U7e_U3d", "_coconut_op_U2a_U2a_U7e", "_coconut_op_U3c_U2a_U2a_U7e", "_coconut_op_U3c_U3c_U2a_U2a_U7e", "_coconut_op_U2a_U2a_U7e_U3d", "_coconut_op_U3c_U2a_U2a_U7e_U3d", "_coconut_op_U3c_U3c_U2a_U2a_U7e_U3d", "_coconut_op_U7c_U7c_U7e", "_coconut_op_U3c_U7c_U7c_U7e", "_coconut_op_U3c_U3c_U7c_U7c_U7e", "_coconut_op_U7c_U7c_U7e_U3d", "_coconut_op_U3c_U7c_U7c_U7e_U3d", "_coconut_op_U3c_U3c_U7c_U7c_U7e_U3d", "_coconut_op_U26_U26_U7e", "_coconut_op_U3c_U26_U26_U7e", "_coconut_op_U3c_U3c_U26_U26_U7e", "_coconut_op_U26_U26_U7e_U3d", "_coconut_op_U3c_U26_U26_U7e_U3d", "_coconut_op_U3c_U3c_U26_U26_U7e_U3d", "_coconut_op_U3c_U3e_U7e", "_coconut_op_U3c_U3c_U3e_U7e", "_coconut_op_U3c_U3c_U3c_U3e_U7e", "_coconut_op_U3c_U3e_U7e_U3d", "_coconut_op_U3c_U3c_U3e_U7e_U3d", "_coconut_op_U3c_U3c_U3c_U3e_U7e_U3d", "_coconut_op_U3c_U7c_U7e", "_coconut_op_U3c_U3c_U7c_U7e", "_coconut_op_U3c_U3c_U3c_U7c_U7e", "_coconut_op_U3c_U7c_U7e_U3d", "_coconut_op_U3c_U3c_U7c_U7e_U3d", "_coconut_op_U3c_U3c_U3c_U7c_U7e_U3d", "_coconut_op_U7c_U3e_U7e", "_coconut_op_U3c_U7c_U3e_U7e", "_coconut_op_U3c_U3c_U7c_U3e_U7e", "_coconut_op_U7c_U3e_U7e_U3d", "_coconut_op_U3c_U7c_U3e_U7e_U3d", "_coconut_op_U3c_U3c_U7c_U3e_U7e_U3d"]  #922 (line in Coconut source)
