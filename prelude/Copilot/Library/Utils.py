#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6d677f94

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Copilot/Library/Utils.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Copilot.Library.Utils: folds and scans of a stream's next few values, and a few other
functions that are like the Prelude's for lists.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Copilot.Core import badUsage  #8 (line in Coconut source)
from prelude.Copilot.Language.Operators import drop  #9 (line in Coconut source)
from prelude.Copilot.Language.Operators import mux  #9 (line in Coconut source)
from prelude.Copilot.Language.Operators import Stream  #9 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U2b_U2b  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #12 (line in Coconut source)

def take(n: int, stream: Stream[_coconut_typevar_A_0]) -> T.List[Stream[_coconut_typevar_A_0]]:  #12 (line in Coconut source)
    """
    take :: (Integral a, Typed b) => a -> Stream b -> [Stream b]
    -- the stream, and the same from 1, 2, ... steps later
    """  #16 (line in Coconut source)
    return [drop(i, stream) for i in range(n)]  #17 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #12 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #20 (line in Coconut source)

def tails(stream: Stream[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[Stream[_coconut_typevar_A_1]]:  #20 (line in Coconut source)
    """
    tails :: Typed a => Stream a -> [Stream a]
    """  #23 (line in Coconut source)
    return (map)(lambda i: drop(i, stream), count())  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #20 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #27 (line in Coconut source)

def cycle(values: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> Stream[_coconut_typevar_A_2]:  #27 (line in Coconut source)
    """
    cycle :: Typed a => [a] -> Stream a
    """  #30 (line in Coconut source)
    stream: Stream[_coconut_typevar_A_2] = (_coconut_op_U2b_U2b)(values, (lambda: stream))  #31 (line in Coconut source)
    return stream  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycle)  #27 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #35 (line in Coconut source)

def nfoldl(  #35 (line in Coconut source)
    n: int,  #36 (line in Coconut source)
    func: _coconut.typing.Callable[[Stream[_coconut_typevar_A_3], Stream[_coconut_typevar_B_0]], Stream[_coconut_typevar_A_3]],  #37 (line in Coconut source)
    start: Stream[_coconut_typevar_A_3],  #38 (line in Coconut source)
    stream: Stream[_coconut_typevar_B_0]  #39 (line in Coconut source)
    ) -> Stream[_coconut_typevar_A_3]:  #40 (line in Coconut source)
    """
    nfoldl :: (Typed a, Typed b)
           => Int -> (Stream a -> Stream b -> Stream a) -> Stream a -> Stream b -> Stream a
    """  #44 (line in Coconut source)
    return nscanl(n, func, start, stream)[-1]  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfoldl)  #35 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #48 (line in Coconut source)

def nfoldl1(  #48 (line in Coconut source)
    n: int,  #49 (line in Coconut source)
    func: _coconut.typing.Callable[[Stream[_coconut_typevar_A_4], Stream[_coconut_typevar_A_4]], Stream[_coconut_typevar_A_4]],  #50 (line in Coconut source)
    stream: Stream[_coconut_typevar_A_4]  #51 (line in Coconut source)
    ) -> Stream[_coconut_typevar_A_4]:  #52 (line in Coconut source)
    """
    nfoldl1 :: Typed a => Int -> (Stream a -> Stream a -> Stream a) -> Stream a -> Stream a
    """  #55 (line in Coconut source)
    return nscanl1(n, func, stream)[-1]  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfoldl1)  #48 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #59 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #59 (line in Coconut source)

def nfoldr(  #59 (line in Coconut source)
    n: int,  #60 (line in Coconut source)
    func: _coconut.typing.Callable[[Stream[_coconut_typevar_A_5], Stream[_coconut_typevar_B_1]], Stream[_coconut_typevar_B_1]],  #61 (line in Coconut source)
    start: Stream[_coconut_typevar_B_1],  #62 (line in Coconut source)
    stream: Stream[_coconut_typevar_A_5]  #63 (line in Coconut source)
    ) -> Stream[_coconut_typevar_B_1]:  #64 (line in Coconut source)
    """
    nfoldr :: (Typed a, Typed b)
           => Int -> (Stream a -> Stream b -> Stream b) -> Stream b -> Stream a -> Stream b
    """  #68 (line in Coconut source)
    return nscanr(n, func, start, stream)[0]  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfoldr)  #59 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #72 (line in Coconut source)

def nfoldr1(  #72 (line in Coconut source)
    n: int,  #73 (line in Coconut source)
    func: _coconut.typing.Callable[[Stream[_coconut_typevar_A_6], Stream[_coconut_typevar_A_6]], Stream[_coconut_typevar_A_6]],  #74 (line in Coconut source)
    stream: Stream[_coconut_typevar_A_6]  #75 (line in Coconut source)
    ) -> Stream[_coconut_typevar_A_6]:  #76 (line in Coconut source)
    """
    nfoldr1 :: Typed a => Int -> (Stream a -> Stream a -> Stream a) -> Stream a -> Stream a
    """  #79 (line in Coconut source)
    return nscanr1(n, func, stream)[0]  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfoldr1)  #72 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #83 (line in Coconut source)

def nscanl(  #83 (line in Coconut source)
    n: int,  #84 (line in Coconut source)
    func: _coconut.typing.Callable[[Stream[_coconut_typevar_A_7], Stream[_coconut_typevar_B_2]], Stream[_coconut_typevar_A_7]],  #85 (line in Coconut source)
    start: Stream[_coconut_typevar_A_7],  #86 (line in Coconut source)
    stream: Stream[_coconut_typevar_B_2]  #87 (line in Coconut source)
    ) -> T.List[Stream[_coconut_typevar_A_7]]:  #88 (line in Coconut source)
    """
    nscanl :: (Typed a, Typed b)
           => Int -> (Stream a -> Stream b -> Stream a) -> Stream a -> Stream b -> [Stream a]
    """  #92 (line in Coconut source)
    return list(scan(T.cast(T.Any, func), take(n, stream), start))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nscanl)  #83 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #96 (line in Coconut source)

def nscanr(  #96 (line in Coconut source)
    n: int,  #97 (line in Coconut source)
    func: _coconut.typing.Callable[[Stream[_coconut_typevar_A_8], Stream[_coconut_typevar_B_3]], Stream[_coconut_typevar_B_3]],  #98 (line in Coconut source)
    start: Stream[_coconut_typevar_B_3],  #99 (line in Coconut source)
    stream: Stream[_coconut_typevar_A_8]  #100 (line in Coconut source)
    ) -> T.List[Stream[_coconut_typevar_B_3]]:  #101 (line in Coconut source)
    """
    nscanr :: Typed a
           => Int -> (Stream a -> Stream b -> Stream b) -> Stream b -> Stream a -> [Stream b]
    """  #105 (line in Coconut source)
    return list(scan(T.cast(T.Any, flip(func)), take(n, stream)[::-1], start))[::-1]  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nscanr)  #96 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #109 (line in Coconut source)

def nscanl1(  #109 (line in Coconut source)
    n: int,  #110 (line in Coconut source)
    func: _coconut.typing.Callable[[Stream[_coconut_typevar_A_9], Stream[_coconut_typevar_A_9]], Stream[_coconut_typevar_A_9]],  #111 (line in Coconut source)
    stream: Stream[_coconut_typevar_A_9]  #112 (line in Coconut source)
    ) -> T.List[Stream[_coconut_typevar_A_9]]:  #113 (line in Coconut source)
    """
    nscanl1 :: Typed a => Int -> (Stream a -> Stream a -> Stream a) -> Stream a -> [Stream a]
    """  #116 (line in Coconut source)
    return list(scan(func, _some(n, stream)))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nscanl1)  #109 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #120 (line in Coconut source)

def nscanr1(  #120 (line in Coconut source)
    n: int,  #121 (line in Coconut source)
    func: _coconut.typing.Callable[[Stream[_coconut_typevar_A_10], Stream[_coconut_typevar_A_10]], Stream[_coconut_typevar_A_10]],  #122 (line in Coconut source)
    stream: Stream[_coconut_typevar_A_10]  #123 (line in Coconut source)
    ) -> T.List[Stream[_coconut_typevar_A_10]]:  #124 (line in Coconut source)
    """
    nscanr1 :: Typed a => Int -> (Stream a -> Stream a -> Stream a) -> Stream a -> [Stream a]
    """  #127 (line in Coconut source)
    return list(scan(T.cast(T.Any, flip(func)), _some(n, stream)[::-1]))[::-1]  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nscanr1)  #120 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def _some(n: int, stream: Stream[_coconut_typevar_A_11]) -> T.List[Stream[_coconut_typevar_A_11]]:  #131 (line in Coconut source)
    if n > 0:  #132 (line in Coconut source)
        return _coconut_tail_call_of(take)(n, stream)  #132 (line in Coconut source)
    return _coconut_tail_call_of(badUsage)("this needs at least one value of a stream")  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some)  #131 (line in Coconut source)


def case_(predicates: _coconut.typing.Sequence[Stream[bool]], alternatives: _coconut.typing.Sequence[T.Any]) -> Stream[T.Any]:  #135 (line in Coconut source)
    """
    case' :: Typed a => [Stream Bool] -> [Stream a] -> Stream a
    -- the alternative of the first predicate that's true, or the last one
    """  #139 (line in Coconut source)
    if len(alternatives) != len(predicates) + 1:  #140 (line in Coconut source)
        badUsage(  #141 (line in Coconut source)
            "in case_: there has to be one more alternative than there are predicates")  #142 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_lambda_0 = (lambda rest, _coconut_lambda_arg_1: ([(mux(test, x, rest)) for [test, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #145 (line in Coconut source)
    else:  #144 (line in Coconut source)
        @_coconut_tco  #144 (line in Coconut source)
        @_coconut_match_params('2 rest, _coconut_match_arg_1')  #144 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #144 (line in Coconut source)
                _coconut_match_set_name_test = _coconut.unmatched  #144 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #144 (line in Coconut source)
                rest = _coconut.unmatched  #145 (line in Coconut source)
                test = _coconut.unmatched  #145 (line in Coconut source)
                x = _coconut.unmatched  #145 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rest" not in _coconut_match_kwargs)):  #144 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (rest, (test, x))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_args[0]  #144 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[1]  #144 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #144 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (rest, (test, x))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
            _coconut_match_set_name_test = _coconut_match_temp_0[0]  #144 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #144 (line in Coconut source)
            if _coconut_match_kwargs:  #144 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (rest, (test, x))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #144 (line in Coconut source)
            test = _coconut_match_set_name_test  #144 (line in Coconut source)
            x = _coconut_match_set_name_x  #144 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #144 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (rest, (test, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
            return _coconut_tail_call_of(mux)(test, x, rest)  #145 (line in Coconut source)

    return reduce(  #144 (line in Coconut source)
        (((lambda rest, _coconut_lambda_arg_1: ([(mux(test, x, rest)) for [test, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #145 (line in Coconut source)
        list(zip(predicates, alternatives))[::-1],  #146 (line in Coconut source)
        alternatives[-1])  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(case_)  #135 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def select(streams: _coconut.typing.Sequence[Stream[_coconut_typevar_A_12]], n: Stream[T.Any]) -> Stream[_coconut_typevar_A_12]:  #151 (line in Coconut source)
    """
    (!!!) :: (Typed a, Eq b, Num b, Typed b) => [Stream a] -> Stream b -> Stream a
    -- the stream that a stream of numbers says, or the last one if there are fewer
    """  #155 (line in Coconut source)
    if not streams:  #156 (line in Coconut source)
        badUsage("indexing the empty list isn't defined")  #157 (line in Coconut source)
    return _coconut_tail_call_of(case_)([n == i for i in range(len(streams) - 1)], streams)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #151 (line in Coconut source)


__all__ = [  #161 (line in Coconut source)
    "case_",  #162 (line in Coconut source)
    "cycle",  #163 (line in Coconut source)
    "nfoldl",  #164 (line in Coconut source)
    "nfoldl1",  #165 (line in Coconut source)
    "nfoldr",  #166 (line in Coconut source)
    "nfoldr1",  #167 (line in Coconut source)
    "nscanl",  #168 (line in Coconut source)
    "nscanl1",  #169 (line in Coconut source)
    "nscanr",  #170 (line in Coconut source)
    "nscanr1",  #171 (line in Coconut source)
    "select",  #172 (line in Coconut source)
    "tails",  #173 (line in Coconut source)
    "take"]  #174 (line in Coconut source)
