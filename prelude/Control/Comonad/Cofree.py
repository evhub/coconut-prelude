#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8f7c1f35

# Compiled with Coconut version 3.4.0-post_dev20
# This file was compiled from ../../../prelude-source/Control/Comonad/Cofree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Comonad.Cofree (the free package): the cofree comonad of a
functor f, a tree in which every node has a value (head) and an f of
subtrees (tail). With f = Maybe it's a non-empty list, with f = [] a rose
tree, and with f = Identity an infinite stream.

A Cofree is lazy: the tails that unfold, coiter, fmap, and extend make are
only computed when they're looked at, so it can be infinite.

    nats = coiter(n => Identity(n + 1), 0)
    unwrap(unwrap(nats).runIdentity).runIdentity.head == 2
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import liftA2  #16 (line in Coconut source)
from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.foldable import traverse  #17 (line in Coconut source)
from prelude.base.foldable import toList  #17 (line in Coconut source)
from prelude.base.show import showsPrec  #18 (line in Coconut source)
from prelude.Control.Comonad import extract  #19 (line in Coconut source)
from prelude.Control.Comonad import extend  #19 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #50 (line in Coconut source)
class Cofree(_coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    data Cofree f a = a :< f (Cofree f a)
    -- Cofree(head, tail), or Cofree.lazy(head, () => tail). A Functor,
    --  Comonad, Foldable, and Traversable (if f is one)
    """  #27 (line in Coconut source)

    __match_args__ = ("head", "tail")  #29 (line in Coconut source)

    def __init__(self, head: _coconut_typevar_A_0, tail: T.Any) -> None:  #31 (line in Coconut source)
        self.head: _coconut_typevar_A_0 = head  #32 (line in Coconut source)
        self._tail = lambda: tail  #33 (line in Coconut source)


    @classmethod  #35 (line in Coconut source)
    def lazy(cls, head: _coconut_typevar_B_0, tail: _coconut.typing.Callable[[], T.Any]) -> Cofree[_coconut_typevar_B_0]:  #36 (line in Coconut source)
        """A Cofree whose tail is computed (once) when it's needed."""  #37 (line in Coconut source)
        w = Cofree(head, None)  #38 (line in Coconut source)
        w._tail = memoize(1)(tail)  # NOQA (setting up the lazy tail)  #39 (line in Coconut source)
        return w  #40 (line in Coconut source)


    @property  #42 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def tail(self) -> T.Any:  #43 (line in Coconut source)
        return _coconut_tail_call_of(self._tail)()  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Cofree[_coconut_typevar_B_1]:  #45 (line in Coconut source)
        return _coconut_tail_call_of(Cofree.lazy)(func(self.head), lambda: fmap(_coconut_partial(fmap, func), self.tail))  #46 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_A_0:  #48 (line in Coconut source)
        return self.head  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __extend__(self, func: _coconut.typing.Callable[[Cofree[_coconut_typevar_A_0]], _coconut_typevar_B_2]) -> Cofree[_coconut_typevar_B_2]:  #50 (line in Coconut source)
        return _coconut_tail_call_of(Cofree.lazy)(func(self), lambda: fmap(_coconut_partial(extend, func), self.tail))  #51 (line in Coconut source)


    def __toList__(self) -> T.Iterator[_coconut_typevar_A_0]:  #53 (line in Coconut source)
        return iter(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (self.head,), lambda: flatten((toList(w) for w in toList(self.tail)))))))  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> T.Any:  #55 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(Cofree, func(self.head), traverse(_coconut_partial(traverse, func), self.tail))  #56 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #58 (line in Coconut source)
        return (isinstance)(other, Cofree) and self.head == other.head and self.tail == other.tail  #59 (line in Coconut source)


    def __hash__(self) -> int:  #61 (line in Coconut source)
        return hash((Cofree, self.head, self.tail))  #61 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #63 (line in Coconut source)
        _coconut_where_inner_0 = showsPrec(6, self.head)(" :< " + showsPrec(6, self.tail)(""))  #65 (line in Coconut source)

        return lambda s: ("({_coconut_format_0})".format(_coconut_format_0=(_coconut_where_inner_0)) if d > 5 else _coconut_where_inner_0) + s  #64 (line in Coconut source)


    def __repr__(self) -> str:  #67 (line in Coconut source)
        return "Cofree({_coconut_format_0!r}, ...)".format(_coconut_format_0=(self.head))  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #67 (line in Coconut source)

def unwrap(w: Cofree[T.Any]) -> T.Any:  #70 (line in Coconut source)
    """
    unwrap :: ComonadCofree f w => w a -> f (w a)
    -- the tail
    """  #74 (line in Coconut source)
    return w.tail  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwrap)  #70 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def section(xs: T.Any) -> Cofree[T.Any]:  #78 (line in Coconut source)
    """
    section :: Comonad f => f a -> Cofree f a
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(Cofree.lazy)(extract(xs), lambda: extend(section, xs))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(section)  #78 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def coiter(func: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], x: _coconut_typevar_A_1) -> Cofree[_coconut_typevar_A_1]:  #85 (line in Coconut source)
    """
    coiter :: Functor f => (a -> f a) -> a -> Cofree f a
    -- x, then everything that func leads to from it
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(Cofree.lazy)(x, lambda: fmap(_coconut_partial(coiter, func), func(x)))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coiter)  #85 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def coiterW(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> Cofree[T.Any]:  #93 (line in Coconut source)
    """
    coiterW :: (Comonad w, Functor f) => (w a -> f (w a)) -> w a -> Cofree f a
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(Cofree.lazy)(extract(w), lambda: fmap(_coconut_partial(coiterW, func), func(w)))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coiterW)  #93 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def unfold(func: _coconut.typing.Callable[[_coconut_typevar_B_3], (_coconut.typing.Tuple[_coconut_typevar_A_2, T.Any])], seed: _coconut_typevar_B_3) -> Cofree[_coconut_typevar_A_2]:  #100 (line in Coconut source)
    """
    unfold :: Functor f => (b -> (a, f b)) -> b -> Cofree f a
    """  #103 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_seeds_0 = func(seed)  #105 (line in Coconut source)


    return _coconut_tail_call_of(Cofree.lazy)(_coconut_where_x_0, lambda: fmap(_coconut_partial(unfold, func), _coconut_where_seeds_0))  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def unfoldM(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #108 (line in Coconut source)
    """
    unfoldM :: (Traversable f, Monad m) => (b -> m (a, f b)) -> b -> m (Cofree f a)
    """  #111 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #112 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        _coconut_match_check_0 = False  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #112 (line in Coconut source)
            _coconut_match_set_name_seeds = _coconut_sentinel  #112 (line in Coconut source)
            x = _coconut_sentinel  #112 (line in Coconut source)
            seeds = _coconut_sentinel  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if _coconut_match_args_len == 1:  #112 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #112 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #112 (line in Coconut source)
                _coconut_match_set_name_seeds = _coconut_match_temp_0[1]  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_0 = True  #112 (line in Coconut source)
        if _coconut_match_check_0:  #112 (line in Coconut source)
            x = _coconut_match_set_name_x  #112 (line in Coconut source)
            seeds = _coconut_match_set_name_seeds  #112 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #112 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'func(seed) `bind` (def ((x, seeds)) => fmap(Cofree$(x), traverse(unfoldM$(func), seeds)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)
        if _coconut_match_check_0 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('func(seed) `bind` (def ((x, seeds)) => fmap(Cofree$(x), traverse(unfoldM$(func), seeds)))', _coconut_match_args)  #112 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_partial(Cofree, x), traverse(_coconut_partial(unfoldM, func), seeds))  #112 (line in Coconut source)

    return _coconut_tail_call_of((bind))(func(seed), (_coconut_lambda_0))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM)  #108 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def hoistCofree(nat: _coconut.typing.Callable[[T.Any], T.Any], w: Cofree[_coconut_typevar_A_3]) -> Cofree[_coconut_typevar_A_3]:  #115 (line in Coconut source)
    """
    hoistCofree :: Functor f => (forall x. f x -> g x) -> Cofree f a -> Cofree g a
    -- applies nat to every tail
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(Cofree.lazy)(w.head, lambda: nat(fmap(_coconut_partial(hoistCofree, nat), w.tail)))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistCofree)  #115 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def leaves(func: _coconut.typing.Callable[[T.Any], T.Any], w: Cofree[T.Any]) -> T.Any:  #123 (line in Coconut source)
    """
    leaves :: (Applicative f, Traversable g) => (a -> f a) -> Cofree g a -> f (Cofree g a)
    -- a traversal of the values that have nothing below them
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(_traverse_where)(func, (lambda children: not children), w)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leaves)  #123 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def shoots(func: _coconut.typing.Callable[[T.Any], T.Any], w: Cofree[T.Any]) -> T.Any:  #131 (line in Coconut source)
    """
    shoots :: (Applicative f, Traversable g) => (a -> f a) -> Cofree g a -> f (Cofree g a)
    -- a traversal of the values that have something below them
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(_traverse_where)(func, (lambda children: bool(children)), w)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shoots)  #131 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _traverse_where(func: _coconut.typing.Callable[[T.Any], T.Any], pred: _coconut.typing.Callable[[T.List[T.Any]], bool], w: Cofree[T.Any]) -> T.Any:  #139 (line in Coconut source)
    _coconut_where_below_0 = traverse(_coconut_partial(_traverse_where, func, pred), w.tail)  #144 (line in Coconut source)


    if pred(list(toList(w.tail))):  #141 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(Cofree, func(w.head), _coconut_where_below_0)  #141 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda tail: Cofree(w.head, tail), _coconut_where_below_0)  #142 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_traverse_where)  #139 (line in Coconut source)


__all__ = [  #147 (line in Coconut source)
    "Cofree",  #148 (line in Coconut source)
    "unwrap",  #149 (line in Coconut source)
    "section",  #150 (line in Coconut source)
    "coiter",  #151 (line in Coconut source)
    "coiterW",  #152 (line in Coconut source)
    "unfold",  #153 (line in Coconut source)
    "unfoldM",  #154 (line in Coconut source)
    "hoistCofree",  #155 (line in Coconut source)
    "leaves",  #156 (line in Coconut source)
    "shoots"]  #157 (line in Coconut source)
