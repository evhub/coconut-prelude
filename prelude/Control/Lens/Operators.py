#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb0560de7

# Compiled with Coconut version 3.4.0-post_dev75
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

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
from prelude.Control.Lens.Traversal import traverseOf  #38 (line in Coconut source)
from prelude.Control.Lens.Traversal import itraverseOf  #38 (line in Coconut source)
from prelude.Control.Lens.Type import Optic  #39 (line in Coconut source)
from prelude.Control.Lens.Type import Getter  #39 (line in Coconut source)
from prelude.Control.Lens.Type import Fold  #39 (line in Coconut source)
from prelude.Control.Lens.Type import Setter  #39 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #39 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #39 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedGetter  #39 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedFold  #39 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedSetter  #39 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedTraversal  #39 (line in Coconut source)
from prelude.Control.Monad.State import execState  #51 (line in Coconut source)




@_coconut_tco  #163 (line in Coconut source)
def _coconut_op_U5e_U2e(s: T.Any, l: Getter) -> T.Any:  #163 (line in Coconut source)
    """
    (^.) :: s -> Getter s a -> a
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(view)(l, s)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2e)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _coconut_op_U5e_U2e_U2e(s: T.Any, l: Fold) -> T.List[T.Any]:  #170 (line in Coconut source)
    """
    (^..) :: s -> Fold s a -> [a]
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(toListOf)(l, s)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2e_U2e)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _coconut_op_U5e_U3f(s: T.Any, l: Fold) -> Maybe[T.Any]:  #177 (line in Coconut source)
    """
    (^?) :: s -> Fold s a -> Maybe a
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(preview)(l, s)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U3f)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def _coconut_op_U5e_U3f_U21(s: T.Any, l: Fold) -> T.Any:  #184 (line in Coconut source)
    """
    (^?!) :: s -> Fold s a -> a
    -- the first focus, which has to exist
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(preview(l, s))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U3f_U21)  #184 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def _coconut_op_U5e_U40_U2e(s: T.Any, l: IndexedGetter) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #192 (line in Coconut source)
    """
    (^@.) :: s -> IndexedGetter i s a -> (i, a)
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(iview)(l, s)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U40_U2e)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _coconut_op_U5e_U40_U2e_U2e(s: T.Any, l: IndexedFold) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #199 (line in Coconut source)
    """
    (^@..) :: s -> IndexedFold i s a -> [(i, a)]
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(itoListOf)(l, s)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U40_U2e_U2e)  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _coconut_op_U5e_U40_U3f(s: T.Any, l: IndexedFold) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #206 (line in Coconut source)
    """
    (^@?) :: s -> IndexedFold i s a -> Maybe (i, a)
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(ipreview)(l, s)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U40_U3f)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def _coconut_op_U5e_U40_U3f_U21(s: T.Any, l: IndexedFold) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #213 (line in Coconut source)
    """
    (^@?!) :: s -> IndexedFold i s a -> (i, a)
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(ipreview(l, s))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U40_U3f_U21)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _coconut_op_U3c_U2e(l: Optic, r: Optic) -> Optic:  #220 (line in Coconut source)
    """
    (<.) :: IndexedTraversal i s t a b -> Traversal a b c d -> IndexedTraversal i s t c d
    -- l .. r with l's indices
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(indexBy)(l, r)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e)  #220 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def _coconut_op_U3c_U2e_U3e(l: Optic, r: Optic) -> Optic:  #228 (line in Coconut source)
    """
    (<.>) :: IndexedTraversal i s t a b -> IndexedTraversal j a b c d -> IndexedTraversal (i, j) s t c d
    -- l .. r with pairs of both indices
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(icompose)(lambda i, j: (i, j), l, r)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U3e)  #228 (line in Coconut source)


def _coconut_op_U25_U25_U7e(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #236 (line in Coconut source)
    """
    (%%~) :: Traversal s t a b -> (a -> f b) -> s -> f t
    """  #239 (line in Coconut source)
    return _coconut_partial(traverseOf, l, func)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U25_U7e)  #236 (line in Coconut source)


def _coconut_op_U25_U25_U40_U7e(l: IndexedTraversal, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #243 (line in Coconut source)
    """
    (%%@~) :: IndexedTraversal i s t a b -> (i -> a -> f b) -> s -> f t
    """  #246 (line in Coconut source)
    return _coconut_partial(itraverseOf, l, func)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U25_U40_U7e)  #243 (line in Coconut source)


def _coconut_op_U25_U40_U7e(l: IndexedSetter, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #250 (line in Coconut source)
    """
    (%@~) :: IndexedSetter i s t a b -> (i -> a -> b) -> s -> t
    """  #253 (line in Coconut source)
    return _coconut_partial(iover, l, func)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U40_U7e)  #250 (line in Coconut source)


def _coconut_op_U2e_U40_U7e(l: IndexedSetter, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #257 (line in Coconut source)
    """
    (.@~) :: IndexedSetter i s t a b -> (i -> b) -> s -> t
    """  #260 (line in Coconut source)
    return _coconut_partial(iset, l, func)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U40_U7e)  #257 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def _coconut_op_U25_U40_U7e_U3d(l: IndexedSetter, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #264 (line in Coconut source)
    """
    (%@~=) :: MonadState s m => IndexedSetter i s s a b -> (i -> a -> b) -> m ()
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(imodifying)(l, func)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U40_U7e_U3d)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _coconut_op_U26_U7e(s: T.Any, m: T.Any) -> T.Any:  #271 (line in Coconut source)
    """
    (&~) :: s -> State s a -> s
    -- updates s with State operators: s &~ (_1 .~= 5)
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(execState)(m, s)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U7e)  #271 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def _coconut_op_U3c_U7e(l: Setter, m: T.Any) -> T.Any:  #279 (line in Coconut source)
    """
    (<~) :: MonadState s m => Setter s s a b -> m b -> m ()
    -- sets part of the state to the result of an action
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, _coconut_partial(assign, l))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7e)  #279 (line in Coconut source)


def _coconut_op_U25_U7e(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #287 (line in Coconut source)
    """
    (%~) :: Setter s t a b -> (a -> b) -> s -> t
    -- applies a function to each focus
    """  #291 (line in Coconut source)
    return _coconut_partial(over, l, func)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U7e)  #287 (line in Coconut source)


def _coconut_op_U3c_U25_U7e(l: Lens, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #295 (line in Coconut source)
    """
    (<%~) :: Lens s t a b -> (a -> b) -> s -> (b, t)
    """  #298 (line in Coconut source)
    return _coconut_partial(overNew, l, func)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U25_U7e)  #295 (line in Coconut source)


def _coconut_op_U3c_U3c_U25_U7e(l: Lens, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #302 (line in Coconut source)
    """
    (<<%~) :: Lens s t a b -> (a -> b) -> s -> (a, t)
    """  #305 (line in Coconut source)
    return _coconut_partial(overOld, l, func)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U25_U7e)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _coconut_op_U25_U7e_U3d(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #309 (line in Coconut source)
    """
    (%~=) :: MonadState s m => Setter s s a b -> (a -> b) -> m ()
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, func)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U7e_U3d)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def _coconut_op_U3c_U25_U7e_U3d(l: Lens, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #316 (line in Coconut source)
    """
    (<%~=) :: MonadState s m => Lens s s a b -> (a -> b) -> m b
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose(func, ((lambda y: (y, y)), 0, False)))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U25_U7e_U3d)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def _coconut_op_U3c_U3c_U25_U7e_U3d(l: Lens, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #323 (line in Coconut source)
    """
    (<<%~=) :: MonadState s m => Lens s s a b -> (a -> b) -> m a
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, func(y)))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U25_U7e_U3d)  #323 (line in Coconut source)


def _coconut_op_U2e_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #330 (line in Coconut source)
    """
    (.~) :: Setter s t a b -> b -> s -> t
    -- sets each focus
    """  #334 (line in Coconut source)
    return _coconut_partial(set, l, x)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7e)  #330 (line in Coconut source)


def _coconut_op_U3c_U2e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #338 (line in Coconut source)
    """
    (<.~) :: Lens s t a b -> b -> s -> (b, t)
    """  #341 (line in Coconut source)
    return _coconut_partial(overNew, l, const(x))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U7e)  #338 (line in Coconut source)


def _coconut_op_U3c_U3c_U2e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #345 (line in Coconut source)
    """
    (<<.~) :: Lens s t a b -> b -> s -> (a, t)
    """  #348 (line in Coconut source)
    return _coconut_partial(overOld, l, const(x))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2e_U7e)  #345 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _coconut_op_U2e_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #352 (line in Coconut source)
    """
    (.~=) :: MonadState s m => Setter s s a b -> b -> m ()
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(assign)(l, x)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7e_U3d)  #352 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def _coconut_op_U3c_U2e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #359 (line in Coconut source)
    """
    (<.~=) :: MonadState s m => Lens s s a b -> b -> m b
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose(const(x), ((lambda y: (y, y)), 0, False)))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U7e_U3d)  #359 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def _coconut_op_U3c_U3c_U2e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #366 (line in Coconut source)
    """
    (<<.~=) :: MonadState s m => Lens s s a b -> b -> m a
    """  #369 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, const(x)(y)))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2e_U7e_U3d)  #366 (line in Coconut source)


def _coconut_op_U3f_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #373 (line in Coconut source)
    """
    (?~) :: Setter s t a b -> b -> s -> t
    -- sets each focus to Just(x)
    """  #377 (line in Coconut source)
    return _coconut_partial(over, l, const(Just(x)))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3f_U7e)  #373 (line in Coconut source)


def _coconut_op_U3c_U3f_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #381 (line in Coconut source)
    """
    (<?~) :: Lens s t a (Maybe b) -> b -> s -> (b, t)
    """  #384 (line in Coconut source)
    return _coconut_partial(overWith, l, const((x, Just(x))))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U7e)  #381 (line in Coconut source)


def _coconut_op_U3c_U3c_U3f_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #388 (line in Coconut source)
    """
    (<<?~) :: Lens s t a b -> b -> s -> (a, t)
    """  #391 (line in Coconut source)
    return _coconut_partial(overOld, l, const(Just(x)))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3f_U7e)  #388 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def _coconut_op_U3f_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #395 (line in Coconut source)
    """
    (?~=) :: MonadState s m => Setter s s a b -> b -> m ()
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, const(Just(x)))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3f_U7e_U3d)  #395 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def _coconut_op_U3c_U3f_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #402 (line in Coconut source)
    """
    (<?~=) :: MonadState s m => Lens s s a b -> b -> m b
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, const((x, Just(x))))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U7e_U3d)  #402 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def _coconut_op_U3c_U3c_U3f_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #409 (line in Coconut source)
    """
    (<<?~=) :: MonadState s m => Lens s s a b -> b -> m a
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, const(Just(x))(y)))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3f_U7e_U3d)  #409 (line in Coconut source)


def _coconut_op_U2b_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #416 (line in Coconut source)
    """
    (+~) :: Setter s t a b -> a -> s -> t
    -- adds x to each focus
    """  #420 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U7e)  #416 (line in Coconut source)


def _coconut_op_U3c_U2b_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #424 (line in Coconut source)
    """
    (<+~) :: Lens s t a b -> a -> s -> (b, t)
    """  #427 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U7e)  #424 (line in Coconut source)


def _coconut_op_U3c_U3c_U2b_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #431 (line in Coconut source)
    """
    (<<+~) :: Lens s t a b -> a -> s -> (a, t)
    """  #434 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2b_U7e)  #431 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def _coconut_op_U2b_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #438 (line in Coconut source)
    """
    (+~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U7e_U3d)  #438 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def _coconut_op_U3c_U2b_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #445 (line in Coconut source)
    """
    (<+~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U7e_U3d)  #445 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def _coconut_op_U3c_U3c_U2b_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #452 (line in Coconut source)
    """
    (<<+~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))(y)))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2b_U7e_U3d)  #452 (line in Coconut source)


def _coconut_op_U2d_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #459 (line in Coconut source)
    """
    (-~) :: Setter s t a b -> a -> s -> t
    -- subtracts x from each focus
    """  #463 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut_minus, {1: x}, 2, ())))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U7e)  #459 (line in Coconut source)


def _coconut_op_U3c_U2d_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #467 (line in Coconut source)
    """
    (<-~) :: Lens s t a b -> a -> s -> (b, t)
    """  #470 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut_minus, {1: x}, 2, ())))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2d_U7e)  #467 (line in Coconut source)


def _coconut_op_U3c_U3c_U2d_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #474 (line in Coconut source)
    """
    (<<-~) :: Lens s t a b -> a -> s -> (a, t)
    """  #477 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut_minus, {1: x}, 2, ())))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2d_U7e)  #474 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def _coconut_op_U2d_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #481 (line in Coconut source)
    """
    (-~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut_minus, {1: x}, 2, ())))  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U7e_U3d)  #481 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def _coconut_op_U3c_U2d_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #488 (line in Coconut source)
    """
    (<-~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut_minus, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2d_U7e_U3d)  #488 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def _coconut_op_U3c_U3c_U2d_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #495 (line in Coconut source)
    """
    (<<-~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut_minus, {1: x}, 2, ()))(y)))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2d_U7e_U3d)  #495 (line in Coconut source)


def _coconut_op_U2a_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #502 (line in Coconut source)
    """
    (*~) :: Setter s t a b -> a -> s -> t
    -- multiplies each focus by x
    """  #506 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ())))  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U7e)  #502 (line in Coconut source)


def _coconut_op_U3c_U2a_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #510 (line in Coconut source)
    """
    (<*~) :: Lens s t a b -> a -> s -> (b, t)
    """  #513 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ())))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2a_U7e)  #510 (line in Coconut source)


def _coconut_op_U3c_U3c_U2a_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #517 (line in Coconut source)
    """
    (<<*~) :: Lens s t a b -> a -> s -> (a, t)
    """  #520 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ())))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2a_U7e)  #517 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def _coconut_op_U2a_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #524 (line in Coconut source)
    """
    (*~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ())))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U7e_U3d)  #524 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def _coconut_op_U3c_U2a_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #531 (line in Coconut source)
    """
    (<*~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #534 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2a_U7e_U3d)  #531 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def _coconut_op_U3c_U3c_U2a_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #538 (line in Coconut source)
    """
    (<<*~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ()))(y)))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2a_U7e_U3d)  #538 (line in Coconut source)


def _coconut_op_U2f_U2f_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #545 (line in Coconut source)
    """
    (//~) :: Setter s t a b -> a -> s -> t
    -- divides each focus by x (with /, not //)
    """  #549 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut.operator.truediv, {1: x}, 2, ())))  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U2f_U7e)  #545 (line in Coconut source)


def _coconut_op_U3c_U2f_U2f_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #553 (line in Coconut source)
    """
    (<//~) :: Lens s t a b -> a -> s -> (b, t)
    """  #556 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut.operator.truediv, {1: x}, 2, ())))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2f_U2f_U7e)  #553 (line in Coconut source)


def _coconut_op_U3c_U3c_U2f_U2f_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #560 (line in Coconut source)
    """
    (<<//~) :: Lens s t a b -> a -> s -> (a, t)
    """  #563 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut.operator.truediv, {1: x}, 2, ())))  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2f_U2f_U7e)  #560 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def _coconut_op_U2f_U2f_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #567 (line in Coconut source)
    """
    (//~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #570 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut.operator.truediv, {1: x}, 2, ())))  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U2f_U7e_U3d)  #567 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def _coconut_op_U3c_U2f_U2f_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #574 (line in Coconut source)
    """
    (<//~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #577 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut.operator.truediv, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2f_U2f_U7e_U3d)  #574 (line in Coconut source)


@_coconut_tco  #581 (line in Coconut source)
def _coconut_op_U3c_U3c_U2f_U2f_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #581 (line in Coconut source)
    """
    (<<//~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut.operator.truediv, {1: x}, 2, ()))(y)))  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2f_U2f_U7e_U3d)  #581 (line in Coconut source)


def _coconut_op_U5e_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #588 (line in Coconut source)
    """
    (^~) :: Setter s t a b -> e -> s -> t
    -- raises each focus to the power x
    """  #592 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U7e)  #588 (line in Coconut source)


def _coconut_op_U3c_U5e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #596 (line in Coconut source)
    """
    (<^~) :: Lens s t a b -> e -> s -> (b, t)
    """  #599 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U5e_U7e)  #596 (line in Coconut source)


def _coconut_op_U3c_U3c_U5e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #603 (line in Coconut source)
    """
    (<<^~) :: Lens s t a b -> e -> s -> (a, t)
    """  #606 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U5e_U7e)  #603 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def _coconut_op_U5e_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #610 (line in Coconut source)
    """
    (^~=) :: MonadState s m => Setter s s a b -> e -> m ()
    """  #613 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U7e_U3d)  #610 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def _coconut_op_U3c_U5e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #617 (line in Coconut source)
    """
    (<^~=) :: MonadState s m => Lens s s a b -> e -> m b
    """  #620 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U5e_U7e_U3d)  #617 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def _coconut_op_U3c_U3c_U5e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #624 (line in Coconut source)
    """
    (<<^~=) :: MonadState s m => Lens s s a b -> e -> m a
    """  #627 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ()))(y)))  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U5e_U7e_U3d)  #624 (line in Coconut source)


def _coconut_op_U5e_U5e_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #631 (line in Coconut source)
    """
    (^^~) :: Setter s t a b -> e -> s -> t
    """  #634 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U5e_U7e)  #631 (line in Coconut source)


def _coconut_op_U3c_U5e_U5e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #638 (line in Coconut source)
    """
    (<^^~) :: Lens s t a b -> e -> s -> (b, t)
    """  #641 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U5e_U5e_U7e)  #638 (line in Coconut source)


def _coconut_op_U3c_U3c_U5e_U5e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #645 (line in Coconut source)
    """
    (<<^^~) :: Lens s t a b -> e -> s -> (a, t)
    """  #648 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U5e_U5e_U7e)  #645 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def _coconut_op_U5e_U5e_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #652 (line in Coconut source)
    """
    (^^~=) :: MonadState s m => Setter s s a b -> e -> m ()
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U5e_U7e_U3d)  #652 (line in Coconut source)


@_coconut_tco  #659 (line in Coconut source)
def _coconut_op_U3c_U5e_U5e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #659 (line in Coconut source)
    """
    (<^^~=) :: MonadState s m => Lens s s a b -> e -> m b
    """  #662 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U5e_U5e_U7e_U3d)  #659 (line in Coconut source)


@_coconut_tco  #666 (line in Coconut source)
def _coconut_op_U3c_U3c_U5e_U5e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #666 (line in Coconut source)
    """
    (<<^^~=) :: MonadState s m => Lens s s a b -> e -> m a
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ()))(y)))  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U5e_U5e_U7e_U3d)  #666 (line in Coconut source)


def _coconut_op_U2a_U2a_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #673 (line in Coconut source)
    """
    (**~) :: Setter s t a b -> a -> s -> t
    """  #676 (line in Coconut source)
    return _coconut_partial(over, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U2a_U7e)  #673 (line in Coconut source)


def _coconut_op_U3c_U2a_U2a_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #680 (line in Coconut source)
    """
    (<**~) :: Lens s t a b -> a -> s -> (b, t)
    """  #683 (line in Coconut source)
    return _coconut_partial(overNew, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2a_U2a_U7e)  #680 (line in Coconut source)


def _coconut_op_U3c_U3c_U2a_U2a_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #687 (line in Coconut source)
    """
    (<<**~) :: Lens s t a b -> a -> s -> (a, t)
    """  #690 (line in Coconut source)
    return _coconut_partial(overOld, l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2a_U2a_U7e)  #687 (line in Coconut source)


@_coconut_tco  #694 (line in Coconut source)
def _coconut_op_U2a_U2a_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #694 (line in Coconut source)
    """
    (**~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #697 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())))  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U2a_U7e_U3d)  #694 (line in Coconut source)


@_coconut_tco  #701 (line in Coconut source)
def _coconut_op_U3c_U2a_U2a_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #701 (line in Coconut source)
    """
    (<**~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #704 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ())), ((lambda y: (y, y)), 0, False)))  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2a_U2a_U7e_U3d)  #701 (line in Coconut source)


@_coconut_tco  #708 (line in Coconut source)
def _coconut_op_U3c_U3c_U2a_U2a_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #708 (line in Coconut source)
    """
    (<<**~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #711 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (_coconut_complex_partial(_coconut.operator.pow, {1: x}, 2, ()))(y)))  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2a_U2a_U7e_U3d)  #708 (line in Coconut source)


def _coconut_op_U7c_U7c_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #715 (line in Coconut source)
    """
    (||~) :: Setter s t a b -> Bool -> s -> t
    -- each focus or x
    """  #719 (line in Coconut source)
    return _coconut_lambda_partial(over, l, (lambda y: y or x))  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U7e)  #715 (line in Coconut source)


def _coconut_op_U3c_U7c_U7c_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #723 (line in Coconut source)
    """
    (<||~) :: Lens s t a b -> Bool -> s -> (b, t)
    """  #726 (line in Coconut source)
    return _coconut_lambda_partial(overNew, l, (lambda y: y or x))  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U7c_U7e)  #723 (line in Coconut source)


def _coconut_op_U3c_U3c_U7c_U7c_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #730 (line in Coconut source)
    """
    (<<||~) :: Lens s t a b -> Bool -> s -> (a, t)
    """  #733 (line in Coconut source)
    return _coconut_lambda_partial(overOld, l, (lambda y: y or x))  #734 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U7c_U7c_U7e)  #730 (line in Coconut source)


@_coconut_tco  #737 (line in Coconut source)
def _coconut_op_U7c_U7c_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #737 (line in Coconut source)
    """
    (||~=) :: MonadState s m => Setter s s a b -> Bool -> m ()
    """  #740 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (lambda y: y or x))  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U7e_U3d)  #737 (line in Coconut source)


@_coconut_tco  #744 (line in Coconut source)
def _coconut_op_U3c_U7c_U7c_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #744 (line in Coconut source)
    """
    (<||~=) :: MonadState s m => Lens s s a b -> Bool -> m b
    """  #747 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((lambda y: y or x), ((lambda y: (y, y)), 0, False)))  #748 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U7c_U7e_U3d)  #744 (line in Coconut source)


@_coconut_tco  #751 (line in Coconut source)
def _coconut_op_U3c_U3c_U7c_U7c_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #751 (line in Coconut source)
    """
    (<<||~=) :: MonadState s m => Lens s s a b -> Bool -> m a
    """  #754 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (lambda y: y or x)(y)))  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U7c_U7c_U7e_U3d)  #751 (line in Coconut source)


def _coconut_op_U26_U26_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #758 (line in Coconut source)
    """
    (&&~) :: Setter s t a b -> Bool -> s -> t
    -- each focus and x
    """  #762 (line in Coconut source)
    return _coconut_lambda_partial(over, l, (lambda y: y and x))  #763 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U26_U7e)  #758 (line in Coconut source)


def _coconut_op_U3c_U26_U26_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #766 (line in Coconut source)
    """
    (<&&~) :: Lens s t a b -> Bool -> s -> (b, t)
    """  #769 (line in Coconut source)
    return _coconut_lambda_partial(overNew, l, (lambda y: y and x))  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U26_U26_U7e)  #766 (line in Coconut source)


def _coconut_op_U3c_U3c_U26_U26_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #773 (line in Coconut source)
    """
    (<<&&~) :: Lens s t a b -> Bool -> s -> (a, t)
    """  #776 (line in Coconut source)
    return _coconut_lambda_partial(overOld, l, (lambda y: y and x))  #777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U26_U26_U7e)  #773 (line in Coconut source)


@_coconut_tco  #780 (line in Coconut source)
def _coconut_op_U26_U26_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #780 (line in Coconut source)
    """
    (&&~=) :: MonadState s m => Setter s s a b -> Bool -> m ()
    """  #783 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, (lambda y: y and x))  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U26_U7e_U3d)  #780 (line in Coconut source)


@_coconut_tco  #787 (line in Coconut source)
def _coconut_op_U3c_U26_U26_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #787 (line in Coconut source)
    """
    (<&&~=) :: MonadState s m => Lens s s a b -> Bool -> m b
    """  #790 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose((lambda y: y and x), ((lambda y: (y, y)), 0, False)))  #791 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U26_U26_U7e_U3d)  #787 (line in Coconut source)


@_coconut_tco  #794 (line in Coconut source)
def _coconut_op_U3c_U3c_U26_U26_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #794 (line in Coconut source)
    """
    (<<&&~=) :: MonadState s m => Lens s s a b -> Bool -> m a
    """  #797 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, (lambda y: y and x)(y)))  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U26_U26_U7e_U3d)  #794 (line in Coconut source)


def _coconut_op_U3c_U3e_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #801 (line in Coconut source)
    """
    (<>~) :: Setter s t a b -> a -> s -> t
    -- appends x to each focus
    """  #805 (line in Coconut source)
    return _coconut_partial(over, l, _coconut_complex_partial(mappend, {1: x}, 2, ()))  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3e_U7e)  #801 (line in Coconut source)


def _coconut_op_U3c_U3c_U3e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #809 (line in Coconut source)
    """
    (<<>~) :: Lens s t a b -> a -> s -> (b, t)
    """  #812 (line in Coconut source)
    return _coconut_partial(overNew, l, _coconut_complex_partial(mappend, {1: x}, 2, ()))  #813 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3e_U7e)  #809 (line in Coconut source)


def _coconut_op_U3c_U3c_U3c_U3e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #816 (line in Coconut source)
    """
    (<<<>~) :: Lens s t a b -> a -> s -> (a, t)
    """  #819 (line in Coconut source)
    return _coconut_partial(overOld, l, _coconut_complex_partial(mappend, {1: x}, 2, ()))  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3c_U3e_U7e)  #816 (line in Coconut source)


@_coconut_tco  #823 (line in Coconut source)
def _coconut_op_U3c_U3e_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #823 (line in Coconut source)
    """
    (<>~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #826 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, _coconut_complex_partial(mappend, {1: x}, 2, ()))  #827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3e_U7e_U3d)  #823 (line in Coconut source)


@_coconut_tco  #830 (line in Coconut source)
def _coconut_op_U3c_U3c_U3e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #830 (line in Coconut source)
    """
    (<<>~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #833 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose(_coconut_complex_partial(mappend, {1: x}, 2, ()), ((lambda y: (y, y)), 0, False)))  #834 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3e_U7e_U3d)  #830 (line in Coconut source)


@_coconut_tco  #837 (line in Coconut source)
def _coconut_op_U3c_U3c_U3c_U3e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #837 (line in Coconut source)
    """
    (<<<>~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #840 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, _coconut_complex_partial(mappend, {1: x}, 2, ())(y)))  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3c_U3e_U7e_U3d)  #837 (line in Coconut source)


def _coconut_op_U3c_U7c_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #844 (line in Coconut source)
    """
    (<|~) :: Setter s t a b -> a -> s -> t
    -- adds x to the start of each focus
    """  #848 (line in Coconut source)
    return _coconut_partial(over, l, _coconut_partial(cons, x))  #849 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U7e)  #844 (line in Coconut source)


def _coconut_op_U3c_U3c_U7c_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #852 (line in Coconut source)
    """
    (<<|~) :: Lens s t a b -> a -> s -> (b, t)
    """  #855 (line in Coconut source)
    return _coconut_partial(overNew, l, _coconut_partial(cons, x))  #856 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U7c_U7e)  #852 (line in Coconut source)


def _coconut_op_U3c_U3c_U3c_U7c_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #859 (line in Coconut source)
    """
    (<<<|~) :: Lens s t a b -> a -> s -> (a, t)
    """  #862 (line in Coconut source)
    return _coconut_partial(overOld, l, _coconut_partial(cons, x))  #863 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3c_U7c_U7e)  #859 (line in Coconut source)


@_coconut_tco  #866 (line in Coconut source)
def _coconut_op_U3c_U7c_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #866 (line in Coconut source)
    """
    (<|~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #869 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, _coconut_partial(cons, x))  #870 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U7e_U3d)  #866 (line in Coconut source)


@_coconut_tco  #873 (line in Coconut source)
def _coconut_op_U3c_U3c_U7c_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #873 (line in Coconut source)
    """
    (<<|~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #876 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose(_coconut_partial(cons, x), ((lambda y: (y, y)), 0, False)))  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U7c_U7e_U3d)  #873 (line in Coconut source)


@_coconut_tco  #880 (line in Coconut source)
def _coconut_op_U3c_U3c_U3c_U7c_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #880 (line in Coconut source)
    """
    (<<<|~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #883 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, _coconut_partial(cons, x)(y)))  #884 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3c_U7c_U7e_U3d)  #880 (line in Coconut source)


def _coconut_op_U7c_U3e_U7e(l: Setter, x: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #887 (line in Coconut source)
    """
    (|>~) :: Setter s t a b -> a -> s -> t
    -- adds x to the end of each focus
    """  #891 (line in Coconut source)
    return _coconut_partial(over, l, _coconut_complex_partial(snoc, {1: x}, 2, ()))  #892 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U3e_U7e)  #887 (line in Coconut source)


def _coconut_op_U3c_U7c_U3e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #895 (line in Coconut source)
    """
    (<|>~) :: Lens s t a b -> a -> s -> (b, t)
    """  #898 (line in Coconut source)
    return _coconut_partial(overNew, l, _coconut_complex_partial(snoc, {1: x}, 2, ()))  #899 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U3e_U7e)  #895 (line in Coconut source)


def _coconut_op_U3c_U3c_U7c_U3e_U7e(l: Lens, x: T.Any) -> _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #902 (line in Coconut source)
    """
    (<<|>~) :: Lens s t a b -> a -> s -> (a, t)
    """  #905 (line in Coconut source)
    return _coconut_partial(overOld, l, _coconut_complex_partial(snoc, {1: x}, 2, ()))  #906 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U7c_U3e_U7e)  #902 (line in Coconut source)


@_coconut_tco  #909 (line in Coconut source)
def _coconut_op_U7c_U3e_U7e_U3d(l: Setter, x: T.Any) -> T.Any:  #909 (line in Coconut source)
    """
    (|>~=) :: MonadState s m => Setter s s a b -> a -> m ()
    """  #912 (line in Coconut source)
    return _coconut_tail_call_of(modifying)(l, _coconut_complex_partial(snoc, {1: x}, 2, ()))  #913 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U3e_U7e_U3d)  #909 (line in Coconut source)


@_coconut_tco  #916 (line in Coconut source)
def _coconut_op_U3c_U7c_U3e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #916 (line in Coconut source)
    """
    (<|>~=) :: MonadState s m => Lens s s a b -> a -> m b
    """  #919 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, _coconut_base_compose(_coconut_complex_partial(snoc, {1: x}, 2, ()), ((lambda y: (y, y)), 0, False)))  #920 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U3e_U7e_U3d)  #916 (line in Coconut source)


@_coconut_tco  #923 (line in Coconut source)
def _coconut_op_U3c_U3c_U7c_U3e_U7e_U3d(l: Lens, x: T.Any) -> T.Any:  #923 (line in Coconut source)
    """
    (<<|>~=) :: MonadState s m => Lens s s a b -> a -> m a
    """  #926 (line in Coconut source)
    return _coconut_tail_call_of(modifyingWith)(l, lambda y: (y, _coconut_complex_partial(snoc, {1: x}, 2, ())(y)))  #927 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U7c_U3e_U7e_U3d)  #923 (line in Coconut source)


__all__ = ["_coconut_op_U5e_U2e", "_coconut_op_U5e_U2e_U2e", "_coconut_op_U5e_U3f", "_coconut_op_U5e_U3f_U21", "_coconut_op_U5e_U40_U2e", "_coconut_op_U5e_U40_U2e_U2e", "_coconut_op_U5e_U40_U3f", "_coconut_op_U5e_U40_U3f_U21", "_coconut_op_U3c_U2e", "_coconut_op_U3c_U2e_U3e", "_coconut_op_U25_U25_U7e", "_coconut_op_U25_U25_U40_U7e", "_coconut_op_U25_U40_U7e", "_coconut_op_U2e_U40_U7e", "_coconut_op_U25_U40_U7e_U3d", "_coconut_op_U26_U7e", "_coconut_op_U3c_U7e", "_coconut_op_U25_U7e", "_coconut_op_U3c_U25_U7e", "_coconut_op_U3c_U3c_U25_U7e", "_coconut_op_U25_U7e_U3d", "_coconut_op_U3c_U25_U7e_U3d", "_coconut_op_U3c_U3c_U25_U7e_U3d", "_coconut_op_U2e_U7e", "_coconut_op_U3c_U2e_U7e", "_coconut_op_U3c_U3c_U2e_U7e", "_coconut_op_U2e_U7e_U3d", "_coconut_op_U3c_U2e_U7e_U3d", "_coconut_op_U3c_U3c_U2e_U7e_U3d", "_coconut_op_U3f_U7e", "_coconut_op_U3c_U3f_U7e", "_coconut_op_U3c_U3c_U3f_U7e", "_coconut_op_U3f_U7e_U3d", "_coconut_op_U3c_U3f_U7e_U3d", "_coconut_op_U3c_U3c_U3f_U7e_U3d", "_coconut_op_U2b_U7e", "_coconut_op_U3c_U2b_U7e", "_coconut_op_U3c_U3c_U2b_U7e", "_coconut_op_U2b_U7e_U3d", "_coconut_op_U3c_U2b_U7e_U3d", "_coconut_op_U3c_U3c_U2b_U7e_U3d", "_coconut_op_U2d_U7e", "_coconut_op_U3c_U2d_U7e", "_coconut_op_U3c_U3c_U2d_U7e", "_coconut_op_U2d_U7e_U3d", "_coconut_op_U3c_U2d_U7e_U3d", "_coconut_op_U3c_U3c_U2d_U7e_U3d", "_coconut_op_U2a_U7e", "_coconut_op_U3c_U2a_U7e", "_coconut_op_U3c_U3c_U2a_U7e", "_coconut_op_U2a_U7e_U3d", "_coconut_op_U3c_U2a_U7e_U3d", "_coconut_op_U3c_U3c_U2a_U7e_U3d", "_coconut_op_U2f_U2f_U7e", "_coconut_op_U3c_U2f_U2f_U7e", "_coconut_op_U3c_U3c_U2f_U2f_U7e", "_coconut_op_U2f_U2f_U7e_U3d", "_coconut_op_U3c_U2f_U2f_U7e_U3d", "_coconut_op_U3c_U3c_U2f_U2f_U7e_U3d", "_coconut_op_U5e_U7e", "_coconut_op_U3c_U5e_U7e", "_coconut_op_U3c_U3c_U5e_U7e", "_coconut_op_U5e_U7e_U3d", "_coconut_op_U3c_U5e_U7e_U3d", "_coconut_op_U3c_U3c_U5e_U7e_U3d", "_coconut_op_U5e_U5e_U7e", "_coconut_op_U3c_U5e_U5e_U7e", "_coconut_op_U3c_U3c_U5e_U5e_U7e", "_coconut_op_U5e_U5e_U7e_U3d", "_coconut_op_U3c_U5e_U5e_U7e_U3d", "_coconut_op_U3c_U3c_U5e_U5e_U7e_U3d", "_coconut_op_U2a_U2a_U7e", "_coconut_op_U3c_U2a_U2a_U7e", "_coconut_op_U3c_U3c_U2a_U2a_U7e", "_coconut_op_U2a_U2a_U7e_U3d", "_coconut_op_U3c_U2a_U2a_U7e_U3d", "_coconut_op_U3c_U3c_U2a_U2a_U7e_U3d", "_coconut_op_U7c_U7c_U7e", "_coconut_op_U3c_U7c_U7c_U7e", "_coconut_op_U3c_U3c_U7c_U7c_U7e", "_coconut_op_U7c_U7c_U7e_U3d", "_coconut_op_U3c_U7c_U7c_U7e_U3d", "_coconut_op_U3c_U3c_U7c_U7c_U7e_U3d", "_coconut_op_U26_U26_U7e", "_coconut_op_U3c_U26_U26_U7e", "_coconut_op_U3c_U3c_U26_U26_U7e", "_coconut_op_U26_U26_U7e_U3d", "_coconut_op_U3c_U26_U26_U7e_U3d", "_coconut_op_U3c_U3c_U26_U26_U7e_U3d", "_coconut_op_U3c_U3e_U7e", "_coconut_op_U3c_U3c_U3e_U7e", "_coconut_op_U3c_U3c_U3c_U3e_U7e", "_coconut_op_U3c_U3e_U7e_U3d", "_coconut_op_U3c_U3c_U3e_U7e_U3d", "_coconut_op_U3c_U3c_U3c_U3e_U7e_U3d", "_coconut_op_U3c_U7c_U7e", "_coconut_op_U3c_U3c_U7c_U7e", "_coconut_op_U3c_U3c_U3c_U7c_U7e", "_coconut_op_U3c_U7c_U7e_U3d", "_coconut_op_U3c_U3c_U7c_U7e_U3d", "_coconut_op_U3c_U3c_U3c_U7c_U7e_U3d", "_coconut_op_U7c_U3e_U7e", "_coconut_op_U3c_U7c_U3e_U7e", "_coconut_op_U3c_U3c_U7c_U3e_U7e", "_coconut_op_U7c_U3e_U7e_U3d", "_coconut_op_U3c_U7c_U3e_U7e_U3d", "_coconut_op_U3c_U3c_U7c_U3e_U7e_U3d"]  #930 (line in Coconut source)
