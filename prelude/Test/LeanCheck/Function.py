#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x84a2437a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/LeanCheck/Function.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.LeanCheck.Function: functions as arguments of properties. tiers(A -> B)
has them, as tables of what they give for some values of A, and a result for
the rest; and they're shown as the tables that they are:

    check(def (p: int -> bool, xs: T.List[int]) => list(filter(p, xs)) == xs)

prints

    *** Failed! Falsifiable (after 3 tests):
    \\_ -> False
    [0]

showFunction shows any other function whose parameters' types are annotated in
the same way.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

from prelude.base.show import show  #20 (line in Coconut source)
from prelude.base.types import Ordering  #21 (line in Coconut source)
from prelude.base.types import LT  #21 (line in Coconut source)
from prelude.base.types import EQ  #21 (line in Coconut source)
from prelude.base.types import GT  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Test.LeanCheck.Core import Tiered  #22 (line in Coconut source)
from prelude.Test.LeanCheck.Core import _arguments_of  #22 (line in Coconut source)
from prelude.Test.LeanCheck.Core import asTiers  #22 (line in Coconut source)
from prelude.Test.LeanCheck.Core import choicesWith  #22 (line in Coconut source)
from prelude.Test.LeanCheck.Core import concatMapT  #22 (line in Coconut source)
from prelude.Test.LeanCheck.Core import cons0  #22 (line in Coconut source)
from prelude.Test.LeanCheck.Core import flattenT  #22 (line in Coconut source)
from prelude.Test.LeanCheck.Core import list_  #22 (line in Coconut source)
from prelude.Test.LeanCheck.Core import mapT  #22 (line in Coconut source)
from prelude.Test.LeanCheck.Core import products  #22 (line in Coconut source)
from prelude.Test.LeanCheck.Core import setsOf  #22 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tiers  #22 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tiersFrom  #22 (line in Coconut source)
from prelude.Test.SmallCheck.Series import _call  #37 (line in Coconut source)
from prelude.typevars import Ta  #38 (line in Coconut source)
from prelude.typevars import Tb  #38 (line in Coconut source)




# Listing functions:


class Fn():  #47 (line in Coconut source)
    """
    A function that tiers((A, B) -> C) gives. It can be called like any other, and shown.
    """  #50 (line in Coconut source)

    def __init__(self, func: T.Any, types: T.List[T.Any]) -> None:  #52 (line in Coconut source)
        self._func = func  # NOQA (setting a field)  #53 (line in Coconut source)
        self.types = types  # NOQA (setting a field)  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __call__(self, *args: T.Any) -> T.Any:  #56 (line in Coconut source)
        return _coconut_tail_call_of(_call)(  #56 (line in Coconut source)
            self._func, args[:len(self.types)])  #57 (line in Coconut source)


    def __argumentTypes__(self) -> T.List[T.Any]:  #60 (line in Coconut source)
        return self.types  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __show__(self) -> str:  #62 (line in Coconut source)
        return _coconut_tail_call_of(showFunction)(8, self)  #62 (line in Coconut source)


    def __repr__(self) -> str:  #64 (line in Coconut source)
        return f"<{showFunctionLine(3, self)}>"  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #64 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def functions(params: T.List[T.Any], result: T.Any) -> Tiered[T.Any]:  #67 (line in Coconut source)
    """
    functions(params, result) is the functions that take params: what
    tiers((A, B) -> C) is.
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(mapT)(  #72 (line in Coconut source)
        (lambda func: Fn(func, params)),  #73 (line in Coconut source)
        reduce(lambda found, tp: (_coconut_op_U2d_U2d_U3e_U3e)(tiers(tp), found), reversed(params), tiers(result)))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(functions)  #67 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _coconut_op_U2d_U2d_U3e_U3e(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[Ta]], yss: _coconut.typing.Iterable[_coconut.typing.Iterable[Tb]]) -> Tiered[_coconut.typing.Callable[[Ta], Tb]]:  #78 (line in Coconut source)
    """
    (-->>) :: Eq a => [[a]] -> [[b]] -> [[a->b]]
    -- the functions from some values to others, each of which takes one
    --  argument
    """  #83 (line in Coconut source)
    _coconut_where_all_xs_0 = [*flattenT(xss),] if finite(xss) else []  #96 (line in Coconut source)


    if TYPE_CHECKING:  #84 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(mapT((lambda pairs: _coconut_partial(_mutated, const(r), pairs)), exceptionPairs(xss, rest))) for  #91 (line in Coconut source)
                [r, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #90 (line in Coconut source)
    else:  #84 (line in Coconut source)
        @_coconut_tco  #84 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #84 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #84 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #84 (line in Coconut source)
                r = _coconut.unmatched  #84 (line in Coconut source)
                rest = _coconut.unmatched  #84 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #84 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, rest))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #84 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #84 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, rest))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_0[0]  #84 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #84 (line in Coconut source)
            if _coconut_match_kwargs:  #84 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, rest))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
            r = _coconut_match_set_name_r  #84 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #84 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #84 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)
            return _coconut_tail_call_of(mapT)((lambda pairs: _coconut_partial(_mutated, const(r), pairs)), exceptionPairs(xss, rest))  #91 (line in Coconut source)

    if finite(xss):  #88 (line in Coconut source)
        return _coconut_tail_call_of(mapT)((lambda ys: _coconut_partial(_mutated, _undefined, [*zip(_coconut_where_all_xs_0, ys),])),  #86 (line in Coconut source)
                products((yss for _ in _coconut_where_all_xs_0)))  #87 (line in Coconut source)
    return _coconut_tail_call_of(concatMapT)(  #89 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(mapT(  #90 (line in Coconut source)
                (lambda pairs: _coconut_partial(_mutated, const(r), pairs)), exceptionPairs(xss, rest))) for  #91 (line in Coconut source)
            [r, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #90 (line in Coconut source)
            choicesWith((_coconut_comma_op), yss))  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U2d_U3e_U3e)  #78 (line in Coconut source)


def _undefined(x: T.Any) -> T.Any:  #99 (line in Coconut source)
    raise ValueError(f"a function was called with {x!r}, which isn't of its type")  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_undefined)  #99 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _mutated(otherwise: T.Any, pairs: _coconut.typing.Sequence[T.Any], x: T.Any) -> T.Any:  #103 (line in Coconut source)
    """A function that's different for some arguments."""  #104 (line in Coconut source)
    _coconut_where_found_0 = [y for x2, y in pairs if x2 == x]  #106 (line in Coconut source)


    if _coconut_where_found_0:  #105 (line in Coconut source)
        return _coconut_where_found_0[0]  #105 (line in Coconut source)
    return _coconut_tail_call_of(otherwise)(x)  #105 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mutated)  #103 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #109 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def exceptionPairs(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_0]], yss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_B_0]]) -> Tiered[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_B_0])]]:  #109 (line in Coconut source)
    """
    exceptionPairs :: [[a]] -> [[b]] -> [[ [(a,b)] ]]
    -- results for some of the values, but not all
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(concatMapT)(  #114 (line in Coconut source)
        (lambda keys: mapT((lambda ys: [*zip(keys, ys),]), products((yss for _ in keys)))),  #115 (line in Coconut source)
        _but_last(setsOf(xss)))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptionPairs)  #109 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _but_last(xss: Tiered[T.Any]) -> Tiered[T.Any]:  #120 (line in Coconut source)
    return _coconut_tail_call_of(tiersFrom)(lambda n: None if xss.at(n + 1) is None else xss.at(n))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_but_last)  #120 (line in Coconut source)


def finite(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> bool:  #124 (line in Coconut source)
    """
    finite :: [[a]] -> Bool
    -- whether there are at most 12 values, in at most 60 tiers
    """  #128 (line in Coconut source)
    return len(tuple(_coconut_iter_getitem(flatten(_coconut_iter_getitem(iter(asTiers(xss)), _coconut.slice(None, 60))), _coconut.slice(None, 13)))) <= 12  #129 (line in Coconut source)


# Comparing functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finite)  #124 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _maybe(thunk: _coconut.typing.Callable[[], T.Any]) -> Maybe[T.Any]:  #135 (line in Coconut source)
    _coconut_where_got_0 = safe_call(thunk)  #138 (line in Coconut source)


    if _coconut_where_got_0.error is None:  #136 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_got_0.result)  #136 (line in Coconut source)
    return nothing  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #135 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #141 (line in Coconut source)

def funToList(func: _coconut.typing.Callable[..., _coconut_typevar_A_1]) -> T.Iterator[_coconut_typevar_A_1]:  #141 (line in Coconut source)
    """
    funToList :: Listable a => (a -> b) -> [b]
    -- what a function gives for each value of its argument's type
    """  #145 (line in Coconut source)
    return map(func, _arguments(func))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(funToList)  #141 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #149 (line in Coconut source)

def funToListMaybe(func: _coconut.typing.Callable[..., _coconut_typevar_A_2]) -> T.Iterator[Maybe[_coconut_typevar_A_2]]:  #149 (line in Coconut source)
    """
    funToListMaybe :: Listable a => (a -> b) -> [Maybe b]
    -- as funToList, with Nothing where the function raises an error
    """  #153 (line in Coconut source)
    return (_maybe(lambda: func(x)) for x in _arguments(func))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(funToListMaybe)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _arguments(func: T.Any) -> T.Iterator[T.Any]:  #157 (line in Coconut source)
    return _coconut_tail_call_of(list_)(_arguments_of(func)[0])  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arguments)  #157 (line in Coconut source)


def areEqualFor(n: int, f: _coconut.typing.Callable[..., T.Any], g: _coconut.typing.Callable[..., T.Any]) -> bool:  #161 (line in Coconut source)
    """
    areEqualFor :: (Listable a, Eq b) => Int -> (a -> b) -> (a -> b) -> Bool
    -- whether two functions give the same for the first n values
    """  #165 (line in Coconut source)
    return _first_results(n, f) == _first_results(n, g)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(areEqualFor)  #161 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def compareFor(n: int, f: _coconut.typing.Callable[..., T.Any], g: _coconut.typing.Callable[..., T.Any]) -> Ordering:  #169 (line in Coconut source)
    """
    compareFor :: (Listable a, Ord b) => Int -> (a -> b) -> (a -> b) -> Ordering
    """  #172 (line in Coconut source)
    _coconut_where_left_0, _coconut_where_right_0 = (_first_results(n, func) for func in (f, g))  #174 (line in Coconut source)


    if _coconut_where_left_0 == _coconut_where_right_0:  #173 (line in Coconut source)
        return _coconut_tail_call_of(EQ)()  #173 (line in Coconut source)
    if _coconut_where_left_0 < _coconut_where_right_0:  #173 (line in Coconut source)
        return _coconut_tail_call_of(LT)()  #173 (line in Coconut source)
    return _coconut_tail_call_of(GT)()  #173 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareFor)  #169 (line in Coconut source)


def _first_results(n: int, func: T.Any) -> T.List[T.Any]:  #177 (line in Coconut source)
    return [*_coconut_iter_getitem(funToListMaybe(func), _coconut.slice(None, n)),]  #177 (line in Coconut source)


# Showing functions:


#: type Binding = ([String], Maybe String)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_results)  #177 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    Binding = _coconut.TypeAliasType("Binding", '(_coconut.typing.Tuple[T.List[str], Maybe[str]])')  # type: _coconut.typing.TypeAlias  #184 (line in Coconut source)
else:  #184 (line in Coconut source)
    Binding = _coconut_type_alias('Binding', '(_coconut.typing.Tuple[T.List[str], Maybe[str]])', _coconut.globals())  #184 (line in Coconut source)



@_coconut_tco  #187 (line in Coconut source)
def bindings(func: T.Any) -> T.Iterator[Binding]:  #187 (line in Coconut source)
    """
    bindings :: ShowFunction a => a -> [Binding]
    -- the arguments and results of a function, as they're shown, or Nothing
    --  for a result that's an error
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(flattenT)(_bindtiers(func))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindings)  #187 (line in Coconut source)


if TYPE_CHECKING:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def _bindtiers(x: T.Any) -> Tiered[T.Any]:  #196 (line in Coconut source)

        func = x  #198 (line in Coconut source)
        if callable(func) and not (_coconut.isinstance)(func, type):  #198 (line in Coconut source)
            return concatMapT(  #198 (line in Coconut source)
                (lambda args: _bound([show(x) for x in args], safe_call(func, *args))),  #199 (line in Coconut source)
                products(map(tiers, _arguments_of(func))))  #200 (line in Coconut source)
        return cons0(([], _maybe(lambda: show(x))))  #202 (line in Coconut source)


else:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Tiered[T.Any]'})  #196 (line in Coconut source)
    def _bindtiers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #196 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #196 (line in Coconut source)
        if not _coconut_match_check_0:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #198 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_1  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_0 = True  #198 (line in Coconut source)
            if _coconut_match_check_0:  #198 (line in Coconut source)
                func = _coconut_match_set_name_func  #198 (line in Coconut source)
                if callable(func) and not (_coconut.isinstance)(func, type):  #198 (line in Coconut source)

                    return _coconut_tail_call_of(concatMapT)(  #198 (line in Coconut source)
                        (lambda args: _bound([show(x) for x in args], safe_call(func, *args))),  #199 (line in Coconut source)
                        products(map(tiers, _arguments_of(func))))  #200 (line in Coconut source)
                else:  #198 (line in Coconut source)
                    _coconut_match_check_0 = False  #198 (line in Coconut source)

        if not _coconut_match_check_0:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #202 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_0 = True  #202 (line in Coconut source)
            if _coconut_match_check_0:  #202 (line in Coconut source)
                x = _coconut_match_set_name_x  #202 (line in Coconut source)

                return _coconut_tail_call_of(cons0)(([], _maybe(lambda: show(x))))  #202 (line in Coconut source)



        if _coconut_match_check_0 is False:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bindtiers', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)




if TYPE_CHECKING:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def _bound(args: T.List[str], got: T.Any) -> Tiered[T.Any]:  #205 (line in Coconut source)

        _coconut_case_got_0 = got  #207 (line in Coconut source)
        if _coconut_case_got_0.error is not None:  #207 (line in Coconut source)
            return cons0((args, nothing))  #207 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((args + more, shown)) for [more, shown] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #209 (line in Coconut source)
        else:  #208 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #208 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)
                if TYPE_CHECKING:  #208 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut.unmatched  #208 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut.unmatched  #208 (line in Coconut source)
                    more = _coconut.unmatched  #209 (line in Coconut source)
                    shown = _coconut.unmatched  #209 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #208 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((more, shown))', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #208 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #208 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((more, shown))', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_match_temp_3[0]  #208 (line in Coconut source)
                _coconut_match_set_name_shown = _coconut_match_temp_3[1]  #208 (line in Coconut source)
                if _coconut_match_kwargs:  #208 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((more, shown))', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)
                more = _coconut_match_set_name_more  #208 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #208 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #208 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((more, shown))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #208 (line in Coconut source)
                return (args + more, shown)  #209 (line in Coconut source)

        return mapT(  #208 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((args + more, shown)) for [more, shown] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), _bindtiers(got.result))  #209 (line in Coconut source)


else:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    @_coconut_match_params('0 args, got', {"args": 'T.List[str]', "got": 'T.Any', "return": 'Tiered[T.Any]'})  #205 (line in Coconut source)
    def _bound(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #205 (line in Coconut source)
        if not _coconut_match_check_1:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("got" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("args")  #207 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("got")  #207 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_4  #207 (line in Coconut source)
                _coconut_match_set_name_got = _coconut_match_temp_5  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_1 = True  #207 (line in Coconut source)
            if _coconut_match_check_1:  #207 (line in Coconut source)
                args = _coconut_match_set_name_args  #207 (line in Coconut source)
                got = _coconut_match_set_name_got  #207 (line in Coconut source)
                if got.error is not None:  #207 (line in Coconut source)

                    return _coconut_tail_call_of(cons0)((args, nothing))  #207 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    _coconut_match_check_1 = False  #207 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("got" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("args")  #208 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("got")  #208 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_6  #208 (line in Coconut source)
                _coconut_match_set_name_got = _coconut_match_temp_7  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                args = _coconut_match_set_name_args  #208 (line in Coconut source)
                got = _coconut_match_set_name_got  #208 (line in Coconut source)

                if TYPE_CHECKING:  #208 (line in Coconut source)
                    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((args + more, shown)) for [more, shown] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #209 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #208 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)
                        if TYPE_CHECKING:  #208 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut.unmatched  #208 (line in Coconut source)
                            _coconut_match_set_name_shown = _coconut.unmatched  #208 (line in Coconut source)
                            more = _coconut.unmatched  #209 (line in Coconut source)
                            shown = _coconut.unmatched  #209 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #208 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((more, shown))', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[0]  #208 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #208 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((more, shown))', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_3[0]  #208 (line in Coconut source)
                        _coconut_match_set_name_shown = _coconut_match_temp_3[1]  #208 (line in Coconut source)
                        if _coconut_match_kwargs:  #208 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((more, shown))', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)
                        more = _coconut_match_set_name_more  #208 (line in Coconut source)
                        shown = _coconut_match_set_name_shown  #208 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #208 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((more, shown))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #208 (line in Coconut source)
                        return (args + more, shown)  #209 (line in Coconut source)

                return _coconut_tail_call_of(mapT)(  #208 (line in Coconut source)
                    (((lambda _coconut_lambda_arg_0: ([((args + more, shown)) for [more, shown] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), _bindtiers(got.result))  #209 (line in Coconut source)



        if _coconut_match_check_1 is False:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bound', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)




@_coconut_tco  #213 (line in Coconut source)
def showFunction(n: int, func: T.Any) -> str:  #213 (line in Coconut source)
    """
    showFunction :: ShowFunction a => Int -> a -> String
    -- a function as a case expression in Haskell, with up to n cases
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(_shown)(False, n, func)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFunction)  #213 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def showFunctionLine(n: int, func: T.Any) -> str:  #221 (line in Coconut source)
    """
    showFunctionLine :: ShowFunction a => Int -> a -> String
    -- showFunction on one line
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(_shown)(True, n, func)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFunctionLine)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _shown(one_line: bool, n: int, func: T.Any) -> str:  #229 (line in Coconut source)
    return _coconut_tail_call_of(_shown_bindings)(one_line, n, n * n + 1, [*_coconut_iter_getitem(bindings(func), _coconut.slice(None, n * n + 1)),])  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #229 (line in Coconut source)


if TYPE_CHECKING:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    def _shown_bindings(one_line: bool, n: int, limit: int, found: T.List[Binding]) -> str:  #233 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #235 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 1 and _coconut.bool():  #235 (line in Coconut source)
            _coconut_case_item_0 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #235 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #235 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #235 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #235 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #235 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 0  #235 (line in Coconut source)
            _coconut_case_r_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #235 (line in Coconut source)
            return _result(_coconut_case_r_0)  #235 (line in Coconut source)
        if found and all((r == found[0][1] for _, r in found)):  #236 (line in Coconut source)
            return "\\" + " ".join(["_" for _ in found[0][0]]) + " -> " + _result(found[0][1])  #237 (line in Coconut source)
        _coconut_where_names_0, _coconut_where_used_0 = _clarified(_described(n, found))  #245 (line in Coconut source)
        _coconut_where_intro_0 = "\\" + " ".join(_coconut_where_names_0) + " -> "  #246 (line in Coconut source)
        _coconut_where_shown_0 = [f"{_tuple(args)} -> {r.x}" for args, r in _coconut_where_used_0 if (isinstance)(r, Just)]  #247 (line in Coconut source)
        _coconut_where_cases_0 = _coconut_where_shown_0[:n] + (["...",] if len(_coconut_where_used_0) >= limit or len(_coconut_where_shown_0) > n else [])  #248 (line in Coconut source)


        return _coconut_where_intro_0 + (  #238 (line in Coconut source)
            "undefined" if all((r == nothing for _, r in found))  #239 (line in Coconut source)
            else f"case {_tuple((name for name in _coconut_where_names_0 if name != '_'))} of"  #240 (line in Coconut source)
            + (" " + "; ".join(_coconut_where_cases_0) if one_line else "\n" + "".join(  #241 (line in Coconut source)
                [" " * len(_coconut_where_intro_0) + case_ + "\n" for case_ in _coconut_where_cases_0])))  #242 (line in Coconut source)

else:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    @_coconut_match_params('0 one_line, n, limit, found', {"one_line": 'bool', "n": 'int', "limit": 'int', "found": 'T.List[Binding]', "return": 'str'})  #233 (line in Coconut source)
    def _shown_bindings(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #233 (line in Coconut source)
        if not _coconut_match_check_2:  #235 (line in Coconut source)
            if _coconut_match_args_len == 4:  #235 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3]  #235 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 1):  #235 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8[0]  #235 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2):  #235 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #235 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_9[1]  #235 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 0):  #235 (line in Coconut source)
                            if not _coconut_match_kwargs:  #235 (line in Coconut source)
                                _coconut_match_check_2 = True  #235 (line in Coconut source)
            if _coconut_match_check_2:  #235 (line in Coconut source)
                r = _coconut_match_set_name_r  #235 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #235 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, _, [([], r)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #235 (line in Coconut source)

                return _coconut_tail_call_of(_result)(r)  #235 (line in Coconut source)

        if not _coconut_match_check_2:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("found" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found")  #236 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_11  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_2 = True  #236 (line in Coconut source)
            if _coconut_match_check_2:  #236 (line in Coconut source)
                found = _coconut_match_set_name_found  #236 (line in Coconut source)
                if found and all((r == found[0][1] for _, r in found)):  #236 (line in Coconut source)

                    return "\\" + " ".join(["_" for _ in found[0][0]]) + " -> " + _result(found[0][1])  #237 (line in Coconut source)
                else:  #236 (line in Coconut source)
                    _coconut_match_check_2 = False  #236 (line in Coconut source)

        if not _coconut_match_check_2:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #238 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("one_line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("limit" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("found" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("one_line")  #238 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #238 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("limit")  #238 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found")  #238 (line in Coconut source)
                _coconut_match_set_name_one_line = _coconut_match_temp_12  #238 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_13  #238 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_temp_14  #238 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_15  #238 (line in Coconut source)
                if not _coconut_match_kwargs:  #238 (line in Coconut source)
                    _coconut_match_check_2 = True  #238 (line in Coconut source)
            if _coconut_match_check_2:  #238 (line in Coconut source)
                one_line = _coconut_match_set_name_one_line  #238 (line in Coconut source)
                n = _coconut_match_set_name_n  #238 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #238 (line in Coconut source)
                found = _coconut_match_set_name_found  #238 (line in Coconut source)

                _coconut_where_names_0, _coconut_where_used_0 = _clarified(_described(n, found))  #245 (line in Coconut source)
                _coconut_where_intro_0 = "\\" + " ".join(_coconut_where_names_0) + " -> "  #246 (line in Coconut source)
                _coconut_where_shown_0 = [f"{_tuple(args)} -> {r.x}" for args, r in _coconut_where_used_0 if (isinstance)(r, Just)]  #247 (line in Coconut source)
                _coconut_where_cases_0 = _coconut_where_shown_0[:n] + (["...",] if len(_coconut_where_used_0) >= limit or len(_coconut_where_shown_0) > n else [])  #248 (line in Coconut source)


                return _coconut_where_intro_0 + ("undefined" if all((r == nothing for _, r in found))  #239 (line in Coconut source)
                    else f"case {_tuple((name for name in _coconut_where_names_0 if name != '_'))} of"  #240 (line in Coconut source)
                    + (" " + "; ".join(_coconut_where_cases_0) if one_line else "\n" + "".join(  #241 (line in Coconut source)
                        [" " * len(_coconut_where_intro_0) + case_ + "\n" for case_ in _coconut_where_cases_0])))  #242 (line in Coconut source)


        if _coconut_match_check_2 is False:  #233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_bindings', _coconut_match_args, _coconut_match_kwargs)  #233 (line in Coconut source)




def _result(r: Maybe[str]) -> str:  #251 (line in Coconut source)
    return r.x if (isinstance)(r, Just) else "undefined"  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #251 (line in Coconut source)


def _tuple(args: _coconut.typing.Iterable[str]) -> str:  #254 (line in Coconut source)
    _coconut_where_shown_1 = tuple(args)  #259 (line in Coconut source)


    return (_coconut_where_shown_1[0] if len(_coconut_where_shown_1) == 1  #255 (line in Coconut source)
        else "_" if all((arg == "_" for arg in _coconut_where_shown_1))  #256 (line in Coconut source)
        else f"({','.join(_coconut_where_shown_1)})")  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple)  #254 (line in Coconut source)


def _clarified(found: T.List[Binding]) -> (_coconut.typing.Tuple[T.List[str], T.List[Binding]]):  #262 (line in Coconut source)
    """Names for the arguments that matter, and the bindings of only those."""  #263 (line in Coconut source)
    _coconut_where_matter_0 = [any((arg != "_" for arg in column)) for column in zip(*map(_coconut.operator.itemgetter((0)), found))]  #268 (line in Coconut source)


    return (  #264 (line in Coconut source)
        [name if used else "_" for name, used in zip(_names(), _coconut_where_matter_0)],  #265 (line in Coconut source)
        [([arg for arg, used in zip(args, _coconut_where_matter_0) if used], r) for args, r in found])  #266 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clarified)  #262 (line in Coconut source)


def _names() -> T.Iterator[str]:  #271 (line in Coconut source)
    """x, y, z, w, x', y', …"""  #272 (line in Coconut source)
    return (name + "'" * primes for primes in count() for name in "xyzw")  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #271 (line in Coconut source)


def _described(n: int, found: T.List[Binding]) -> T.List[Binding]:  #276 (line in Coconut source)
    """
    Fewer bindings that say the same, with _ for arguments that don't matter, if there are at
    most n that way.
    """  #280 (line in Coconut source)
    _coconut_where_by_result_0 = {r: [b for b in found if b[1] == r] for _, r in found}  #282 (line in Coconut source)
    _coconut_where_fewest_0 = min(  #283 (line in Coconut source)
        found,  #284 (line in Coconut source)
        _explained(found),  #285 (line in Coconut source)
        _explained([*flatten(sorted(_coconut_where_by_result_0.values(), key=len)),]),  #286 (line in Coconut source)
        key=len)  #287 (line in Coconut source)


    return (_coconut_where_fewest_0 if len(_coconut_where_fewest_0) <= n else found)  #281 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #276 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def explainedBindings(n: int, func: T.Any) -> T.List[Binding]:  #291 (line in Coconut source)
    """
    explainedBindings :: ShowFunction a => Int -> a -> [Binding]
    -- the first n bindings as patterns, with _ for arguments that don't
    --  matter, of which the first that matches counts
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(_explained)([*_coconut_iter_getitem(bindings(func), _coconut.slice(None, n)),])  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explainedBindings)  #291 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def _explained(found: T.List[Binding]) -> T.List[Binding]:  #300 (line in Coconut source)
    return _coconut_tail_call_of(_explain)((), tuple(found))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_explained)  #300 (line in Coconut source)


if TYPE_CHECKING:  #304 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    def _explain(done: _coconut.typing.Sequence[Binding], left: T.Tuple[Binding, ...]) -> T.List[Binding]:  #304 (line in Coconut source)
        """Patterns for bindings that are left, after the patterns that are done."""  #304 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((left,)))  #307 (line in Coconut source)
        if _coconut.isinstance(left, _coconut.abc.Sequence) and _coconut.len(left) == 0:  #307 (line in Coconut source)
            return [*done,]  #307 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((left,)))  #308 (line in Coconut source)
        if _coconut.isinstance(left, _coconut.abc.Sequence) and _coconut.len(left) >= 1 and _coconut.bool():  #308 (line in Coconut source)
            _coconut_case_item_2 = left[0]  # pyright: ignore[reportGeneralTypeIssues]  #308 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #308 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #308 (line in Coconut source)
            args = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #308 (line in Coconut source)
            r = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #308 (line in Coconut source)
            rest = _coconut.tuple(left)[1:]  #308 (line in Coconut source)
            _coconut_where_fitting_0 = [  #312 (line in Coconut source)
                (pattern, r)  #313 (line in Coconut source)
                for pattern in _generalizations(args)  #314 (line in Coconut source)
                if all((r2 == r for args2, r2 in rest if _matches(pattern, args2)))]  #315 (line in Coconut source)
            _coconut_where_general_0 = tuple(reversed(_without_covered(_coconut_where_fitting_0)))  #317 (line in Coconut source)


            return _explain(  #308 (line in Coconut source)
                (*done, *_coconut_where_general_0),  #309 (line in Coconut source)
                tuple((b for b in rest if not any((_covers(g, b) for g in _coconut_where_general_0)))))  #310 (line in Coconut source)

        raise _coconut.NotImplementedError  #304 (line in Coconut source)
else:  #304 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    @_coconut_match_params('2 done, left', {"done": '_coconut.typing.Sequence[Binding]', "left": 'T.Tuple[Binding, ...]', "return": 'T.List[Binding]'})  #304 (line in Coconut source)
    def _explain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #304 (line in Coconut source)
        """Patterns for bindings that are left, after the patterns that are done."""  #304 (line in Coconut source)
        while True:  #304 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #304 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #304 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #304 (line in Coconut source)
            if not _coconut_match_check_3:  #307 (line in Coconut source)
                if not TYPE_CHECKING:  #307 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #307 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #307 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #307 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_args[0]  #307 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_args[1]  #307 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 0):  #307 (line in Coconut source)
                            if not _coconut_match_kwargs:  #307 (line in Coconut source)
                                _coconut_match_check_3 = True  #307 (line in Coconut source)
                    if _coconut_match_check_3:  #307 (line in Coconut source)
                        done = _coconut_match_set_name_done  #307 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #307 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(done, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #307 (line in Coconut source)

                        return [*done,]  #307 (line in Coconut source)

            if not _coconut_match_check_3:  #308 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #308 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #308 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_args[0]  #308 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[1]  #308 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) >= 1):  #308 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_17[0]  #308 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2):  #308 (line in Coconut source)
                                _coconut_match_set_name_args = _coconut_match_temp_18[0]  #308 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_18[1]  #308 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut.tuple(_coconut_match_temp_17)[1:]  #308 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_19  #308 (line in Coconut source)
                                if not _coconut_match_kwargs:  #308 (line in Coconut source)
                                    _coconut_match_check_3 = True  #308 (line in Coconut source)
                    if _coconut_match_check_3:  #308 (line in Coconut source)
                        done = _coconut_match_set_name_done  #308 (line in Coconut source)
                        args = _coconut_match_set_name_args  #308 (line in Coconut source)
                        r = _coconut_match_set_name_r  #308 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #308 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #308 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(done, ((args, r),) + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)

                        _coconut_where_fitting_0 = [(pattern, r)  #313 (line in Coconut source)
                            for pattern in _generalizations(args)  #314 (line in Coconut source)
                            if all((r2 == r for args2, r2 in rest if _matches(pattern, args2)))]  #315 (line in Coconut source)
                        _coconut_where_general_0 = tuple(reversed(_without_covered(_coconut_where_fitting_0)))  #317 (line in Coconut source)


                        try:  #308 (line in Coconut source)
                            _coconut_tre_check_0 = _explain is _coconut_recursive_func_0  #308 (line in Coconut source)
                        except _coconut.NameError:  #308 (line in Coconut source)
                            _coconut_tre_check_0 = False  #308 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #308 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = ((*done, *_coconut_where_general_0),  #308 (line in Coconut source)
                                tuple((b for b in rest if not any((_covers(g, b) for g in _coconut_where_general_0)))),), {}  #310 (line in Coconut source)
                            continue  #308 (line in Coconut source)
                        else:  #308 (line in Coconut source)
                            return _coconut_tail_call_of(_explain)((*done, *_coconut_where_general_0),  #308 (line in Coconut source)
                                tuple((b for b in rest if not any((_covers(g, b) for g in _coconut_where_general_0)))))  #310 (line in Coconut source)



            if _coconut_match_check_3 is False:  #304 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _explain', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
            return None  #304 (line in Coconut source)

    _coconut_recursive_func_0 = _explain  #304 (line in Coconut source)



def _generalizations(args: T.List[str]) -> T.List[T.List[str]]:  #320 (line in Coconut source)
    """The patterns that match these arguments, most general first."""  #321 (line in Coconut source)
    return [  #322 (line in Coconut source)
        [*pattern,]  #323 (line in Coconut source)
        for pattern in cartesian_product(*(("_", arg) for arg in args))]  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generalizations)  #320 (line in Coconut source)


def _matches(pattern: T.List[str], args: T.List[str]) -> bool:  #328 (line in Coconut source)
    return all((p == "_" or p == arg for p, arg in zip(pattern, args)))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #328 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def _covers(general: Binding, b: Binding) -> bool:  #332 (line in Coconut source)
    if TYPE_CHECKING:  #333 (line in Coconut source)
        return general[1] == b[1] and _matches(general[0], b[0])  #333 (line in Coconut source)
    else:  #333 (line in Coconut source)
        _coconut_tail_operand_0 = general[1] == b[1]  #333 (line in Coconut source)
        if not _coconut_tail_operand_0:  #333 (line in Coconut source)
            return _coconut_tail_operand_0  #333 (line in Coconut source)
        return _coconut_tail_call_of(_matches)(general[0], b[0])  #333 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_covers)  #332 (line in Coconut source)


def _without_covered(found: T.List[Binding]) -> T.List[Binding]:  #336 (line in Coconut source)
    """Without the patterns that an earlier one covers."""  #337 (line in Coconut source)
    return [b for i, b in enumerate(found) if not any((_covers(g, b) for g in found[:i]))]  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_covered)  #336 (line in Coconut source)


__all__ = [  #341 (line in Coconut source)
    "areEqualFor",  #342 (line in Coconut source)
    "Binding",  #343 (line in Coconut source)
    "bindings",  #344 (line in Coconut source)
    "compareFor",  #345 (line in Coconut source)
    "exceptionPairs",  #346 (line in Coconut source)
    "explainedBindings",  #347 (line in Coconut source)
    "finite",  #348 (line in Coconut source)
    "Fn",  #349 (line in Coconut source)
    "functions",  #350 (line in Coconut source)
    "funToList",  #351 (line in Coconut source)
    "funToListMaybe",  #352 (line in Coconut source)
    "showFunction",  #353 (line in Coconut source)
    "showFunctionLine", "_coconut_op_U2d_U2d_U3e_U3e"]  #354 (line in Coconut source)
