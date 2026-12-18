#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4de7e466

# Compiled with Coconut version 3.3.1-post_dev8
# This file was compiled from ../../prelude-source/base/do_notation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haskell's do notation, using Python generators.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev8', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
import inspect as _inspect  #6 (line in Coconut source)
import functools as _functools  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)


def _advance(gen: T.Generator[T.Any, T.Any, T.Any], value: T.Any) -> (_coconut.typing.Tuple[bool, T.Any]):  #12 (line in Coconut source)
    """Send value into gen, returning (True, yielded) or (False, returned)."""  #13 (line in Coconut source)
    try:  #14 (line in Coconut source)
        return (True, gen.send(value))  #15 (line in Coconut source)
    except StopIteration as err:  #16 (line in Coconut source)
        return (False, err.value)  #17 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #12 (line in Coconut source)


def _replay(gen_func: T.Callable[..., T.Any], args: T.Tuple[T.Any, ...], kwargs: T.Dict[str, T.Any], history: T.Tuple[T.Any, ...]) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[bool, T.Any])]):  #20 (line in Coconut source)
    """Start a fresh generator and send it the values in history."""  #21 (line in Coconut source)
    gen = gen_func(*args, **kwargs)  #22 (line in Coconut source)
    return (gen, reduce(lambda _, x: _advance(gen, x), history, _advance(gen, None)))  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replay)  #20 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def _continue(gen_func: T.Callable[..., T.Any], args: T.Tuple[T.Any, ...], kwargs: T.Dict[str, T.Any], history: T.Tuple[T.Any, ...], gen: T.Any, step: (_coconut.typing.Tuple[bool, T.Any]),) -> T.Any:  #26 (line in Coconut source)
    is_yield, val = step  #34 (line in Coconut source)
    if not is_yield:  #35 (line in Coconut source)
        return _coconut_tail_call(pure, val)  #36 (line in Coconut source)
# the first time the continuation is called, we can just resume gen;
#  if it's called again (as in the list monad), we replay a fresh copy
    resumed = [False,]  #39 (line in Coconut source)

    @_coconut_tco  #41 (line in Coconut source)
    def cont(x: T.Any) -> T.Any:  #41 (line in Coconut source)
        new_history = history + (x,)  #42 (line in Coconut source)
        if not resumed[0]:  #43 (line in Coconut source)
            resumed[0] = True  # NOQA (tracking whether gen has been resumed yet)  #44 (line in Coconut source)
            return _coconut_tail_call(_continue, gen_func, args, kwargs, new_history, gen, _advance(gen, x))  #45 (line in Coconut source)
        fresh_gen, fresh_step = _replay(gen_func, args, kwargs, new_history)  #46 (line in Coconut source)
        return _coconut_tail_call(_continue, gen_func, args, kwargs, new_history, fresh_gen, fresh_step)  #47 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(cont, None, {"T": lambda: T})  #41 (line in Coconut source)


    return _coconut_tail_call((bind), val, cont)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continue)  #26 (line in Coconut source)


def _do_block(gen_func: T.Callable[..., T.Any]) -> T.Callable[..., T.Any]:  #52 (line in Coconut source)
    @_functools.wraps(gen_func)  #53 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def run_do(*args: T.Any, **kwargs: T.Any) -> T.Any:  #54 (line in Coconut source)
        gen, step = _replay(gen_func, args, kwargs, ())  #55 (line in Coconut source)
        return _coconut_tail_call(_continue, gen_func, args, kwargs, (), gen, step)  #56 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_do, None, {"T": lambda: T})  #53 (line in Coconut source)


    return run_do  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_do_block)  #52 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def _do_binds(monads: T.Sequence[T.Any], func: T.Callable[..., T.Any]) -> T.Any:  #61 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    @_coconut_mark_as_match  #62 (line in Coconut source)
    def _do_binds(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #61 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #61 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #61 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #61 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #63 (line in Coconut source)
            _coconut_match_temp_0 = False  #63 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                func = _coconut_sentinel  #63 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("func" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #63 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #63 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 0):  #63 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #63 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_2  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #63 (line in Coconut source)
                    func = _coconut_match_set_name_func  #63 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0):  #63 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _do_binds:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)

            if _coconut_match_check_0:  #63 (line in Coconut source)

                    return _coconut_tail_call(func)  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #64 (line in Coconut source)
            _coconut_match_temp_3 = False  #64 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #64 (line in Coconut source)
            _coconut_match_set_name_ms = _coconut_sentinel  #64 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                m = _coconut_sentinel  #64 (line in Coconut source)
                ms = _coconut_sentinel  #64 (line in Coconut source)
                func = _coconut_sentinel  #64 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("func" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #64 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #64 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) >= 1):  #64 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)  #64 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_4[0]  #64 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_5  #64 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut.list(_coconut_match_temp_4[1:])  #64 (line in Coconut source)
                    _coconut_match_set_name_ms = _coconut_match_temp_6  #64 (line in Coconut source)
                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                        _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #64 (line in Coconut source)
                    m = _coconut_match_set_name_m  #64 (line in Coconut source)
                if _coconut_match_set_name_ms is not _coconut_sentinel:  #64 (line in Coconut source)
                    ms = _coconut_match_set_name_ms  #64 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #64 (line in Coconut source)
                    func = _coconut_match_set_name_func  #64 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_3):  #64 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _do_binds:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #64 (line in Coconut source)

            if _coconut_match_check_0:  #64 (line in Coconut source)

                    return _coconut_tail_call((bind), m, (lambda x: _do_binds(ms, _coconut_partial(func, x))))  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #65 (line in Coconut source)
            _coconut_match_set_name_ms = _coconut_sentinel  #65 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                ms = _coconut_sentinel  #65 (line in Coconut source)
                func = _coconut_sentinel  #65 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("ms" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("func" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("ms")  #65 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #65 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_match_temp_7  #65 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                if _coconut_match_set_name_ms is not _coconut_sentinel:  #65 (line in Coconut source)
                    ms = _coconut_match_set_name_ms  #65 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #65 (line in Coconut source)
                    func = _coconut_match_set_name_func  #65 (line in Coconut source)

            if _coconut_match_check_0:  #65 (line in Coconut source)

                    return _coconut_tail_call(_do_binds, list(ms), func)  #65 (line in Coconut source)



        if _coconut_match_check_0 is False:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _do_binds:', _coconut_match_args)  #61 (line in Coconut source)




@_coconut_tco  #68 (line in Coconut source)
def do(*args: T.Any) -> T.Any:  #68 (line in Coconut source)
    """
    do turns a generator function into a function that runs a Haskell-style
    do block, where each yield binds the result of a monadic action and the
    return value is wrapped in pure, such that
        @do
        def result(x):
            a = yield m1(x)
            b = yield m2(a)
            return f(a, b)
    is equivalent to the Haskell
        result x = do
            a <- m1 x
            b <- m2 a
            return (f a b)
    which works for any monad (lists included, by replaying the generator,
    so do-block bodies shouldn't have side effects outside of their actions).
    To end with an action rather than a value, write return (yield action).

    Alternatively, do([m1, m2, ...], func) is equivalent to the sequence of
    binds
        m1 `bind` (x1 => m2 `bind` (x2 => ... func(x1, x2, ...)))
    """  #90 (line in Coconut source)
    _coconut_case_match_to_0 = args  #91 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
    _coconut_match_temp_9 = False  #92 (line in Coconut source)
    _coconut_match_set_name_gen_func = _coconut_sentinel  #92 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        gen_func = _coconut_sentinel  #92 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #92 (line in Coconut source)
        _coconut_match_temp_9 = _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)  #92 (line in Coconut source)
        _coconut_match_set_name_gen_func = _coconut_case_match_to_0[0]  #92 (line in Coconut source)
        _coconut_case_match_check_0 = True  #92 (line in Coconut source)
    if _coconut_case_match_check_0:  #92 (line in Coconut source)
        if _coconut_match_set_name_gen_func is not _coconut_sentinel:  #92 (line in Coconut source)
            gen_func = _coconut_match_set_name_gen_func  #92 (line in Coconut source)
    if _coconut_case_match_check_0 and not (_inspect.isgeneratorfunction(gen_func)):  #92 (line in Coconut source)
        _coconut_case_match_check_0 = False  #92 (line in Coconut source)
    if _coconut_case_match_check_0 and (_coconut_match_temp_9):  #92 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (gen_func,) if _inspect.isgeneratorfunction(gen_func):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #92 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #92 (line in Coconut source)
        if TYPE_CHECKING:  #92 (line in Coconut source)
            assert _inspect.isgeneratorfunction(gen_func)  #92 (line in Coconut source)
        return _coconut_tail_call(_do_block, gen_func)  #93 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #94 (line in Coconut source)
        _coconut_match_temp_10 = False  #94 (line in Coconut source)
        _coconut_match_set_name_monads = _coconut_sentinel  #94 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            monads = _coconut_sentinel  #94 (line in Coconut source)
            func = _coconut_sentinel  #94 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #94 (line in Coconut source)
            _coconut_match_temp_10 = _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)  #94 (line in Coconut source)
            _coconut_match_set_name_monads = _coconut_case_match_to_0[0]  #94 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_case_match_to_0[1]  #94 (line in Coconut source)
            _coconut_case_match_check_0 = True  #94 (line in Coconut source)
        if _coconut_case_match_check_0:  #94 (line in Coconut source)
            if _coconut_match_set_name_monads is not _coconut_sentinel:  #94 (line in Coconut source)
                monads = _coconut_match_set_name_monads  #94 (line in Coconut source)
            if _coconut_match_set_name_func is not _coconut_sentinel:  #94 (line in Coconut source)
                func = _coconut_match_set_name_func  #94 (line in Coconut source)
        if _coconut_case_match_check_0 and (_coconut_match_temp_10):  #94 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (monads, func):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #94 (line in Coconut source)
            return _coconut_tail_call(_do_binds, list(monads), func)  #95 (line in Coconut source)
    raise TypeError("do takes either a generator function or a list of monads and a function")  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(do)  #68 (line in Coconut source)


__all__ = ["do",]  #99 (line in Coconut source)
