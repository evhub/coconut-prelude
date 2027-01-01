#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xab9387f5

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Data/MemoCombinators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.MemoCombinators: functions that remember their results, by ways to remember that are
put together (the data-memocombinators package). Import it qualified:

    import prelude.Data.MemoCombinators as Memo

    @Memo.integral
    def fib(n: int) -> int = n if n < 2 else fib(n - 1) + fib(n - 2)

    @Memo.memo2(Memo.list(Memo.char), Memo.list(Memo.char))
    def common(xs: T.List[str], ys: T.List[str]) -> int = …

A Memo is a function from a function to one that does the same and remembers. Data.MemoTrie
is simpler, but only for arguments that can be hashed; these are for any that can be taken
apart, such as lists, and for choosing which results to keep.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Data.Ix import inRange  #21 (line in Coconut source)

#: type Memo a = forall r. (a -> r) -> (a -> r)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    Memo = _coconut.TypeAliasType("Memo", '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]], (_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any])]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    Memo = _coconut_type_alias('Memo', '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]], (_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any])]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #24 (line in Coconut source)

#: type RangeMemo a = (a, a) -> Memo a
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #26 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    RangeMemo = _coconut.TypeAliasType("RangeMemo", '_coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_A_1])], Memo[_coconut_typevar_A_1]]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    RangeMemo = _coconut_type_alias('RangeMemo', '_coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_A_1])], Memo[_coconut_typevar_A_1]]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #26 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #29 (line in Coconut source)

@_coconut_tco  #32 (line in Coconut source)
def integral(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_R_0]) -> _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_R_0]:  #29 (line in Coconut source)
    """
    integral :: Integral a => Memo a
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(memoize())(func)  #33 (line in Coconut source)


#: bool :: Memo Bool
#: char :: Memo Char
#: enum :: Enum a => Memo a
#: bits :: (Num a, Ord a, Bits a) => Memo a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(integral)  #29 (line in Coconut source)


bool = integral  #40 (line in Coconut source)
char = integral  #41 (line in Coconut source)
enum = integral  #42 (line in Coconut source)
bits = integral  #43 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #46 (line in Coconut source)

def unit(func: _coconut.typing.Callable[[T.Any], _coconut_typevar_R_1]) -> _coconut.typing.Callable[[T.Any], _coconut_typevar_R_1]:  #46 (line in Coconut source)
    """
    unit :: Memo ()
    """  #49 (line in Coconut source)
    remembered = memoize()(lambda: func(()))  #50 (line in Coconut source)
    return lambda _: remembered()  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unit)  #46 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #54 (line in Coconut source)

def wrap(there: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], back: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_A_3], memo: T.Any) -> T.Any:  #54 (line in Coconut source)
    """
    wrap :: (a -> b) -> (b -> a) -> Memo a -> Memo b
    -- a way to remember Bs, from one for As and functions between them
    """  #58 (line in Coconut source)
    return lambda func: _coconut_base_compose(back, (memo(_coconut_base_compose(there, (func, 0, False))), 0, False))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrap)  #54 (line in Coconut source)


def memo2(first: T.Any, second: T.Any) -> T.Any:  #62 (line in Coconut source)
    """
    memo2 :: Memo a -> Memo b -> (a -> b -> r) -> (a -> b -> r)
    -- for functions of two arguments
    """  #66 (line in Coconut source)

    def remember(func: T.Any) -> T.Any:  #68 (line in Coconut source)
        remembered = first(lambda x: second(lambda y: func(x, y)))  #69 (line in Coconut source)
        return lambda x, y: remembered(x)(y)  #70 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(remember, None, lambda: {"T": lambda: T})  #68 (line in Coconut source)


    return remember  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memo2)  #62 (line in Coconut source)


def memo3(first: T.Any, second: T.Any, third: T.Any) -> T.Any:  #75 (line in Coconut source)
    """
    memo3 :: Memo a -> Memo b -> Memo c -> (a -> b -> c -> r) -> (a -> b -> c -> r)
    """  #78 (line in Coconut source)

    def remember(func: T.Any) -> T.Any:  #80 (line in Coconut source)
        remembered = first(lambda x: memo2(second, third)(lambda y, z: func(x, y, z)))  #81 (line in Coconut source)
        return lambda x, y, z: remembered(x)(y, z)  #82 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(remember, None, lambda: {"T": lambda: T})  #80 (line in Coconut source)


    return remember  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memo3)  #75 (line in Coconut source)


def pair(first: T.Any, second: T.Any) -> T.Any:  #87 (line in Coconut source)
    """
    pair :: Memo a -> Memo b -> Memo (a, b)
    """  #90 (line in Coconut source)

    def remember(func: T.Any) -> T.Any:  #92 (line in Coconut source)
        remembered = memo2(first, second)(_coconut_base_compose((_coconut_comma_op), (func, 0, False)))  #93 (line in Coconut source)
        @_coconut_tco  #94 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #94 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #94 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #94 (line in Coconut source)
                x = _coconut.unmatched  #94 (line in Coconut source)
                y = _coconut.unmatched  #94 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #94 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #94 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #94 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #94 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #94 (line in Coconut source)
            if _coconut_match_kwargs:  #94 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
            x = _coconut_match_set_name_x  #94 (line in Coconut source)
            y = _coconut_match_set_name_y  #94 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #94 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)
            return _coconut_tail_call_of(remembered)(x, y)  #94 (line in Coconut source)

        return _coconut_lambda_0  #94 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(remember, None, lambda: {"T": lambda: T})  #92 (line in Coconut source)


    return remember  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #87 (line in Coconut source)


def either(left: T.Any, right: T.Any) -> T.Any:  #99 (line in Coconut source)
    """
    either :: Memo a -> Memo b -> Memo (Either a b)
    """  #102 (line in Coconut source)
    return lambda func: _coconut_partial(_either, left(_coconut_base_compose(Left, (func, 0, False))), right(_coconut_base_compose(Right, (func, 0, False))))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(either)  #99 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def _either(left: T.Any, right: T.Any, x: Either[T.Any, T.Any]) -> T.Any:  #106 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #106 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #106 (line in Coconut source)
                pass  #106 (line in Coconut source)
            else:  #106 (line in Coconut source)
                _coconut.match_must_be_total(x)  #106 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #108 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #108 (line in Coconut source)
            return left(_coconut_case_x_0)  #108 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #109 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #109 (line in Coconut source)
            return right(_coconut_case_x_1)  #109 (line in Coconut source)


        raise _coconut.NotImplementedError  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('3 left, right, x', {"left": 'T.Any', "right": 'T.Any', "x": 'Either[T.Any, T.Any]', "return": 'T.Any'})  #106 (line in Coconut source)
    def _either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("left" not in _coconut_match_kwargs):  #108 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #108 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #108 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #108 (line in Coconut source)
                        _coconut_match_check_0 = None  #108 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Left, 'Left', 1, ())  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                left = _coconut_match_set_name_left  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)

                return _coconut_tail_call_of(left)(x)  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("right" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_args[1]  #109 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #109 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #109 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_0 = True  #109 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #109 (line in Coconut source)
                        _coconut_match_check_0 = None  #109 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Right, 'Right', 1, ())  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                right = _coconut_match_set_name_right  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)

                return _coconut_tail_call_of(right)(x)  #109 (line in Coconut source)



        if not _coconut_match_check_0:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _either', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #106 (line in Coconut source)




def maybe(memo: T.Any) -> T.Any:  #112 (line in Coconut source)
    """
    maybe :: Memo a -> Memo (Maybe a)
    """  #115 (line in Coconut source)
    return lambda func: _coconut_lambda_partial(_maybe, unit(lambda _: func(nothing)), memo(_coconut_base_compose(Just, (func, 0, False))))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe)  #112 (line in Coconut source)


if TYPE_CHECKING:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def _maybe(none: T.Any, just: T.Any, x: Maybe[T.Any]) -> T.Any:  #119 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #119 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #119 (line in Coconut source)
                pass  #119 (line in Coconut source)
            else:  #119 (line in Coconut source)
                _coconut.match_must_be_total(x)  #119 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #121 (line in Coconut source)
            return none(())  #121 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #122 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #122 (line in Coconut source)
            return just(_coconut_case_x_2)  #122 (line in Coconut source)


        raise _coconut.NotImplementedError  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_match_params('3 none, just, x', {"none": 'T.Any', "just": 'T.Any', "x": 'Maybe[T.Any]', "return": 'T.Any'})  #119 (line in Coconut source)
    def _maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_1:  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("none" not in _coconut_match_kwargs):  #121 (line in Coconut source)
                _coconut_match_set_name_none = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #121 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_1 = True  #121 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #121 (line in Coconut source)
                        _coconut_match_check_1 = None  #121 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, Nothing, 'Nothing', 0, ())  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                none = _coconut_match_set_name_none  #121 (line in Coconut source)

                return _coconut_tail_call_of(none)(())  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("just" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                _coconut_match_set_name_just = _coconut_match_args[1]  #122 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #122 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #122 (line in Coconut source)
                        _coconut_match_check_1 = None  #122 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Just, 'Just', 1, ())  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                just = _coconut_match_set_name_just  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)

                return _coconut_tail_call_of(just)(x)  #122 (line in Coconut source)



        if not _coconut_match_check_1:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #119 (line in Coconut source)




class _Node(_coconut.NamedTuple("_Node", [("result", '_coconut.typing.Callable[[], T.Any]'), ("after", '_coconut.typing.Callable[[T.Any], _Node]')])):  #125 (line in Coconut source)
    """What a function gives for a list, and the nodes of the lists with one more element."""  #126 (line in Coconut source)


    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ('result', 'after')  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        result: _coconut.typing.Callable[[], T.Any]  #125 (line in Coconut source)
        after: _coconut.typing.Callable[[T.Any], _Node]  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result, after,) = _coconut.data_field_getters(2)  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result', 'after'))  #125 (line in Coconut source)

def _node(memo: T.Any, func: T.Any, limit: _coconut.typing.Optional[int], xs: T.Tuple[T.Any, ...]) -> _Node:  #129 (line in Coconut source)
    return _Node(  #130 (line in Coconut source)
        memoize()(lambda: func([*xs,])),  #131 (line in Coconut source)
        (memo if limit is None or len(xs) < limit else ident)(  #132 (line in Coconut source)
            lambda x: _node(memo, func, limit, (*xs, x))))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #129 (line in Coconut source)


def _lists(limit: _coconut.typing.Optional[int], memo: T.Any) -> T.Any:  #138 (line in Coconut source)
    def remember(func: T.Any) -> T.Any:  #139 (line in Coconut source)
        empty_list = _node(memo, func, limit, ())  #140 (line in Coconut source)
        return lambda xs: reduce(lambda node, x: node.after(x), xs, empty_list).result()  #141 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(remember, None, lambda: {"T": lambda: T})  #139 (line in Coconut source)


    return remember  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lists)  #138 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def list(memo: T.Any) -> T.Any:  #146 (line in Coconut source)
    """
    list :: Memo a -> Memo [a]
    -- from a way to remember the elements. func is given a list, whatever it's called with
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(_lists)(None, memo)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def boundedList(limit: int, memo: T.Any) -> T.Any:  #154 (line in Coconut source)
    """
    boundedList :: Int -> Memo a -> Memo [a]
    -- only remembers by the first few elements
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(_lists)(limit, memo)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundedList)  #154 (line in Coconut source)


def switch(pred: _coconut.typing.Callable[[T.Any], T.Any], yes: T.Any, no: T.Any) -> T.Any:  #162 (line in Coconut source)
    """
    switch :: (a -> Bool) -> Memo a -> Memo a -> Memo a
    -- one way for the values that pred is true of, and another for the rest
    """  #166 (line in Coconut source)

    def remember(func: T.Any) -> T.Any:  #168 (line in Coconut source)
        if_yes, if_no = yes(func), no(func)  #169 (line in Coconut source)
        return lambda x: if_yes(x) if pred(x) else if_no(x)  #170 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(remember, None, lambda: {"T": lambda: T})  #168 (line in Coconut source)


    return remember  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switch)  #162 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def arrayRange(limits: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #175 (line in Coconut source)
    """
    arrayRange :: Ix a => RangeMemo a
    -- only remembers the results for a range of arguments
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(switch)(_coconut_partial(inRange, limits), integral, ident)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayRange)  #175 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def unsafeArrayRange(limits: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #183 (line in Coconut source)
    """
    unsafeArrayRange :: Ix a => RangeMemo a
    -- for functions that are only called with arguments in the range
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(chunks)(const(integral), [limits,])  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeArrayRange)  #183 (line in Coconut source)


def chunks(memo: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Any, T.Any])], T.Any], ranges: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #191 (line in Coconut source)
    """
    chunks :: Ix a => RangeMemo a -> [(a, a)] -> Memo a
    -- a table for each range; an argument in none of them is an error
    """  #195 (line in Coconut source)

    def remember(func: T.Any) -> T.Any:  #197 (line in Coconut source)
        tables = [(limits, memo(limits)(func)) for limits in ranges]  #198 (line in Coconut source)
        return lambda x: _in_tables(tables, x)  #199 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(remember, None, lambda: {"T": lambda: T})  #197 (line in Coconut source)


    return remember  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunks)  #191 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def _in_tables(tables: T.Any, x: T.Any) -> T.Any:  #204 (line in Coconut source)
    for_x = [table for limits, table in tables if inRange(limits, x)]  #205 (line in Coconut source)
    if not for_x:  #206 (line in Coconut source)
        raise IndexError("Element not in table")  #207 (line in Coconut source)
    return _coconut_tail_call_of(for_x[0])(x)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_tables)  #204 (line in Coconut source)


__all__ = [  #211 (line in Coconut source)
    "Memo",  #212 (line in Coconut source)
    "wrap",  #213 (line in Coconut source)
    "memo2",  #214 (line in Coconut source)
    "memo3",  #215 (line in Coconut source)
    "bool",  #216 (line in Coconut source)
    "char",  #217 (line in Coconut source)
    "list",  #218 (line in Coconut source)
    "boundedList",  #219 (line in Coconut source)
    "either",  #220 (line in Coconut source)
    "maybe",  #221 (line in Coconut source)
    "unit",  #222 (line in Coconut source)
    "pair",  #223 (line in Coconut source)
    "enum",  #224 (line in Coconut source)
    "integral",  #225 (line in Coconut source)
    "bits",  #226 (line in Coconut source)
    "switch",  #227 (line in Coconut source)
    "RangeMemo",  #228 (line in Coconut source)
    "arrayRange",  #229 (line in Coconut source)
    "unsafeArrayRange",  #230 (line in Coconut source)
    "chunks"]  #231 (line in Coconut source)
