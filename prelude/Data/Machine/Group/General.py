#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x725177f7

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Data/Machine/Group/General.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Group.General: running a process on each group of its inputs.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.base.types import maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Data.Machine.Is import Refl  #8 (line in Coconut source)
from prelude.Data.Machine.Process import feedTo  #9 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  #10 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #10 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #10 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #10 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #10 (line in Coconut source)
from prelude.Data.Machine.Type import acting  #10 (line in Coconut source)
from prelude.Data.Machine.Type import force  #10 (line in Coconut source)
from prelude.Data.Machine.Type import starve  #10 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #10 (line in Coconut source)

if TYPE_CHECKING:  #12 (line in Coconut source)
    _P = _coconut.TypeAliasType("_P", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _P = _coconut_type_alias('_P', 'MachineT[T.Any, T.Any]', _coconut.globals())  #12 (line in Coconut source)



@_coconut_tco  #15 (line in Coconut source)
def groupingOn_(same: _coconut.typing.Callable[[T.Any, T.Any], T.Any], p: _P) -> _P:  #15 (line in Coconut source)
    """
    groupingOn_ :: Monad m => (a -> a -> Bool) -> ProcessT m a b -> ProcessT m a b
    -- runs a process again for each group of inputs that are the same as the
    --  ones before them
    """  #20 (line in Coconut source)
    return _coconut_tail_call_of(feedTo)(taggedOn_(same), partitioning_(p))  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupingOn_)  #15 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def groupingOn(i: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]], p: _coconut.typing.Callable[[T.Any], _P]) -> _P:  #24 (line in Coconut source)
    """
    groupingOn :: Monad m => i -> (a -> a -> Maybe i) -> (i -> ProcessT m a b) -> ProcessT m a b
    -- runs p(i), and then another whenever func gives Just an i for two inputs
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(feedTo)(taggedOn(func), partitioning(i, p))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupingOn)  #24 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def groupingN(n: int, p: _coconut.typing.Callable[[int], _P]) -> _P:  #32 (line in Coconut source)
    """
    groupingN :: Monad m => Int -> (Int -> ProcessT m a b) -> ProcessT m a b
    -- runs p(0) on the first n inputs, p(1) on the next n, and so on
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(feedTo)(taggedAt(n, 1, _coconut_partial((_coconut.operator.add), 1)), partitioning(0, p))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupingN)  #32 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def _tagging(tag: Maybe[T.Any], x: T.Any, after: _P) -> _P:  #40 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Yield(Right(x), after), lambda i: Yield(Left(i), Yield(Right(x), after)), tag)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tagging)  #40 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def taggedState(state: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[Maybe[T.Any], T.Any])]) -> _P:  #44 (line in Coconut source)
    """
    taggedState :: Monad m => s -> (a -> s -> (Maybe i, s)) -> ProcessT m a (Either i a)
    -- gives a Left before each input that a function, which has a state, gives
    --  Just something for
    """  #49 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def _coconut_where_on_input_0(x: T.Any) -> _P:  #51 (line in Coconut source)
        _coconut_where_tag_0, _coconut_where_after_0 = func(x, state)  #53 (line in Coconut source)


        return _coconut_tail_call_of(_tagging)(_coconut_where_tag_0, x, Later(lambda: taggedState(_coconut_where_after_0, func)))  #52 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_on_input_0, None, lambda: {"T": lambda: T, "_P": lambda: _P})  #51 (line in Coconut source)


    return _coconut_tail_call_of(Await)(_coconut_where_on_input_0, Refl, stopped)  #50 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(taggedState)  #44 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def taggedM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> _P:  #56 (line in Coconut source)
    """
    taggedM :: Monad m => (a -> m (Maybe i)) -> ProcessT m a (Either i a)
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(Await)(lambda x: acting(func(x), lambda tag: _tagging(tag, x, Later(lambda: taggedM(func)))), Refl, stopped)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taggedM)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def taggedOn(func: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]]) -> _P:  #63 (line in Coconut source)
    """
    taggedOn :: Monad m => (a -> a -> Maybe i) -> ProcessT m a (Either i a)
    -- gives a Left between two inputs that func gives Just something for
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(Await)(lambda x: Yield(Right(x), taggedState(x, lambda y, before: (func(before, y), y))), Refl, stopped)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taggedOn)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def taggedOnM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> _P:  #71 (line in Coconut source)
    """
    taggedOnM :: Monad m => (a -> a -> m (Maybe i)) -> ProcessT m a (Either i a)
    """  #74 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def _coconut_where_on_input_1(x: T.Any) -> _P:  #75 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(Right(x), Await(  #76 (line in Coconut source)
            lambda y: acting(func(x, y), _coconut_lambda_partial(maybe, Later(lambda: _coconut_where_on_input_1(y)), lambda i: Yield(Left(i), Later(lambda: _coconut_where_on_input_1(y))))),  #77 (line in Coconut source)
            Refl, stopped))  #78 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_on_input_1, None, lambda: {"T": lambda: T, "_P": lambda: _P})  #76 (line in Coconut source)


    return _coconut_tail_call_of(Await)(_coconut_where_on_input_1, Refl, stopped)  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(taggedOnM)  #71 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def taggedOn_(same: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> _P:  #82 (line in Coconut source)
    """
    taggedOn_ :: Monad m => (a -> a -> Bool) -> ProcessT m a (Either () a)
    -- gives a Left between two inputs that aren't the same
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(taggedOn)(lambda x, y: nothing if same(x, y) else Just(()))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taggedOn_)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def taggedAt(n: int, state: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _P:  #90 (line in Coconut source)
    """
    taggedAt :: Monad m => Int -> s -> (s -> s) -> ProcessT m a (Either s a)
    -- gives a Left of a state, which func changes each time, after every n
    --  inputs that there are more after
    """  #95 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        def _coconut_where_step_0(x: T.Any, state: (_coconut.typing.Tuple[int, T.Any])) -> (_coconut.typing.Tuple[Maybe[T.Any], (_coconut.typing.Tuple[int, T.Any])]):  #97 (line in Coconut source)

            _coconut_case_item_0 = state  #99 (line in Coconut source)
            if _coconut.bool():  #99 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #99 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_0) == 2  #99 (line in Coconut source)
                _coconut_case_left_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #99 (line in Coconut source)
                _coconut_case_s_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #99 (line in Coconut source)
                if _coconut_case_left_0 <= 0:  #99 (line in Coconut source)
                    return (Just(_coconut_case_s_0), (n - 1, func(_coconut_case_s_0)))  #99 (line in Coconut source)
            if _coconut.isinstance(state, _coconut.abc.Sequence) and _coconut.len(state) == 2:  #100 (line in Coconut source)
                _coconut_case_left_1 = state[0]  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)
                _coconut_case_s_1 = state[1]  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)
                return (nothing, (_coconut_case_left_1 - 1, _coconut_case_s_1))  #100 (line in Coconut source)


            raise _coconut.NotImplementedError  #97 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(x: T.Any, state: (_coconut.typing.Tuple[int, T.Any])) -> None:  #97 (line in Coconut source)
            if _coconut.isinstance(state, _coconut.tuple) and _coconut.len(state) == 2:  #97 (line in Coconut source)
                pass  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(state, state if not _coconut.isinstance(state, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #97 (line in Coconut source)

    else:  #97 (line in Coconut source)
        @_coconut_match_params('2 x, state', {"x": 'T.Any', "state": '(_coconut.typing.Tuple[int, T.Any])', "return": '(_coconut.typing.Tuple[Maybe[T.Any], (_coconut.typing.Tuple[int, T.Any])])'}, closure={"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Maybe": lambda: Maybe})  #97 (line in Coconut source)
        def _coconut_where_step_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
            if not _coconut_match_check_0:  #99 (line in Coconut source)
                if _coconut_match_args_len == 2:  #99 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #99 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #99 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_0[0]  #99 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_0[1]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
                if _coconut_match_check_0:  #99 (line in Coconut source)
                    left = _coconut_match_set_name_left  #99 (line in Coconut source)
                    s = _coconut_match_set_name_s  #99 (line in Coconut source)
                    if left <= 0:  #99 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #99 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def step:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)

                        return (Just(s), (n - 1, func(s)))  #99 (line in Coconut source)
                    else:  #99 (line in Coconut source)
                        _coconut_match_check_0 = False  #99 (line in Coconut source)

            if not _coconut_match_check_0:  #100 (line in Coconut source)
                if _coconut_match_args_len == 2:  #100 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #100 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #100 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_1[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_1[1]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
                if _coconut_match_check_0:  #100 (line in Coconut source)
                    left = _coconut_match_set_name_left  #100 (line in Coconut source)
                    s = _coconut_match_set_name_s  #100 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #100 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def step:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)

                    return (nothing, (left - 1, s))  #100 (line in Coconut source)



            if _coconut_match_check_0 is False:  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def step:', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




    return _coconut_tail_call_of(taggedState)((n, state), _coconut_where_step_0)  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(taggedAt)  #90 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def taggedAt_(n: int) -> _P:  #103 (line in Coconut source)
    """
    taggedAt_ :: Monad m => Int -> ProcessT m a (Either () a)
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(taggedAt)(n, (), ident)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taggedAt_)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def taggedCount(n: int) -> _P:  #110 (line in Coconut source)
    """
    taggedCount :: Monad m => Int -> ProcessT m a (Either Int a)
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(taggedAt)(n, 1, _coconut_partial((_coconut.operator.add), 1))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taggedCount)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def partitioning_(p: _P) -> _P:  #117 (line in Coconut source)
    """
    partitioning_ :: Monad m => ProcessT m a b -> ProcessT m (Either () a) b
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(partitioning)((), const(p))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitioning_)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def partitioning(i: T.Any, p: _coconut.typing.Callable[[T.Any], _P]) -> _P:  #124 (line in Coconut source)
    """
    partitioning :: Monad m => i -> (i -> ProcessT m a b) -> ProcessT m (Either i a) b
    -- runs p(i) on what's in the Rights, and starts again at each Left
    """  #128 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def _coconut_where_go_0(m: _P) -> _P:  #130 (line in Coconut source)
        _coconut_case_match_to_0 = force(m)  #131 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #132 (line in Coconut source)
        if TYPE_CHECKING:  #132 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #132 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #132 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #132 (line in Coconut source)
            x = _coconut_sentinel  #132 (line in Coconut source)
            rest = _coconut_sentinel  #132 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Yield):  #132 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #132 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #132 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #132 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_2[1]  #132 (line in Coconut source)
                _coconut_case_match_check_0 = True  #132 (line in Coconut source)
        if _coconut_case_match_check_0:  #132 (line in Coconut source)
            x = _coconut_match_set_name_x  #132 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
            return _coconut_tail_call_of(Yield)(x, Later(lambda: _coconut_where_go_0(rest)))  #133 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #134 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #134 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_sentinel  #134 (line in Coconut source)
                func = _coconut_sentinel  #134 (line in Coconut source)
                otherwise = _coconut_sentinel  #134 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Await):  #134 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #134 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_3[0]  #134 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_3[2]  #134 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_case_match_check_0:  #134 (line in Coconut source)
                func = _coconut_match_set_name_func  #134 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #134 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
                return _coconut_tail_call_of(Await)(  #135 (line in Coconut source)
                    (lambda x: _coconut_where_go_0(func(x.x)) if (isinstance)(x, Right) else starve(otherwise, Later(lambda: _coconut_where_go_0(p(x.x))))),  #136 (line in Coconut source)
                    Refl, Later(lambda: starve(otherwise, stopped)))  #137 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #139 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #139 (line in Coconut source)
                action = _coconut_sentinel  #139 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Acting):  #139 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #139 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_4[0]  #139 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_case_match_check_0:  #139 (line in Coconut source)
                action = _coconut_match_set_name_action  #139 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
                return _coconut_tail_call_of(acting)(action, _coconut_where_go_0)  #140 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
            return _coconut_tail_call_of(awaitUntil)(_coconut_complex_partial(isinstance, {1: Left}, 2, ()), lambda x: _coconut_where_go_0(p(x.x)))  #143 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"_P": lambda: _P})  #130 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_0)(p(i))  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitioning)  #124 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def awaitUntil(pred: _coconut.typing.Callable[[T.Any], T.Any], func: _coconut.typing.Callable[[T.Any], _P]) -> _P:  #146 (line in Coconut source)
    """
    awaitUntil :: Monad m => (a -> Bool) -> (a -> ProcessT m a b) -> ProcessT m a b
    -- goes on with func(x), for the first input that pred holds for
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(Await)(lambda x: func(x) if pred(x) else awaitUntil(pred, func), Refl, stopped)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(awaitUntil)  #146 (line in Coconut source)


__all__ = [  #154 (line in Coconut source)
    "groupingOn_",  #155 (line in Coconut source)
    "groupingOn",  #156 (line in Coconut source)
    "groupingN",  #157 (line in Coconut source)
    "taggedState",  #158 (line in Coconut source)
    "taggedM",  #159 (line in Coconut source)
    "taggedOn",  #160 (line in Coconut source)
    "taggedOnM",  #161 (line in Coconut source)
    "taggedOn_",  #162 (line in Coconut source)
    "taggedAt",  #163 (line in Coconut source)
    "taggedAt_",  #164 (line in Coconut source)
    "taggedCount",  #165 (line in Coconut source)
    "partitioning_",  #166 (line in Coconut source)
    "partitioning",  #167 (line in Coconut source)
    "awaitUntil"]  #168 (line in Coconut source)
