#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8ba472e4

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../../prelude-source/Control/Concurrent/Async.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.Async (from the async package): running IO actions
concurrently and waiting for their results.

Everything here is built on Coconut's thread_map, which runs a function
over an iterable in a thread pool. Results come back in order, and an
exception in any action is re-raised when its result is collected, as in
Haskell. One difference: Python threads can't be cancelled, so the loser
of race keeps running in the background (its result is discarded).
Coconut has no way to start an action without waiting for it, so async
and wait aren't provided; use forkIO with an MVar instead.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #15 (line in Coconut source)

from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.classes import rebuild  #18 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.foldable import toList  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.io import unIO  #20 (line in Coconut source)
from prelude.base.newtype import Wrapper  #21 (line in Coconut source)


def _run_all(actions: _coconut.typing.Iterable[T.Any]) -> T.Tuple[T.Any, ...]:  #24 (line in Coconut source)
    return (tuple)(thread_map(unIO, actions))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_all)  #24 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def _map_concurrently(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #28 (line in Coconut source)
    if (isinstance)(xs, _Mapping):  #29 (line in Coconut source)
        return _coconut_tail_call(_coconut_frozendict, {k: v for k, v in zip(xs.keys(), _run_all((map)(func, xs.values())))})  #30 (line in Coconut source)
    results = _run_all((map)(func, toList(xs)))  #31 (line in Coconut source)
    if (hasattr)(xs, "__traverse__"):  #32 (line in Coconut source)
# rebuild a general Traversable by traversing it with a supply of results
        from prelude.Control.Monad.State import evalState  #34 (line in Coconut source)
        from prelude.Control.Monad.State import state  #34 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _ = _coconut.typing.cast(_coconut.typing.Any, None)  #35 (line in Coconut source)
            else:  #35 (line in Coconut source)
                try: _ = _coconut_lambda_locals_0['_'] if '_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #35 (line in Coconut source)
                except _coconut.NameError: pass  #35 (line in Coconut source)
            @_coconut_mark_as_match  #35 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)
                _coconut_match_check_0 = False  #35 (line in Coconut source)
                _coconut_match_temp_0 = False  #35 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #35 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #35 (line in Coconut source)
                if TYPE_CHECKING:  #35 (line in Coconut source)
                    r = _coconut_sentinel  #35 (line in Coconut source)
                    rs = _coconut_sentinel  #35 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #35 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #35 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #35 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable):  #35 (line in Coconut source)
                        _coconut_match_temp_0 = not (_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #35 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut.list(_coconut_match_args[0])  #35 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_1) >= 1:  #35 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_1[0]  #35 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[1:]  #35 (line in Coconut source)
                            _coconut_match_set_name_rs = _coconut_match_temp_2  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    if _coconut_match_set_name_r is not _coconut_sentinel:  #35 (line in Coconut source)
                        r = _coconut_match_set_name_r  #35 (line in Coconut source)
                    if _coconut_match_set_name_rs is not _coconut_sentinel:  #35 (line in Coconut source)
                        rs = _coconut_match_set_name_rs  #35 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_0):  #35 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return evalState(xs.__traverse__(_ => state(def ((r, *rs)) => (r, rs))), results)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #35 (line in Coconut source)
                if _coconut_match_check_0 is False:  #35 (line in Coconut source)
                    raise _coconut_FunctionMatchError('return evalState(xs.__traverse__(_ => state(def ((r, *rs)) => (r, rs))), results)', _coconut_match_args)  #35 (line in Coconut source)
                return (r, rs)  #35 (line in Coconut source)

            return _coconut_lambda_0  #35 (line in Coconut source)
        return _coconut_tail_call(evalState, xs.__traverse__(lambda _: state(_coconut_lambda_builder_0(_coconut.locals(), None if TYPE_CHECKING else (lambda: (lambda: _, ))))), results)  #35 (line in Coconut source)
    return _coconut_tail_call(rebuild, xs, results)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_concurrently)  #28 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def mapConcurrently(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> IO:  #39 (line in Coconut source)
    """
    mapConcurrently :: Traversable t => (a -> IO b) -> t a -> IO (t b)
    -- runs func(x) for every x at once, and collects the results in the
    --  shape of xs
    """  #44 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _map_concurrently(func, xs))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConcurrently)  #39 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def mapConcurrently_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> IO:  #48 (line in Coconut source)
    """
    mapConcurrently_ :: Foldable f => (a -> IO b) -> f a -> IO ()
    """  #51 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _run_all((map)(func, toList(xs))) and ())  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConcurrently_)  #48 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def forConcurrently(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #55 (line in Coconut source)
    """
    forConcurrently :: Traversable t => t a -> (a -> IO b) -> IO (t b)
    """  #58 (line in Coconut source)
    return _coconut_tail_call(mapConcurrently, func, xs)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forConcurrently)  #55 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def forConcurrently_(xs: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #62 (line in Coconut source)
    """
    forConcurrently_ :: Foldable f => f a -> (a -> IO b) -> IO ()
    """  #65 (line in Coconut source)
    return _coconut_tail_call(mapConcurrently_, func, xs)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forConcurrently_)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def replicateConcurrently(n: int, action: T.Any) -> IO:  #69 (line in Coconut source)
    """
    replicateConcurrently :: Int -> IO a -> IO [a]
    """  #72 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: (list)(_run_all((action,) * max(n, 0))))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateConcurrently)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def replicateConcurrently_(n: int, action: T.Any) -> IO:  #76 (line in Coconut source)
    """
    replicateConcurrently_ :: Int -> IO a -> IO ()
    """  #79 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _run_all((action,) * max(n, 0)) and ())  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateConcurrently_)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def concurrently(a: T.Any, b: T.Any) -> IO:  #83 (line in Coconut source)
    """
    concurrently :: IO a -> IO b -> IO (a, b)
    """  #86 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _run_all((a, b)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrently)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def concurrently_(a: T.Any, b: T.Any) -> IO:  #90 (line in Coconut source)
    """
    concurrently_ :: IO a -> IO b -> IO ()
    """  #93 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _run_all((a, b)) and ())  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrently_)  #90 (line in Coconut source)


def _race(a: T.Any, b: T.Any) -> T.Any:  #97 (line in Coconut source)
    tagged = (fmap(Left, a), fmap(Right, b))  #98 (line in Coconut source)
    with thread_map.multiple_sequential_calls(max_workers=2):  #99 (line in Coconut source)
        return ((next)((iter)(thread_map(unIO, tagged, ordered=False, stream=True))))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_race)  #97 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def race(a: T.Any, b: T.Any) -> IO:  #107 (line in Coconut source)
    """
    race :: IO a -> IO b -> IO (Either a b)
    -- runs a and b at once, and returns Left(result of a) or
    --  Right(result of b), whichever finishes first (the other keeps
    --  running in the background, since Python can't cancel threads)
    """  #113 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _race(a, b))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race)  #107 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def race_(a: T.Any, b: T.Any) -> IO:  #117 (line in Coconut source)
    """
    race_ :: IO a -> IO b -> IO ()
    """  #120 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _race(a, b) and ())  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race_)  #117 (line in Coconut source)


class Concurrently(_coconut.collections.namedtuple("Concurrently", ('runConcurrently',)), Wrapper):  #124 (line in Coconut source)
    """
    newtype Concurrently a = Concurrently {runConcurrently :: IO a}
    -- an Applicative whose (<*>) runs both sides concurrently, and an
    --  Alternative whose (<|>) races them, so that e.g.
    --  traverse(Concurrently ..> ..., xs) runs everything at once
    """  #130 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('runConcurrently',)  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConcurrently,) = _coconut.data_field_getters(1)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)

    @_coconut_tco  #131 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> Concurrently:  #131 (line in Coconut source)
        return _coconut_tail_call(Concurrently, fmap(func, self.runConcurrently))  #131 (line in Coconut source)


    @staticmethod  #133 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def __pure__(x: T.Any) -> Concurrently:  #134 (line in Coconut source)
        return _coconut_tail_call(Concurrently, IO(lambda: x))  #134 (line in Coconut source)


    @_coconut_tco  #136 (line in Coconut source)
    def __ap__(self, other: Concurrently) -> Concurrently:  #136 (line in Coconut source)
        if TYPE_CHECKING:  #137 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #137 (line in Coconut source)
        else:  #137 (line in Coconut source)
            @_coconut_tco  #137 (line in Coconut source)
            @_coconut_mark_as_match  #137 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
                _coconut_match_check_1 = False  #137 (line in Coconut source)
                _coconut_match_temp_3 = False  #137 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #137 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #137 (line in Coconut source)
                if TYPE_CHECKING:  #137 (line in Coconut source)
                    f = _coconut_sentinel  #137 (line in Coconut source)
                    x = _coconut_sentinel  #137 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #137 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #137 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #137 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #137 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #137 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #137 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)  #137 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_4[0]  #137 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[1]  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_1 = True  #137 (line in Coconut source)
                if _coconut_match_check_1:  #137 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #137 (line in Coconut source)
                        f = _coconut_match_set_name_f  #137 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #137 (line in Coconut source)
                        x = _coconut_match_set_name_x  #137 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_3):  #137 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((f, x)) => f(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #137 (line in Coconut source)
                if _coconut_match_check_1 is False:  #137 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((f, x)) => f(x)))', _coconut_match_args)  #137 (line in Coconut source)
                return _coconut_tail_call(f, x)  #137 (line in Coconut source)

        return _coconut_tail_call(Concurrently, (fmap)(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), concurrently(self.runConcurrently, other.runConcurrently)))  #137 (line in Coconut source)


    @_coconut_tco  #139 (line in Coconut source)
    def __alt__(self, other: Concurrently) -> Concurrently:  #139 (line in Coconut source)
        return _coconut_tail_call(Concurrently, (fmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), race(self.runConcurrently, other.runConcurrently)))  #140 (line in Coconut source)


    @_coconut_tco  #142 (line in Coconut source)
    def __mappend__(self, other: Concurrently) -> Concurrently:  #142 (line in Coconut source)
        from prelude.base.classes import mappend  #143 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(mappend(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #144 (line in Coconut source)
        else:  #144 (line in Coconut source)
            @_coconut_tco  #144 (line in Coconut source)
            @_coconut_mark_as_match  #144 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
                _coconut_match_check_2 = False  #144 (line in Coconut source)
                _coconut_match_temp_5 = False  #144 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #144 (line in Coconut source)
                if TYPE_CHECKING:  #144 (line in Coconut source)
                    x = _coconut_sentinel  #144 (line in Coconut source)
                    y = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #144 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #144 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #144 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #144 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #144 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #144 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)  #144 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #144 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_6[1]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_2 = True  #144 (line in Coconut source)
                if _coconut_match_check_2:  #144 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #144 (line in Coconut source)
                        x = _coconut_match_set_name_x  #144 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #144 (line in Coconut source)
                        y = _coconut_match_set_name_y  #144 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_5):  #144 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((x, y)) => mappend(x, y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
                if _coconut_match_check_2 is False:  #144 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((x, y)) => mappend(x, y)))', _coconut_match_args)  #144 (line in Coconut source)
                return _coconut_tail_call(mappend, x, y)  #144 (line in Coconut source)

        return _coconut_tail_call(Concurrently, (fmap)(((lambda _coconut_lambda_arg_0: ([(mappend(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2), concurrently(self.runConcurrently, other.runConcurrently)))  #144 (line in Coconut source)



runConcurrently = ((lambda _coconut_obj: _coconut_obj.runConcurrently) if TYPE_CHECKING else _coconut.operator.attrgetter("runConcurrently"))  #147 (line in Coconut source)


__all__ = ["mapConcurrently", "mapConcurrently_", "forConcurrently", "forConcurrently_", "replicateConcurrently", "replicateConcurrently_", "concurrently", "concurrently_", "race", "race_", "Concurrently", "runConcurrently"]  #150 (line in Coconut source)
