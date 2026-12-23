#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2d0b577d

# Compiled with Coconut version 3.4.0-post_dev36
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)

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
from prelude.Control.Concurrent import threadDelay  #18 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently  #19 (line in Coconut source)
from prelude.Control.Exception import try_  #20 (line in Coconut source)
from prelude.Control.Monad.Extra import loopM  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Control.Monad.Extra import anyM  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Control.Monad.Extra import allM  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Control.Monad.Extra import andM  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Control.Monad.Extra import orM  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Control.Monad.Extra import findM  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Control.Monad.Extra import _fold_until  # NOQA (re-exported)  #21 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def _collect(step: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #24 (line in Coconut source)
    """Runs step for as long as it gives a Just, and collects the results."""  #25 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda acc: (fmap)(_coconut_lambda_partial(maybe, Right(_pushed(acc)), lambda x: Left(_push(acc, x))), step()), ())  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #24 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def whileM(cond: T.Any, m: T.Any) -> T.Any:  #29 (line in Coconut source)
    """
    whileM :: Monad m => m Bool -> m a -> m [a]
    -- runs m for as long as cond gives True
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(lambda: (bind)(cond, (lambda ok: (fmap)(Just, m) if ok else pure(nothing))))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileM)  #29 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def whileM_(cond: T.Any, m: T.Any) -> T.Any:  #37 (line in Coconut source)
    """
    whileM_ :: Monad m => m Bool -> m a -> m ()
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda _: (bind)(cond, (lambda ok: (fmap)(const(Left(())), m) if ok else pure(Right(())))), ())  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileM_)  #37 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def untilM(m: T.Any, cond: T.Any) -> T.Any:  #44 (line in Coconut source)
    """
    untilM :: Monad m => m a -> m Bool -> m [a]
    -- runs m, and then again for as long as cond gives False
    """  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def _coconut_where_step_0(acc):  #49 (line in Coconut source)
        return _coconut_tail_call_of((bind))(m,  #50 (line in Coconut source)
            (lambda x: (fmap)(lambda done: Right(_pushed(_push(acc, x))) if done else Left(_push(acc, x)), cond)))  #51 (line in Coconut source)



    return _coconut_tail_call_of(loopM)(_coconut_where_step_0, ())  #49 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilM)  #44 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def untilM_(m: T.Any, cond: T.Any) -> T.Any:  #55 (line in Coconut source)
    """
    untilM_ :: Monad m => m a -> m Bool -> m ()
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda _: (bind)(m, (lambda _: (fmap)(lambda done: Right(()) if done else Left(()), cond))), ())  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilM_)  #55 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def iterateWhile(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any) -> T.Any:  #62 (line in Coconut source)
    """
    iterateWhile :: Monad m => (a -> Bool) -> m a -> m a
    -- runs m until its result doesn't satisfy pred
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(iterateUntil)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), m)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateWhile)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def iterateUntil(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any) -> T.Any:  #70 (line in Coconut source)
    """
    iterateUntil :: Monad m => (a -> Bool) -> m a -> m a
    -- runs m until its result satisfies pred
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda _: (fmap)(lambda x: Right(x) if pred(x) else Left(()), m), ())  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateUntil)  #70 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def iterateM_(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #78 (line in Coconut source)
    """
    iterateM_ :: Monad m => (a -> m a) -> a -> m b
    -- runs func on its own results forever
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda y: (fmap)(Left, func(y)), x)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateM_)  #78 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def iterateUntilM(pred: _coconut.typing.Callable[[T.Any], bool], func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #86 (line in Coconut source)
    """
    iterateUntilM :: Monad m => (a -> Bool) -> (a -> m a) -> a -> m a
    -- runs func on its own results until one satisfies pred
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda y: pure(Right(y)) if pred(y) else (fmap)(Left, func(y)), x)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateUntilM)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def waitFor(cond: IO[bool]) -> IO[Unit]:  #94 (line in Coconut source)
    """
    waitFor :: IO Bool -> IO ()
    -- checks cond (every millisecond) until it gives True
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(untilM_)(threadDelay(1000), cond)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitFor)  #94 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def whileJust(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #102 (line in Coconut source)
    """
    whileJust :: Monad m => m (Maybe a) -> (a -> m b) -> m [b]
    -- runs func on what m gives, until it's Nothing
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(lambda: (bind)(m, _coconut_lambda_partial(maybe, pure(nothing), lambda x: (fmap)(Just, func(x)))))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileJust)  #102 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def whileJust_(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #110 (line in Coconut source)
    """
    whileJust_ :: Monad m => m (Maybe a) -> (a -> m b) -> m ()
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda _: (bind)(m, _coconut_lambda_partial(maybe, pure(Right(())), lambda x: (fmap)(const(Left(())), func(x)))), ())  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileJust_)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def untilJust(m: T.Any) -> T.Any:  #117 (line in Coconut source)
    """
    untilJust :: Monad m => m (Maybe a) -> m a
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda _: (fmap)(_coconut_partial(maybe, Left(()), Right), m), ())  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilJust)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def unfoldM(m: T.Any) -> T.Any:  #124 (line in Coconut source)
    """
    unfoldM :: Monad m => m (Maybe a) -> m [a]
    -- runs m until it gives Nothing
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(lambda: m)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def unfoldM_(m: T.Any) -> T.Any:  #132 (line in Coconut source)
    """
    unfoldM_ :: Monad m => m (Maybe a) -> m ()
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(whileJust_)(m, pure)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM_)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def unfoldWhileM(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any) -> T.Any:  #139 (line in Coconut source)
    """
    unfoldWhileM :: Monad m => (a -> Bool) -> m a -> m [a]
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(lambda: (fmap)(lambda x: Just(x) if pred(x) else nothing, m))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldWhileM)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def unfoldrM(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #146 (line in Coconut source)
    """
    unfoldrM :: Monad m => (a -> m (Maybe (b, a))) -> a -> m [b]
    """  #149 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #150 (line in Coconut source)
    def _coconut_where_step_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #150 (line in Coconut source)
        _coconut_match_check_0 = False  #151 (line in Coconut source)
        if TYPE_CHECKING:  #151 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut_sentinel  #151 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #151 (line in Coconut source)
            seed = _coconut_sentinel  #151 (line in Coconut source)
            acc = _coconut_sentinel  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        if _coconut_match_args_len == 1:  #151 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #151 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #151 (line in Coconut source)
                _coconut_match_set_name_seed = _coconut_match_temp_0[0]  #151 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_0[1]  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_0 = True  #151 (line in Coconut source)
        if _coconut_match_check_0:  #151 (line in Coconut source)
            seed = _coconut_match_set_name_seed  #151 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #151 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #151 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((seed, acc)) = func(seed) |> fmap$(maybe$(Right(_pushed(acc)), (def ((y, new)) => Left((new, _push(acc, y))))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)
        if _coconut_match_check_0 is False:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((seed, acc)) = func(seed) |> fmap$(maybe$(Right(_pushed(acc)), (def ((y, new)) => Left((new, _push(acc, y))))))', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)

        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Left((new, _push(acc, y)))) for [y, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #152 (line in Coconut source)
        else:  #152 (line in Coconut source)
            @_coconut_tco  #152 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #152 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
                _coconut_match_check_1 = False  #152 (line in Coconut source)
                if TYPE_CHECKING:  #152 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #152 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_sentinel  #152 (line in Coconut source)
                    y = _coconut_sentinel  #152 (line in Coconut source)
                    new = _coconut_sentinel  #152 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
                if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #152 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #152 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_1[0]  #152 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_1[1]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_1 = True  #152 (line in Coconut source)
                if _coconut_match_check_1:  #152 (line in Coconut source)
                    y = _coconut_match_set_name_y  #152 (line in Coconut source)
                    new = _coconut_match_set_name_new  #152 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #152 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((seed, acc)) = func(seed) |> fmap$(maybe$(Right(_pushed(acc)), (def ((y, new)) => Left((new, _push(acc, y))))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)
                if _coconut_match_check_1 is False:  #152 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def step((seed, acc)) = func(seed) |> fmap$(maybe$(Right(_pushed(acc)), (def ((y, new)) => Left((new, _push(acc, y))))))', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
                return _coconut_tail_call_of(Left)((new, _push(acc, y)))  #152 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(_coconut_lambda_partial(maybe, Right(_pushed(acc)), (((lambda _coconut_lambda_arg_0: ([(Left((new, _push(acc, y)))) for [y, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))), func(seed))  #151 (line in Coconut source)


    if TYPE_CHECKING:  #151 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_1)  # type: ignore  #151 (line in Coconut source)
        def _coconut_where_step_1(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #151 (line in Coconut source)


    return _coconut_tail_call_of(loopM)(_coconut_where_step_1, (x, ()))  #150 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrM)  #146 (line in Coconut source)


def concatM(funcs: _coconut.typing.Iterable[(_coconut.typing.Callable[[T.Any], T.Any])]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #154 (line in Coconut source)
    """
    concatM :: Monad m => [a -> m a] -> a -> m a
    """  #157 (line in Coconut source)
    return reduce(kleisli, funcs, pure)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatM)  #154 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def anyPM(preds: _coconut.typing.Iterable[(_coconut.typing.Callable[[T.Any], T.Any])], x: T.Any) -> T.Any:  #161 (line in Coconut source)
    """
    anyPM :: Monad m => [a -> m Bool] -> a -> m Bool
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(anyM)(lambda pred: pred(x), preds)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyPM)  #161 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def allPM(preds: _coconut.typing.Iterable[(_coconut.typing.Callable[[T.Any], T.Any])], x: T.Any) -> T.Any:  #168 (line in Coconut source)
    """
    allPM :: Monad m => [a -> m Bool] -> a -> m Bool
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(allM)(lambda pred: pred(x), preds)  #172 (line in Coconut source)


#: firstM :: Monad m => (a -> m Bool) -> [a] -> m (Maybe a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(allPM)  #168 (line in Coconut source)


firstM = findM  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def takeWhileM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #179 (line in Coconut source)
    """
    takeWhileM :: Monad m => (a -> m Bool) -> [a] -> m [a]
    """  #182 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def _coconut_where_step_2(acc, x):  #183 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda ok: Left(_push(acc, x)) if ok else Right(_pushed(acc)), pred(x))  #184 (line in Coconut source)



    return _coconut_tail_call_of(_fold_until)(_coconut_where_step_2, _coconut_base_compose(_pushed, (pure, 0, False)), (), xs)  #183 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileM)  #179 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def dropWhileM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #187 (line in Coconut source)
    """
    dropWhileM :: Monad m => (a -> m Bool) -> [a] -> m [a]
    """  #190 (line in Coconut source)
    _coconut_where_items_0 = list(xs)  #192 (line in Coconut source)


    return _coconut_tail_call_of(_fold_until)(lambda i, x: (fmap)(lambda ok: Left(i + 1) if ok else Right(_coconut_where_items_0[i:]), pred(x)), lambda _: pure([]), 0, _coconut_where_items_0)  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileM)  #187 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def trimM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #195 (line in Coconut source)
    """
    trimM :: Monad m => (a -> m Bool) -> [a] -> m [a]
    -- drops elements that satisfy pred from both ends
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), (bind)(dropWhileM(pred, xs), (lambda ys: dropWhileM(pred, ys[::-1]))))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trimM)  #195 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _best_on(  #203 (line in Coconut source)
    better: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]  #204 (line in Coconut source)
    ) -> T.Any:  #205 (line in Coconut source)
# the accumulator is the best key so far with a stack of the elements that have it
    @_coconut_tco  #207 (line in Coconut source)
    def step(acc: T.Any, x: T.Any) -> T.Any:  #207 (line in Coconut source)
        return _coconut_tail_call_of((bind))(func(x), (lambda key: (  #207 (line in Coconut source)
            pure(Left((key, (x, ())))) if acc is None  #208 (line in Coconut source)
            else (fmap)(lambda order: Left(  #209 (line in Coconut source)
                acc if order not in (eq, better) else (key, (x, ())) if order == better else (acc[0], _push(acc[1], x))),  #210 (line in Coconut source)
            cmp(acc[0], key)))))  #209 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T})  #207 (line in Coconut source)


    return _coconut_tail_call_of(_fold_until)(step, lambda acc: pure([] if acc is None else _pushed(acc[1])), None, xs)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_on)  #203 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def minimaOnByM(func: _coconut.typing.Callable[[T.Any], T.Any], cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #216 (line in Coconut source)
    """
    minimaOnByM :: Monad m => (a -> m b) -> (b -> b -> m Ordering) -> [a] -> m [a]
    -- every one of the smallest elements, by an action's result
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(_best_on)(gt, func, cmp, xs)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimaOnByM)  #216 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def minimaByM(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #224 (line in Coconut source)
    """
    minimaByM :: Monad m => (a -> a -> m Ordering) -> [a] -> m [a]
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(minimaOnByM)(pure, cmp, xs)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimaByM)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def minimaOnM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #231 (line in Coconut source)
    """
    minimaOnM :: (Monad m, Ord b) => (a -> m b) -> [a] -> m [a]
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(minimaOnByM)(func, _coconut_base_compose(compare, (pure, 0, False)), xs)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimaOnM)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def maximaOnByM(func: _coconut.typing.Callable[[T.Any], T.Any], cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #238 (line in Coconut source)
    """
    maximaOnByM :: Monad m => (a -> m b) -> (b -> b -> m Ordering) -> [a] -> m [a]
    -- every one of the largest elements, by an action's result
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(_best_on)(lt, func, cmp, xs)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximaOnByM)  #238 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def maximaByM(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #246 (line in Coconut source)
    """
    maximaByM :: Monad m => (a -> a -> m Ordering) -> [a] -> m [a]
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(maximaOnByM)(pure, cmp, xs)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximaByM)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def maximaOnM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #253 (line in Coconut source)
    """
    maximaOnM :: (Monad m, Ord b) => (a -> m b) -> [a] -> m [a]
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(maximaOnByM)(func, _coconut_base_compose(compare, (pure, 0, False)), xs)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximaOnM)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def minimumOnByM(func: _coconut.typing.Callable[[T.Any], T.Any], cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #260 (line in Coconut source)
    """
    minimumOnByM :: Monad m => (a -> m b) -> (b -> b -> m Ordering) -> [a] -> m (Maybe a)
    -- the first one, as in Haskell
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda xs: Just(xs[0]) if xs else nothing, minimaOnByM(func, cmp, xs))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOnByM)  #260 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def minimumByM(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #268 (line in Coconut source)
    """
    minimumByM :: Monad m => (a -> a -> m Ordering) -> [a] -> m (Maybe a)
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(minimumOnByM)(pure, cmp, xs)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumByM)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def minimumOnM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #275 (line in Coconut source)
    """
    minimumOnM :: (Monad m, Ord b) => (a -> m b) -> [a] -> m (Maybe a)
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(minimumOnByM)(func, _coconut_base_compose(compare, (pure, 0, False)), xs)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOnM)  #275 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def maximumOnByM(func: _coconut.typing.Callable[[T.Any], T.Any], cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #282 (line in Coconut source)
    """
    maximumOnByM :: Monad m => (a -> m b) -> (b -> b -> m Ordering) -> [a] -> m (Maybe a)
    -- the first one, as in Haskell
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda xs: Just(xs[0]) if xs else nothing, maximaOnByM(func, cmp, xs))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOnByM)  #282 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def maximumByM(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #290 (line in Coconut source)
    """
    maximumByM :: Monad m => (a -> a -> m Ordering) -> [a] -> m (Maybe a)
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(maximumOnByM)(pure, cmp, xs)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumByM)  #290 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def maximumOnM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #297 (line in Coconut source)
    """
    maximumOnM :: (Monad m, Ord b) => (a -> m b) -> [a] -> m (Maybe a)
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(maximumOnByM)(func, _coconut_base_compose(compare, (pure, 0, False)), xs)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOnM)  #297 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def forkMapM(func: _coconut.typing.Callable[[T.Any], IO[T.Any]], xs: _coconut.typing.Iterable[T.Any]) -> IO[T.List[Either[T.Any, T.Any]]]:  #304 (line in Coconut source)
    """
    forkMapM :: (a -> IO b) -> [a] -> IO [Either SomeException b]
    -- runs func on every element at once, in threads
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(mapConcurrently)(_coconut_base_compose(func, (try_, 0, False)), list(xs))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkMapM)  #304 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def forkMapM_(func: _coconut.typing.Callable[[T.Any], IO[T.Any]], xs: _coconut.typing.Iterable[T.Any]) -> IO[T.List[Maybe[T.Any]]]:  #312 (line in Coconut source)
    """
    forkMapM_ :: (a -> IO b) -> [a] -> IO [Maybe SomeException]
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_base_compose(_coconut_builtin_partial(map, _coconut_partial(either, Just, const(nothing))), (list, 0, False)), forkMapM(func, xs))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkMapM_)  #312 (line in Coconut source)


__all__ = [  #319 (line in Coconut source)
    "andM",  #320 (line in Coconut source)
    "orM",  #321 (line in Coconut source)
    "anyM",  #322 (line in Coconut source)
    "allM",  #323 (line in Coconut source)
    "whileM",  #324 (line in Coconut source)
    "whileM_",  #325 (line in Coconut source)
    "untilM",  #326 (line in Coconut source)
    "untilM_",  #327 (line in Coconut source)
    "iterateWhile",  #328 (line in Coconut source)
    "iterateUntil",  #329 (line in Coconut source)
    "iterateM_",  #330 (line in Coconut source)
    "iterateUntilM",  #331 (line in Coconut source)
    "waitFor",  #332 (line in Coconut source)
    "whileJust",  #333 (line in Coconut source)
    "whileJust_",  #334 (line in Coconut source)
    "untilJust",  #335 (line in Coconut source)
    "unfoldM",  #336 (line in Coconut source)
    "unfoldM_",  #337 (line in Coconut source)
    "unfoldWhileM",  #338 (line in Coconut source)
    "unfoldrM",  #339 (line in Coconut source)
    "concatM",  #340 (line in Coconut source)
    "anyPM",  #341 (line in Coconut source)
    "allPM",  #342 (line in Coconut source)
    "firstM",  #343 (line in Coconut source)
    "takeWhileM",  #344 (line in Coconut source)
    "dropWhileM",  #345 (line in Coconut source)
    "trimM",  #346 (line in Coconut source)
    "minimaOnByM",  #347 (line in Coconut source)
    "minimaByM",  #348 (line in Coconut source)
    "minimaOnM",  #349 (line in Coconut source)
    "maximaOnByM",  #350 (line in Coconut source)
    "maximaByM",  #351 (line in Coconut source)
    "maximaOnM",  #352 (line in Coconut source)
    "minimumOnByM",  #353 (line in Coconut source)
    "minimumByM",  #354 (line in Coconut source)
    "minimumOnM",  #355 (line in Coconut source)
    "maximumOnByM",  #356 (line in Coconut source)
    "maximumByM",  #357 (line in Coconut source)
    "maximumOnM",  #358 (line in Coconut source)
    "forkMapM",  #359 (line in Coconut source)
    "forkMapM_"]  #360 (line in Coconut source)
