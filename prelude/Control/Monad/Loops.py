#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb8c8ef4

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from prelude.Control.Monad.Extra import loopM  #35 (line in Coconut source)
from prelude.Control.Monad.Extra import anyM  #35 (line in Coconut source)
from prelude.Control.Monad.Extra import allM  #35 (line in Coconut source)
from prelude.Control.Monad.Extra import andM  #35 (line in Coconut source)
from prelude.Control.Monad.Extra import orM  #35 (line in Coconut source)
from prelude.Control.Monad.Extra import findM  #35 (line in Coconut source)
from prelude.Control.Monad.Extra import _fold_until  #35 (line in Coconut source)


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
        lambda _: (bind)(m,  #81 (line in Coconut source)
            (lambda _: (fmap)(lambda done: Right(()) if done else Left(()), cond))), ())  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilM_)  #76 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def iterateWhile(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any) -> T.Any:  #88 (line in Coconut source)
    """
    iterateWhile :: Monad m => (a -> Bool) -> m a -> m a
    -- runs m until its result doesn't satisfy pred
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(iterateUntil)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), m)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateWhile)  #88 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def iterateUntil(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any) -> T.Any:  #96 (line in Coconut source)
    """
    iterateUntil :: Monad m => (a -> Bool) -> m a -> m a
    -- runs m until its result satisfies pred
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda _: (fmap)(lambda x: Right(x) if pred(x) else Left(()), m), ())  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateUntil)  #96 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def iterateM_(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #104 (line in Coconut source)
    """
    iterateM_ :: Monad m => (a -> m a) -> a -> m b
    -- runs func on its own results forever
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda y: (fmap)(Left, func(y)), x)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateM_)  #104 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def iterateUntilM(pred: _coconut.typing.Callable[[T.Any], bool], func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #112 (line in Coconut source)
    """
    iterateUntilM :: Monad m => (a -> Bool) -> (a -> m a) -> a -> m a
    -- runs func on its own results until one satisfies pred
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda y: pure(Right(y)) if pred(y) else (fmap)(Left, func(y)), x)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateUntilM)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def waitFor(cond: IO[bool]) -> IO[Unit]:  #120 (line in Coconut source)
    """
    waitFor :: IO Bool -> IO ()
    -- checks cond (every millisecond) until it gives True
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(untilM_)(threadDelay(1000), cond)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitFor)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def whileJust(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #128 (line in Coconut source)
    """
    whileJust :: Monad m => m (Maybe a) -> (a -> m b) -> m [b]
    -- runs func on what m gives, until it's Nothing
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(lambda: (bind)(m, _coconut_lambda_partial(maybe, pure(nothing), lambda x: (fmap)(Just, func(x)))))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileJust)  #128 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def whileJust_(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #136 (line in Coconut source)
    """
    whileJust_ :: Monad m => m (Maybe a) -> (a -> m b) -> m ()
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(  #140 (line in Coconut source)
        lambda _: (bind)(m, _coconut_lambda_partial(maybe, pure(Right(())), lambda x: (fmap)(const(Left(())), func(x)))), ())  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileJust_)  #136 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def untilJust(m: T.Any) -> T.Any:  #145 (line in Coconut source)
    """
    untilJust :: Monad m => m (Maybe a) -> m a
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda _: (fmap)(_coconut_partial(maybe, Left(()), Right), m), ())  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilJust)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def unfoldM(m: T.Any) -> T.Any:  #152 (line in Coconut source)
    """
    unfoldM :: Monad m => m (Maybe a) -> m [a]
    -- runs m until it gives Nothing
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(lambda: m)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM)  #152 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def unfoldM_(m: T.Any) -> T.Any:  #160 (line in Coconut source)
    """
    unfoldM_ :: Monad m => m (Maybe a) -> m ()
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(whileJust_)(m, pure)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM_)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def unfoldWhileM(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any) -> T.Any:  #167 (line in Coconut source)
    """
    unfoldWhileM :: Monad m => (a -> Bool) -> m a -> m [a]
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(lambda: (fmap)(lambda x: Just(x) if pred(x) else nothing, m))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldWhileM)  #167 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def unfoldrM(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #174 (line in Coconut source)
    """
    unfoldrM :: Monad m => (a -> m (Maybe (b, a))) -> a -> m [b]
    """  #177 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #178 (line in Coconut source)
    def _coconut_where_step_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #178 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut.unmatched  #179 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut.unmatched  #179 (line in Coconut source)
            seed = _coconut.unmatched  #179 (line in Coconut source)
            acc = _coconut.unmatched  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #179 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((seed, acc))', _coconut_match_args, _coconut_match_kwargs)  #179 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #179 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((seed, acc))', _coconut_match_args, _coconut_match_kwargs)  #179 (line in Coconut source)
        _coconut_match_set_name_seed = _coconut_match_temp_0[0]  #179 (line in Coconut source)
        _coconut_match_set_name_acc = _coconut_match_temp_0[1]  #179 (line in Coconut source)
        if _coconut_match_kwargs:  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((seed, acc))', _coconut_match_args, _coconut_match_kwargs)  #179 (line in Coconut source)
        seed = _coconut_match_set_name_seed  #179 (line in Coconut source)
        acc = _coconut_match_set_name_acc  #179 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #179 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((seed, acc))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #179 (line in Coconut source)

        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Left((new, _push(acc, y)))) for [y, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #180 (line in Coconut source)
        else:  #179 (line in Coconut source)
            @_coconut_tco  #179 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #179 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)
                if TYPE_CHECKING:  #179 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #179 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut.unmatched  #179 (line in Coconut source)
                    y = _coconut.unmatched  #180 (line in Coconut source)
                    new = _coconut.unmatched  #180 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #179 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, new))', _coconut_match_args, _coconut_match_kwargs)  #179 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #179 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #179 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, new))', _coconut_match_args, _coconut_match_kwargs)  #179 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1[0]  #179 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_1[1]  #179 (line in Coconut source)
                if _coconut_match_kwargs:  #179 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, new))', _coconut_match_args, _coconut_match_kwargs)  #179 (line in Coconut source)
                y = _coconut_match_set_name_y  #179 (line in Coconut source)
                new = _coconut_match_set_name_new  #179 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #179 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, new))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #179 (line in Coconut source)
                return _coconut_tail_call_of(Left)((new, _push(acc, y)))  #180 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(  #179 (line in Coconut source)
            _coconut_lambda_partial(maybe, Right(_pushed(acc)), (((lambda _coconut_lambda_arg_0: ([(Left((new, _push(acc, y)))) for [y, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))),  #180 (line in Coconut source)
            func(seed))  #179 (line in Coconut source)


    if TYPE_CHECKING:  #179 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_1)  # type: ignore  #179 (line in Coconut source)
        def _coconut_where_step_1(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #179 (line in Coconut source)


    return _coconut_tail_call_of(loopM)(_coconut_where_step_1, (x, ()))  #178 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrM)  #174 (line in Coconut source)


def concatM(funcs: _coconut.typing.Iterable[(_coconut.typing.Callable[[T.Any], T.Any])]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #184 (line in Coconut source)
    """
    concatM :: Monad m => [a -> m a] -> a -> m a
    """  #187 (line in Coconut source)
    return reduce(kleisli, funcs, pure)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatM)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def anyPM(preds: _coconut.typing.Iterable[(_coconut.typing.Callable[[T.Any], T.Any])], x: T.Any) -> T.Any:  #191 (line in Coconut source)
    """
    anyPM :: Monad m => [a -> m Bool] -> a -> m Bool
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(anyM)(lambda pred: pred(x), preds)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyPM)  #191 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def allPM(preds: _coconut.typing.Iterable[(_coconut.typing.Callable[[T.Any], T.Any])], x: T.Any) -> T.Any:  #198 (line in Coconut source)
    """
    allPM :: Monad m => [a -> m Bool] -> a -> m Bool
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(allM)(lambda pred: pred(x), preds)  #202 (line in Coconut source)


#: firstM :: Monad m => (a -> m Bool) -> [a] -> m (Maybe a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(allPM)  #198 (line in Coconut source)


firstM = findM  #206 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def takeWhileM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #209 (line in Coconut source)
    """
    takeWhileM :: Monad m => (a -> m Bool) -> [a] -> m [a]
    """  #212 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def _coconut_where_step_2(acc, x):  #213 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #214 (line in Coconut source)
            lambda ok: Left(_push(acc, x)) if ok else Right(_pushed(acc)),  #215 (line in Coconut source)
            pred(x))  #214 (line in Coconut source)



    return _coconut_tail_call_of(_fold_until)(_coconut_where_step_2, _coconut_base_compose(_pushed, (pure, 0, False)), (), xs)  #213 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileM)  #209 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def dropWhileM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #219 (line in Coconut source)
    """
    dropWhileM :: Monad m => (a -> m Bool) -> [a] -> m [a]
    """  #222 (line in Coconut source)
    _coconut_where_items_0 = list(xs)  #229 (line in Coconut source)


    return _coconut_tail_call_of(_fold_until)(  #223 (line in Coconut source)
        lambda i, x: (fmap)(lambda ok: Left(i + 1) if ok else Right(_coconut_where_items_0[i:]), pred(x)),  #224 (line in Coconut source)
        lambda _: pure([]),  #225 (line in Coconut source)
        0, _coconut_where_items_0)  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileM)  #219 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def trimM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #232 (line in Coconut source)
    """
    trimM :: Monad m => (a -> m Bool) -> [a] -> m [a]
    -- drops elements that satisfy pred from both ends
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), (bind)(dropWhileM(pred, xs), (lambda ys: dropWhileM(pred, ys[::-1]))))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trimM)  #232 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def _best_on(  #240 (line in Coconut source)
    better: T.Any,  #241 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #242 (line in Coconut source)
    cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #243 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #244 (line in Coconut source)
    ) -> T.Any:  #245 (line in Coconut source)
    # the accumulator is the best key so far with a stack of the elements that have it
    @_coconut_tco  #247 (line in Coconut source)
    def step(acc: T.Any, x: T.Any) -> T.Any:  #247 (line in Coconut source)
        return _coconut_tail_call_of((bind))(func(x), (lambda key: (  #247 (line in Coconut source)
            pure(Left((key, (x, ())))) if acc is None  #248 (line in Coconut source)
            else (fmap)(lambda order: Left(  #249 (line in Coconut source)
                acc  #250 (line in Coconut source)
                if order not in (eq, better)  #251 (line in Coconut source)
                else (key, (x, ()))  #252 (line in Coconut source)
                if order == better  #253 (line in Coconut source)
                else (acc[0], _push(acc[1], x))),  #254 (line in Coconut source)
            cmp(acc[0], key)))))  #249 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T})  #247 (line in Coconut source)


    return _coconut_tail_call_of(_fold_until)(  #258 (line in Coconut source)
        step, lambda acc: pure([] if acc is None else _pushed(acc[1])), None, xs)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_on)  #240 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def minimaOnByM(  #263 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #264 (line in Coconut source)
    cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #265 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #266 (line in Coconut source)
    ) -> T.Any:  #267 (line in Coconut source)
    """
    minimaOnByM :: Monad m => (a -> m b) -> (b -> b -> m Ordering) -> [a] -> m [a]
    -- every one of the smallest elements, by an action's result
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(_best_on)(gt, func, cmp, xs)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimaOnByM)  #263 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def minimaByM(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #275 (line in Coconut source)
    """
    minimaByM :: Monad m => (a -> a -> m Ordering) -> [a] -> m [a]
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(minimaOnByM)(pure, cmp, xs)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimaByM)  #275 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def minimaOnM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #282 (line in Coconut source)
    """
    minimaOnM :: (Monad m, Ord b) => (a -> m b) -> [a] -> m [a]
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(minimaOnByM)(func, _coconut_base_compose(compare, (pure, 0, False)), xs)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimaOnM)  #282 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def maximaOnByM(  #289 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #290 (line in Coconut source)
    cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #291 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #292 (line in Coconut source)
    ) -> T.Any:  #293 (line in Coconut source)
    """
    maximaOnByM :: Monad m => (a -> m b) -> (b -> b -> m Ordering) -> [a] -> m [a]
    -- every one of the largest elements, by an action's result
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(_best_on)(lt, func, cmp, xs)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximaOnByM)  #289 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def maximaByM(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #301 (line in Coconut source)
    """
    maximaByM :: Monad m => (a -> a -> m Ordering) -> [a] -> m [a]
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(maximaOnByM)(pure, cmp, xs)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximaByM)  #301 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def maximaOnM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #308 (line in Coconut source)
    """
    maximaOnM :: (Monad m, Ord b) => (a -> m b) -> [a] -> m [a]
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(maximaOnByM)(func, _coconut_base_compose(compare, (pure, 0, False)), xs)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximaOnM)  #308 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def minimumOnByM(  #315 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #316 (line in Coconut source)
    cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #317 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #318 (line in Coconut source)
    ) -> T.Any:  #319 (line in Coconut source)
    """
    minimumOnByM :: Monad m => (a -> m b) -> (b -> b -> m Ordering) -> [a] -> m (Maybe a)
    -- the first one, as in Haskell
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda xs: Just(xs[0]) if xs else nothing, minimaOnByM(func, cmp, xs))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOnByM)  #315 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def minimumByM(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #327 (line in Coconut source)
    """
    minimumByM :: Monad m => (a -> a -> m Ordering) -> [a] -> m (Maybe a)
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(minimumOnByM)(pure, cmp, xs)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumByM)  #327 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def minimumOnM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #334 (line in Coconut source)
    """
    minimumOnM :: (Monad m, Ord b) => (a -> m b) -> [a] -> m (Maybe a)
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(minimumOnByM)(func, _coconut_base_compose(compare, (pure, 0, False)), xs)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOnM)  #334 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def maximumOnByM(  #341 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #342 (line in Coconut source)
    cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #343 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #344 (line in Coconut source)
    ) -> T.Any:  #345 (line in Coconut source)
    """
    maximumOnByM :: Monad m => (a -> m b) -> (b -> b -> m Ordering) -> [a] -> m (Maybe a)
    -- the first one, as in Haskell
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda xs: Just(xs[0]) if xs else nothing, maximaOnByM(func, cmp, xs))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOnByM)  #341 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def maximumByM(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #353 (line in Coconut source)
    """
    maximumByM :: Monad m => (a -> a -> m Ordering) -> [a] -> m (Maybe a)
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(maximumOnByM)(pure, cmp, xs)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumByM)  #353 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def maximumOnM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #360 (line in Coconut source)
    """
    maximumOnM :: (Monad m, Ord b) => (a -> m b) -> [a] -> m (Maybe a)
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(maximumOnByM)(func, _coconut_base_compose(compare, (pure, 0, False)), xs)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOnM)  #360 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def forkMapM(  #367 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], IO[T.Any]],  #368 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #369 (line in Coconut source)
    ) -> IO[T.List[Either[T.Any, T.Any]]]:  #370 (line in Coconut source)
    """
    forkMapM :: (a -> IO b) -> [a] -> IO [Either SomeException b]
    -- runs func on every element at once, in threads
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(mapConcurrently)(_coconut_base_compose(func, (try_, 0, False)), list(xs))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkMapM)  #367 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def forkMapM_(func: _coconut.typing.Callable[[T.Any], IO[T.Any]], xs: _coconut.typing.Iterable[T.Any]) -> IO[T.List[Maybe[T.Any]]]:  #378 (line in Coconut source)
    """
    forkMapM_ :: (a -> IO b) -> [a] -> IO [Maybe SomeException]
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_base_compose(_coconut_builtin_partial(map, _coconut_partial(either, Just, const(nothing))), (list, 0, False)), forkMapM(func, xs))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkMapM_)  #378 (line in Coconut source)


__all__ = [  #385 (line in Coconut source)
    "andM",  #386 (line in Coconut source)
    "orM",  #387 (line in Coconut source)
    "anyM",  #388 (line in Coconut source)
    "allM",  #389 (line in Coconut source)
    "whileM",  #390 (line in Coconut source)
    "whileM_",  #391 (line in Coconut source)
    "untilM",  #392 (line in Coconut source)
    "untilM_",  #393 (line in Coconut source)
    "iterateWhile",  #394 (line in Coconut source)
    "iterateUntil",  #395 (line in Coconut source)
    "iterateM_",  #396 (line in Coconut source)
    "iterateUntilM",  #397 (line in Coconut source)
    "waitFor",  #398 (line in Coconut source)
    "whileJust",  #399 (line in Coconut source)
    "whileJust_",  #400 (line in Coconut source)
    "untilJust",  #401 (line in Coconut source)
    "unfoldM",  #402 (line in Coconut source)
    "unfoldM_",  #403 (line in Coconut source)
    "unfoldWhileM",  #404 (line in Coconut source)
    "unfoldrM",  #405 (line in Coconut source)
    "concatM",  #406 (line in Coconut source)
    "anyPM",  #407 (line in Coconut source)
    "allPM",  #408 (line in Coconut source)
    "firstM",  #409 (line in Coconut source)
    "takeWhileM",  #410 (line in Coconut source)
    "dropWhileM",  #411 (line in Coconut source)
    "trimM",  #412 (line in Coconut source)
    "minimaOnByM",  #413 (line in Coconut source)
    "minimaByM",  #414 (line in Coconut source)
    "minimaOnM",  #415 (line in Coconut source)
    "maximaOnByM",  #416 (line in Coconut source)
    "maximaByM",  #417 (line in Coconut source)
    "maximaOnM",  #418 (line in Coconut source)
    "minimumOnByM",  #419 (line in Coconut source)
    "minimumByM",  #420 (line in Coconut source)
    "minimumOnM",  #421 (line in Coconut source)
    "maximumOnByM",  #422 (line in Coconut source)
    "maximumByM",  #423 (line in Coconut source)
    "maximumOnM",  #424 (line in Coconut source)
    "forkMapM",  #425 (line in Coconut source)
    "forkMapM_"]  #426 (line in Coconut source)
