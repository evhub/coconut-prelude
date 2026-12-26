#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4a7f1ee6

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Monad/Loops.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Loops (the monad-loops package): loops as functions.

    whileJust(pop, handle)          # run handle on what pop gives, until it's Nothing
    iterateUntilM((.>100), step, 1)

Haskell's versions with a prime, which collect results in any MonadPlus, are
left out. whileM and whileJust here collect the results, unlike the ones
with the same names in Control.Monad.Extra.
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

from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import kleisli  #14 (line in Coconut source)
from prelude.base.foldable import _push  #15 (line in Coconut source)
from prelude.base.foldable import _pushed  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.base.types import either  #17 (line in Coconut source)
from prelude.base.types import maybe  #17 (line in Coconut source)
from prelude.base.types import compare  #17 (line in Coconut source)
from prelude.base.types import lt  #17 (line in Coconut source)
from prelude.base.types import eq  #17 (line in Coconut source)
from prelude.base.types import gt  #17 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #32 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently  #33 (line in Coconut source)
from prelude.Control.Exception import try_  #34 (line in Coconut source)
from prelude.Control.Monad.Extra import loopM  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Monad.Extra import anyM  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Monad.Extra import allM  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Monad.Extra import andM  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Monad.Extra import orM  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Monad.Extra import findM  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Control.Monad.Extra import _fold_until  # NOQA (re-exported)  #35 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def _collect(step: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #38 (line in Coconut source)
    """Runs step for as long as it gives a Just, and collects the results."""  #39 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(  #40 (line in Coconut source)
        lambda acc: (fmap)(_coconut_lambda_partial(maybe, Right(_pushed(acc)), lambda x: Left(_push(acc, x))), step()), ())  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #38 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def whileM(cond: T.Any, m: T.Any) -> T.Any:  #45 (line in Coconut source)
    """
    whileM :: Monad m => m Bool -> m a -> m [a]
    -- runs m for as long as cond gives True
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(lambda: (bind)(cond, (lambda ok: (fmap)(Just, m) if ok else pure(nothing))))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileM)  #45 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def whileM_(cond: T.Any, m: T.Any) -> T.Any:  #53 (line in Coconut source)
    """
    whileM_ :: Monad m => m Bool -> m a -> m ()
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(  #57 (line in Coconut source)
        lambda _: (bind)(cond, (lambda ok: (fmap)(const(Left(())), m) if ok else pure(Right(())))), ())  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileM_)  #53 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def untilM(m: T.Any, cond: T.Any) -> T.Any:  #63 (line in Coconut source)
    """
    untilM :: Monad m => m a -> m Bool -> m [a]
    -- runs m, and then again for as long as cond gives False
    """  #67 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def _coconut_where_step_0(acc):  #68 (line in Coconut source)
        return _coconut_tail_call_of((bind))(m,  #69 (line in Coconut source)
            (lambda x: (fmap)(  #70 (line in Coconut source)
                lambda done: Right(_pushed(_push(acc, x))) if done else Left(_push(acc, x)), cond)))  #71 (line in Coconut source)



    return _coconut_tail_call_of(loopM)(_coconut_where_step_0, ())  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilM)  #63 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def untilM_(m: T.Any, cond: T.Any) -> T.Any:  #76 (line in Coconut source)
    """
    untilM_ :: Monad m => m a -> m Bool -> m ()
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(  #80 (line in Coconut source)
        lambda _: (bind)(m, (lambda _: (fmap)(lambda done: Right(()) if done else Left(()), cond))), ())  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilM_)  #76 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def iterateWhile(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any) -> T.Any:  #85 (line in Coconut source)
    """
    iterateWhile :: Monad m => (a -> Bool) -> m a -> m a
    -- runs m until its result doesn't satisfy pred
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(iterateUntil)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), m)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateWhile)  #85 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def iterateUntil(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any) -> T.Any:  #93 (line in Coconut source)
    """
    iterateUntil :: Monad m => (a -> Bool) -> m a -> m a
    -- runs m until its result satisfies pred
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda _: (fmap)(lambda x: Right(x) if pred(x) else Left(()), m), ())  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateUntil)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def iterateM_(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #101 (line in Coconut source)
    """
    iterateM_ :: Monad m => (a -> m a) -> a -> m b
    -- runs func on its own results forever
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda y: (fmap)(Left, func(y)), x)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateM_)  #101 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def iterateUntilM(pred: _coconut.typing.Callable[[T.Any], bool], func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #109 (line in Coconut source)
    """
    iterateUntilM :: Monad m => (a -> Bool) -> (a -> m a) -> a -> m a
    -- runs func on its own results until one satisfies pred
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda y: pure(Right(y)) if pred(y) else (fmap)(Left, func(y)), x)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateUntilM)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def waitFor(cond: IO[bool]) -> IO[Unit]:  #117 (line in Coconut source)
    """
    waitFor :: IO Bool -> IO ()
    -- checks cond (every millisecond) until it gives True
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(untilM_)(threadDelay(1000), cond)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitFor)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def whileJust(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #125 (line in Coconut source)
    """
    whileJust :: Monad m => m (Maybe a) -> (a -> m b) -> m [b]
    -- runs func on what m gives, until it's Nothing
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(lambda: (bind)(m, _coconut_lambda_partial(maybe, pure(nothing), lambda x: (fmap)(Just, func(x)))))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileJust)  #125 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def whileJust_(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #133 (line in Coconut source)
    """
    whileJust_ :: Monad m => m (Maybe a) -> (a -> m b) -> m ()
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(  #137 (line in Coconut source)
        lambda _: (bind)(m, _coconut_lambda_partial(maybe, pure(Right(())), lambda x: (fmap)(const(Left(())), func(x)))), ())  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileJust_)  #133 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def untilJust(m: T.Any) -> T.Any:  #142 (line in Coconut source)
    """
    untilJust :: Monad m => m (Maybe a) -> m a
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda _: (fmap)(_coconut_partial(maybe, Left(()), Right), m), ())  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilJust)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def unfoldM(m: T.Any) -> T.Any:  #149 (line in Coconut source)
    """
    unfoldM :: Monad m => m (Maybe a) -> m [a]
    -- runs m until it gives Nothing
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(lambda: m)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def unfoldM_(m: T.Any) -> T.Any:  #157 (line in Coconut source)
    """
    unfoldM_ :: Monad m => m (Maybe a) -> m ()
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(whileJust_)(m, pure)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM_)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def unfoldWhileM(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any) -> T.Any:  #164 (line in Coconut source)
    """
    unfoldWhileM :: Monad m => (a -> Bool) -> m a -> m [a]
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(lambda: (fmap)(lambda x: Just(x) if pred(x) else nothing, m))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldWhileM)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def unfoldrM(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #171 (line in Coconut source)
    """
    unfoldrM :: Monad m => (a -> m (Maybe (b, a))) -> a -> m [b]
    """  #174 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #175 (line in Coconut source)
    def _coconut_where_step_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #175 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut_sentinel  #176 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #176 (line in Coconut source)
            seed = _coconut_sentinel  #176 (line in Coconut source)
            acc = _coconut_sentinel  #176 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #176 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((seed, acc))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #176 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #176 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((seed, acc))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
        _coconut_match_set_name_seed = _coconut_match_temp_0[0]  #176 (line in Coconut source)
        _coconut_match_set_name_acc = _coconut_match_temp_0[1]  #176 (line in Coconut source)
        if _coconut_match_kwargs:  #176 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((seed, acc))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
        seed = _coconut_match_set_name_seed  #176 (line in Coconut source)
        acc = _coconut_match_set_name_acc  #176 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #176 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((seed, acc))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)

        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Left((new, _push(acc, y)))) for [y, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #177 (line in Coconut source)
        else:  #176 (line in Coconut source)
            @_coconut_tco  #176 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #176 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #176 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_sentinel  #176 (line in Coconut source)
                    y = _coconut_sentinel  #176 (line in Coconut source)
                    new = _coconut_sentinel  #176 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, new))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #176 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, new))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1[0]  #176 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_1[1]  #176 (line in Coconut source)
                if _coconut_match_kwargs:  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, new))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                y = _coconut_match_set_name_y  #176 (line in Coconut source)
                new = _coconut_match_set_name_new  #176 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #176 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, new))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)
                return _coconut_tail_call_of(Left)((new, _push(acc, y)))  #177 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(  #176 (line in Coconut source)
            _coconut_lambda_partial(maybe, Right(_pushed(acc)), (((lambda _coconut_lambda_arg_0: ([(Left((new, _push(acc, y)))) for [y, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))),  #177 (line in Coconut source)
            func(seed))  #176 (line in Coconut source)


    if TYPE_CHECKING:  #176 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_1)  # type: ignore  #176 (line in Coconut source)
        def _coconut_where_step_1(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #176 (line in Coconut source)


    return _coconut_tail_call_of(loopM)(_coconut_where_step_1, (x, ()))  #175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrM)  #171 (line in Coconut source)


def concatM(funcs: _coconut.typing.Iterable[(_coconut.typing.Callable[[T.Any], T.Any])]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #181 (line in Coconut source)
    """
    concatM :: Monad m => [a -> m a] -> a -> m a
    """  #184 (line in Coconut source)
    return reduce(kleisli, funcs, pure)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatM)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def anyPM(preds: _coconut.typing.Iterable[(_coconut.typing.Callable[[T.Any], T.Any])], x: T.Any) -> T.Any:  #188 (line in Coconut source)
    """
    anyPM :: Monad m => [a -> m Bool] -> a -> m Bool
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(anyM)(lambda pred: pred(x), preds)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyPM)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def allPM(preds: _coconut.typing.Iterable[(_coconut.typing.Callable[[T.Any], T.Any])], x: T.Any) -> T.Any:  #195 (line in Coconut source)
    """
    allPM :: Monad m => [a -> m Bool] -> a -> m Bool
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(allM)(lambda pred: pred(x), preds)  #199 (line in Coconut source)


#: firstM :: Monad m => (a -> m Bool) -> [a] -> m (Maybe a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(allPM)  #195 (line in Coconut source)


firstM = findM  #203 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def takeWhileM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #206 (line in Coconut source)
    """
    takeWhileM :: Monad m => (a -> m Bool) -> [a] -> m [a]
    """  #209 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def _coconut_where_step_2(acc, x):  #210 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #211 (line in Coconut source)
            lambda ok: Left(_push(acc, x)) if ok else Right(_pushed(acc)),  #212 (line in Coconut source)
            pred(x))  #211 (line in Coconut source)



    return _coconut_tail_call_of(_fold_until)(_coconut_where_step_2, _coconut_base_compose(_pushed, (pure, 0, False)), (), xs)  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileM)  #206 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def dropWhileM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #216 (line in Coconut source)
    """
    dropWhileM :: Monad m => (a -> m Bool) -> [a] -> m [a]
    """  #219 (line in Coconut source)
    _coconut_where_items_0 = list(xs)  #226 (line in Coconut source)


    return _coconut_tail_call_of(_fold_until)(  #220 (line in Coconut source)
        lambda i, x: (fmap)(lambda ok: Left(i + 1) if ok else Right(_coconut_where_items_0[i:]), pred(x)),  #221 (line in Coconut source)
        lambda _: pure([]),  #222 (line in Coconut source)
        0, _coconut_where_items_0)  #223 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileM)  #216 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def trimM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #229 (line in Coconut source)
    """
    trimM :: Monad m => (a -> m Bool) -> [a] -> m [a]
    -- drops elements that satisfy pred from both ends
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), (bind)(dropWhileM(pred, xs), (lambda ys: dropWhileM(pred, ys[::-1]))))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trimM)  #229 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def _best_on(  #237 (line in Coconut source)
    better: T.Any,  #238 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #239 (line in Coconut source)
    cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #240 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #241 (line in Coconut source)
    ) -> T.Any:  #242 (line in Coconut source)
    # the accumulator is the best key so far with a stack of the elements that have it
    @_coconut_tco  #244 (line in Coconut source)
    def step(acc: T.Any, x: T.Any) -> T.Any:  #244 (line in Coconut source)
        return _coconut_tail_call_of((bind))(func(x), (lambda key: (  #244 (line in Coconut source)
            pure(Left((key, (x, ())))) if acc is None  #245 (line in Coconut source)
            else (fmap)(lambda order: Left(  #246 (line in Coconut source)
                acc  #247 (line in Coconut source)
                if order not in (eq, better)  #248 (line in Coconut source)
                else (key, (x, ()))  #249 (line in Coconut source)
                if order == better  #250 (line in Coconut source)
                else (acc[0], _push(acc[1], x))),  #251 (line in Coconut source)
            cmp(acc[0], key)))))  #246 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T})  #244 (line in Coconut source)


    return _coconut_tail_call_of(_fold_until)(  #255 (line in Coconut source)
        step, lambda acc: pure([] if acc is None else _pushed(acc[1])), None, xs)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_on)  #237 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def minimaOnByM(  #260 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #261 (line in Coconut source)
    cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #262 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #263 (line in Coconut source)
    ) -> T.Any:  #264 (line in Coconut source)
    """
    minimaOnByM :: Monad m => (a -> m b) -> (b -> b -> m Ordering) -> [a] -> m [a]
    -- every one of the smallest elements, by an action's result
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(_best_on)(gt, func, cmp, xs)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimaOnByM)  #260 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def minimaByM(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #272 (line in Coconut source)
    """
    minimaByM :: Monad m => (a -> a -> m Ordering) -> [a] -> m [a]
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(minimaOnByM)(pure, cmp, xs)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimaByM)  #272 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def minimaOnM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #279 (line in Coconut source)
    """
    minimaOnM :: (Monad m, Ord b) => (a -> m b) -> [a] -> m [a]
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(minimaOnByM)(func, _coconut_base_compose(compare, (pure, 0, False)), xs)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimaOnM)  #279 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def maximaOnByM(  #286 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #287 (line in Coconut source)
    cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #288 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #289 (line in Coconut source)
    ) -> T.Any:  #290 (line in Coconut source)
    """
    maximaOnByM :: Monad m => (a -> m b) -> (b -> b -> m Ordering) -> [a] -> m [a]
    -- every one of the largest elements, by an action's result
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(_best_on)(lt, func, cmp, xs)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximaOnByM)  #286 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def maximaByM(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #298 (line in Coconut source)
    """
    maximaByM :: Monad m => (a -> a -> m Ordering) -> [a] -> m [a]
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(maximaOnByM)(pure, cmp, xs)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximaByM)  #298 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def maximaOnM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #305 (line in Coconut source)
    """
    maximaOnM :: (Monad m, Ord b) => (a -> m b) -> [a] -> m [a]
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(maximaOnByM)(func, _coconut_base_compose(compare, (pure, 0, False)), xs)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximaOnM)  #305 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def minimumOnByM(  #312 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #313 (line in Coconut source)
    cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #314 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #315 (line in Coconut source)
    ) -> T.Any:  #316 (line in Coconut source)
    """
    minimumOnByM :: Monad m => (a -> m b) -> (b -> b -> m Ordering) -> [a] -> m (Maybe a)
    -- the first one, as in Haskell
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda xs: Just(xs[0]) if xs else nothing, minimaOnByM(func, cmp, xs))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOnByM)  #312 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def minimumByM(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #324 (line in Coconut source)
    """
    minimumByM :: Monad m => (a -> a -> m Ordering) -> [a] -> m (Maybe a)
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(minimumOnByM)(pure, cmp, xs)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumByM)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def minimumOnM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #331 (line in Coconut source)
    """
    minimumOnM :: (Monad m, Ord b) => (a -> m b) -> [a] -> m (Maybe a)
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(minimumOnByM)(func, _coconut_base_compose(compare, (pure, 0, False)), xs)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOnM)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def maximumOnByM(  #338 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #339 (line in Coconut source)
    cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #340 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #341 (line in Coconut source)
    ) -> T.Any:  #342 (line in Coconut source)
    """
    maximumOnByM :: Monad m => (a -> m b) -> (b -> b -> m Ordering) -> [a] -> m (Maybe a)
    -- the first one, as in Haskell
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda xs: Just(xs[0]) if xs else nothing, maximaOnByM(func, cmp, xs))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOnByM)  #338 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def maximumByM(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #350 (line in Coconut source)
    """
    maximumByM :: Monad m => (a -> a -> m Ordering) -> [a] -> m (Maybe a)
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(maximumOnByM)(pure, cmp, xs)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumByM)  #350 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def maximumOnM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #357 (line in Coconut source)
    """
    maximumOnM :: (Monad m, Ord b) => (a -> m b) -> [a] -> m (Maybe a)
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(maximumOnByM)(func, _coconut_base_compose(compare, (pure, 0, False)), xs)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOnM)  #357 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def forkMapM(  #364 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], IO[T.Any]],  #365 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #366 (line in Coconut source)
    ) -> IO[T.List[Either[T.Any, T.Any]]]:  #367 (line in Coconut source)
    """
    forkMapM :: (a -> IO b) -> [a] -> IO [Either SomeException b]
    -- runs func on every element at once, in threads
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(mapConcurrently)(_coconut_base_compose(func, (try_, 0, False)), list(xs))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkMapM)  #364 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def forkMapM_(func: _coconut.typing.Callable[[T.Any], IO[T.Any]], xs: _coconut.typing.Iterable[T.Any]) -> IO[T.List[Maybe[T.Any]]]:  #375 (line in Coconut source)
    """
    forkMapM_ :: (a -> IO b) -> [a] -> IO [Maybe SomeException]
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_base_compose(_coconut_builtin_partial(map, _coconut_partial(either, Just, const(nothing))), (list, 0, False)), forkMapM(func, xs))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkMapM_)  #375 (line in Coconut source)


__all__ = [  #382 (line in Coconut source)
    "andM",  #383 (line in Coconut source)
    "orM",  #384 (line in Coconut source)
    "anyM",  #385 (line in Coconut source)
    "allM",  #386 (line in Coconut source)
    "whileM",  #387 (line in Coconut source)
    "whileM_",  #388 (line in Coconut source)
    "untilM",  #389 (line in Coconut source)
    "untilM_",  #390 (line in Coconut source)
    "iterateWhile",  #391 (line in Coconut source)
    "iterateUntil",  #392 (line in Coconut source)
    "iterateM_",  #393 (line in Coconut source)
    "iterateUntilM",  #394 (line in Coconut source)
    "waitFor",  #395 (line in Coconut source)
    "whileJust",  #396 (line in Coconut source)
    "whileJust_",  #397 (line in Coconut source)
    "untilJust",  #398 (line in Coconut source)
    "unfoldM",  #399 (line in Coconut source)
    "unfoldM_",  #400 (line in Coconut source)
    "unfoldWhileM",  #401 (line in Coconut source)
    "unfoldrM",  #402 (line in Coconut source)
    "concatM",  #403 (line in Coconut source)
    "anyPM",  #404 (line in Coconut source)
    "allPM",  #405 (line in Coconut source)
    "firstM",  #406 (line in Coconut source)
    "takeWhileM",  #407 (line in Coconut source)
    "dropWhileM",  #408 (line in Coconut source)
    "trimM",  #409 (line in Coconut source)
    "minimaOnByM",  #410 (line in Coconut source)
    "minimaByM",  #411 (line in Coconut source)
    "minimaOnM",  #412 (line in Coconut source)
    "maximaOnByM",  #413 (line in Coconut source)
    "maximaByM",  #414 (line in Coconut source)
    "maximaOnM",  #415 (line in Coconut source)
    "minimumOnByM",  #416 (line in Coconut source)
    "minimumByM",  #417 (line in Coconut source)
    "minimumOnM",  #418 (line in Coconut source)
    "maximumOnByM",  #419 (line in Coconut source)
    "maximumByM",  #420 (line in Coconut source)
    "maximumOnM",  #421 (line in Coconut source)
    "forkMapM",  #422 (line in Coconut source)
    "forkMapM_"]  #423 (line in Coconut source)
