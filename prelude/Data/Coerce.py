#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7ecab08f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Data/Coerce.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Coerce: converting between a type and its newtypes, anywhere inside
a structure.

Haskell infers the target type of coerce; here it's passed first, as a
type (with type arguments to coerce inside containers and functions):
coerce(T.List[Sum[int]], [1, 2]) == [Sum(1), Sum(2)].
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
import collections.abc as _abc  #11 (line in Coconut source)

from prelude.typevars import TypeForm  #13 (line in Coconut source)
from prelude.util import unalias  #14 (line in Coconut source)
from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.newtype import Wrapper  #16 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #17 (line in Coconut source)


def _origin(tp: T.Any) -> T.Any:  #20 (line in Coconut source)
    return T.get_origin(tp) or tp  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin)  #20 (line in Coconut source)


def _unknown(tp: T.Any) -> bool:  #23 (line in Coconut source)
    return tp is T.Any or tp is object or (isinstance)(tp, T.TypeVar)  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown)  #23 (line in Coconut source)


def _is(x: T.Any, tp: T.Any) -> bool:  #27 (line in Coconut source)
    return (isinstance)(_origin(tp), type) and (isinstance)(x, _origin(tp))  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is)  #27 (line in Coconut source)


def _newtype(tp: T.Any) -> bool:  #31 (line in Coconut source)
    return (isinstance)(_origin(tp), type) and (issubclass)(_origin(tp), Wrapper)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_newtype)  #31 (line in Coconut source)


def _function_type(tp: T.Any) -> bool:  #35 (line in Coconut source)
    return _origin(tp) is _abc.Callable  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_type)  #35 (line in Coconut source)


def _fixed_tuple(tp: T.Any) -> bool:  #38 (line in Coconut source)
    return _origin(tp) is tuple and T.get_args(tp)[-1:] != (...,)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed_tuple)  #38 (line in Coconut source)


def _mapping_type(tp: T.Any) -> bool:  #43 (line in Coconut source)
    return (isinstance)(_origin(tp), type) and (issubclass)(_origin(tp), _abc.Mapping)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_type)  #43 (line in Coconut source)


def _binary(tp: T.Any) -> bool:  #47 (line in Coconut source)
    return (len(T.get_args(tp)) == 2 and T.get_args(tp)[-1] is not ...)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_binary)  #47 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def _substitute(hint: T.Any, subst: T.Dict[str, T.Any]) -> T.Any:  #52 (line in Coconut source)
    """hint with its type variables replaced as subst says, by their names."""  #53 (line in Coconut source)
    params = getattr(hint, "__parameters__", ())  #54 (line in Coconut source)
    if (isinstance)(hint, T.TypeVar):  #55 (line in Coconut source)
        return _coconut_tail_call_of(subst.get)(hint.__name__, hint)  #55 (line in Coconut source)
    return hint[  #55 (line in Coconut source)
        (tuple)((map)(lambda p: subst.get(p.__name__, p), params))  #56 (line in Coconut source)
        ] if params else hint  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_substitute)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _field_type(tp: T.Any) -> T.Any:  #60 (line in Coconut source)
    """The type of the field of the newtype tp (with tp's type arguments filled in)."""  #61 (line in Coconut source)
    cls = _origin(tp)  #62 (line in Coconut source)
    params = getattr(cls, "__parameters__", ())  #63 (line in Coconut source)
    hint = (  #64 (line in Coconut source)
        (_coconut_complex_partial(next, {1: T.Any}, 2, ()))(  #67 (line in Coconut source)
        (iter)(  #66 (line in Coconut source)
        safe_call(T.get_type_hints, cls).result_or({}).values())))  #65 (line in Coconut source)
    if params:  #73 (line in Coconut source)
        return _coconut_tail_call_of(_substitute)(  #70 (line in Coconut source)
                hint, {param.__name__: arg for param, arg in zip(params, T.get_args(tp))})  #71 (line in Coconut source)
    # a newtype that isn't declared generic (Identity) wraps its one type argument
    return T.get_args(tp)[0] if len(T.get_args(tp)) == 1 and _unknown(hint) else hint  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_type)  #60 (line in Coconut source)


def _coerced_function(tp: T.Any, func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[..., T.Any]:  #80 (line in Coconut source)
    """func with its arguments coerced to its own annotations and its result to tp's."""  #81 (line in Coconut source)
    *_, result = T.get_args(tp) or (T.Any,)  #82 (line in Coconut source)
    hints = safe_call(T.get_type_hints, func).result_or({})  #83 (line in Coconut source)
    params = (  #84 (line in Coconut source)
        (lambda c: c.co_varnames[:c.co_argcount] if c is not None else ())(  #86 (line in Coconut source)
        getattr(func, "__code__", None)))  #85 (line in Coconut source)
    arg_types = (  #88 (line in Coconut source)
        (tuple)(  #91 (line in Coconut source)
        (map)(_coconut_complex_partial(hints.get, {1: T.Any}, 2, ()), params)))  #90 (line in Coconut source)
    return lambda *args: coerce(  #93 (line in Coconut source)
        T.cast(T.Any, result),  #94 (line in Coconut source)
        func(  #95 (line in Coconut source)
            *(coerce(T.cast(T.Any, t), a) for t, a in zip(arg_types, args)),  #96 (line in Coconut source)
            *args[len(arg_types):]))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coerced_function)  #80 (line in Coconut source)


if TYPE_CHECKING:  #102 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def coerce(tp: TypeForm[_coconut_typevar_A_0], x: T.Any) -> _coconut_typevar_A_0:  #102 (line in Coconut source)
        """
    coerce :: Coercible a b => a -> b
    -- coerce(tp, x) converts x to the type tp by wrapping and unwrapping
    --  newtypes (Wrapper subclasses like Sum, Down, or Identity), inside
    --  tuples, lists, Maybes, Eithers, Map values, and the arguments and
    --  results of functions, as far as tp's type arguments say:
    --  coerce(Sum[int], 3) == Sum(3), coerce(int, Sum(3)) == 3, and
    --  coerce(T.Tuple[int, Sum[int]], (1, 2)) == (1, Sum(2))
    """  #102 (line in Coconut source)

        _coconut_case_x_0 = x  #113 (line in Coconut source)
        if unalias(tp) is not tp:  #113 (line in Coconut source)
            return coerce(unalias(tp), _coconut_case_x_0)  #113 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_sentinel  #114 (line in Coconut source)
            return x  #114 (line in Coconut source)
        if _coconut.bool():  #115 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #115 (line in Coconut source)
            _coconut_case_x_1 = x  #115 (line in Coconut source)
            if not _is(_coconut_case_x_1, _coconut_case_tp_1):  #115 (line in Coconut source)
                return _origin(_coconut_case_tp_1)(coerce(_field_type(_coconut_case_tp_1), _coconut_case_x_1))  #115 (line in Coconut source)
        _coconut_case_item_0 = x  #116 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #116 (line in Coconut source)
        if _coconut.bool():  #116 (line in Coconut source)
            _coconut_case_tp_2 = _coconut_case_x_2 = _coconut_sentinel  #116 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #116 (line in Coconut source)
            if not _is(_coconut_case_x_2, _coconut_case_tp_2):  #116 (line in Coconut source)
                return coerce(_coconut_case_tp_2, _coconut_case_x_2.unwrap())  #116 (line in Coconut source)
        _coconut_case_item_1 = x  # type: ignore  #117 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #117 (line in Coconut source)
            _coconut_case_tp_3 = func = _coconut_sentinel  # type: ignore  #117 (line in Coconut source)
            return _coerced_function(_coconut_case_tp_3, func)  # type: ignore  #117 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #118 (line in Coconut source)
            _coconut_case_tp_4 = xs = _coconut_sentinel  # type: ignore  #118 (line in Coconut source)
            return ((tuple)((starmap)(coerce, zip(T.get_args(_coconut_case_tp_4), xs))))  # type: ignore  #118 (line in Coconut source)
        if _coconut.bool():  #124 (line in Coconut source)
            _coconut_case_tp_5 = m = _coconut_sentinel  #123 (line in Coconut source)
            return (fmap(_coconut_partial(coerce, T.get_args(_coconut_case_tp_5)[-1]), m) if T.get_args(_coconut_case_tp_5) else m)  #124 (line in Coconut source)
        if _coconut.bool():  #126 (line in Coconut source)
            _coconut_case_tp_6 = _coconut_case_x_3 = _coconut_sentinel  #126 (line in Coconut source)
            return bimap(  #126 (line in Coconut source)
                _coconut_partial(coerce, T.get_args(_coconut_case_tp_6)[0]), _coconut_partial(coerce, T.get_args(_coconut_case_tp_6)[1]), _coconut_case_x_3)  #127 (line in Coconut source)
        if _coconut.bool():  #129 (line in Coconut source)
            _coconut_case_tp_7 = _coconut_case_x_4 = _coconut_sentinel  #129 (line in Coconut source)
            return fmap(_coconut_partial(coerce, T.get_args(_coconut_case_tp_7)[0]), _coconut_case_x_4)  #129 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #130 (line in Coconut source)
        return _coconut_case_x_5  #130 (line in Coconut source)


else:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"x": 'T.Any'})  #102 (line in Coconut source)
    def coerce(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
        """
    coerce :: Coercible a b => a -> b
    -- coerce(tp, x) converts x to the type tp by wrapping and unwrapping
    --  newtypes (Wrapper subclasses like Sum, Down, or Identity), inside
    --  tuples, lists, Maybes, Eithers, Map values, and the arguments and
    --  results of functions, as far as tp's type arguments say:
    --  coerce(Sum[int], 3) == Sum(3), coerce(int, Sum(3)) == 3, and
    --  coerce(T.Tuple[int, Sum[int]], (1, 2)) == (1, Sum(2))
    """  #102 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #102 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #102 (line in Coconut source)
        while True:  #102 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #102 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #102 (line in Coconut source)
            if not _coconut_match_check_0:  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #113 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #113 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_0  #113 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_0 = True  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #113 (line in Coconut source)
                    x = _coconut_match_set_name_x  #113 (line in Coconut source)
                    if unalias(tp) is not tp:  #113 (line in Coconut source)

                        try:  #113 (line in Coconut source)
                            _coconut_tre_check_0 = coerce is _coconut_recursive_func_0  #113 (line in Coconut source)
                        except _coconut.NameError:  #113 (line in Coconut source)
                            _coconut_tre_check_0 = False  #113 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #113 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(tp), x)  #113 (line in Coconut source)
                            continue  #113 (line in Coconut source)
                        else:  #113 (line in Coconut source)
                            return _coconut_tail_call_of(coerce)(unalias(tp), x)  #113 (line in Coconut source)

                    else:  #113 (line in Coconut source)
                        _coconut_match_check_0 = False  #113 (line in Coconut source)

            if not _coconut_match_check_0:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #114 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                    if (_unknown)(_coconut_match_temp_2):  #114 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_2  #114 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
                if _coconut_match_check_0:  #114 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #114 (line in Coconut source)
                    x = _coconut_match_set_name_x  #114 (line in Coconut source)

                    return x  #114 (line in Coconut source)

            if not _coconut_match_check_0:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #115 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #115 (line in Coconut source)
                    if (_newtype)(_coconut_match_temp_4):  #115 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_4  #115 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_0 = True  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #115 (line in Coconut source)
                    x = _coconut_match_set_name_x  #115 (line in Coconut source)
                    if not _is(x, tp):  #115 (line in Coconut source)

                        return _coconut_tail_call_of(_origin(tp))(coerce(_field_type(tp), x))  #115 (line in Coconut source)
                    else:  #115 (line in Coconut source)
                        _coconut_match_check_0 = False  #115 (line in Coconut source)

            if not _coconut_match_check_0:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #116 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #116 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_6  #116 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, Wrapper):  #116 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_0 = True  #116 (line in Coconut source)
                if _coconut_match_check_0:  #116 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #116 (line in Coconut source)
                    x = _coconut_match_set_name_x  #116 (line in Coconut source)
                    if not _is(x, tp):  #116 (line in Coconut source)

                        try:  #116 (line in Coconut source)
                            _coconut_tre_check_0 = coerce is _coconut_recursive_func_0  #116 (line in Coconut source)
                        except _coconut.NameError:  #116 (line in Coconut source)
                            _coconut_tre_check_0 = False  #116 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #116 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(tp, x.unwrap())  #116 (line in Coconut source)
                            continue  #116 (line in Coconut source)
                        else:  #116 (line in Coconut source)
                            return _coconut_tail_call_of(coerce)(tp, x.unwrap())  #116 (line in Coconut source)

                    else:  #116 (line in Coconut source)
                        _coconut_match_check_0 = False  #116 (line in Coconut source)

            if not _coconut_match_check_0:  # type: ignore  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #117 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  # type: ignore  #117 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  # type: ignore  #117 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  # type: ignore  #117 (line in Coconut source)
                    if (_function_type)(_coconut_match_temp_8):  # type: ignore  #117 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_8  # type: ignore  #117 (line in Coconut source)
                        if (callable)(_coconut_match_temp_9):  # type: ignore  #117 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_9  # type: ignore  #117 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #117 (line in Coconut source)
                                _coconut_match_check_0 = True  # type: ignore  #117 (line in Coconut source)
                if _coconut_match_check_0:  # type: ignore  #117 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  # type: ignore  #117 (line in Coconut source)
                    func = _coconut_match_set_name_func  # type: ignore  #117 (line in Coconut source)

                    return _coconut_tail_call_of(_coerced_function)(tp, func)  # type: ignore  #117 (line in Coconut source)

            if not _coconut_match_check_0:  # type: ignore  #118 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #118 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  # type: ignore  #118 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  # type: ignore  #118 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  # type: ignore  #118 (line in Coconut source)
                    if (_fixed_tuple)(_coconut_match_temp_10):  # type: ignore  #118 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_10  # type: ignore  #118 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_11  # type: ignore  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #118 (line in Coconut source)
                            _coconut_match_check_0 = True  # type: ignore  #118 (line in Coconut source)
                if _coconut_match_check_0:  # type: ignore  #118 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  # type: ignore  #118 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  # type: ignore  #118 (line in Coconut source)

                    return ((tuple)((starmap)(coerce, zip(T.get_args(tp), xs))))  # type: ignore  #118 (line in Coconut source)

            if not _coconut_match_check_0:  #123 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #123 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #123 (line in Coconut source)
                    if (_mapping_type)(_coconut_match_temp_12):  #123 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_12  #123 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_13  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_0 = True  #123 (line in Coconut source)
                if _coconut_match_check_0:  #123 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #123 (line in Coconut source)
                    m = _coconut_match_set_name_m  #123 (line in Coconut source)

                    if T.get_args(tp):  #124 (line in Coconut source)
                        return _coconut_tail_call_of(fmap)(_coconut_partial(coerce, T.get_args(tp)[-1]), m)  #124 (line in Coconut source)
                    return m  #124 (line in Coconut source)

            if not _coconut_match_check_0:  #126 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #126 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                    if (_binary)(_coconut_match_temp_14):  #126 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_14  #126 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
                if _coconut_match_check_0:  #126 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #126 (line in Coconut source)
                    x = _coconut_match_set_name_x  #126 (line in Coconut source)

                    return _coconut_tail_call_of(bimap)(  #126 (line in Coconut source)
                        _coconut_partial(coerce, T.get_args(tp)[0]), _coconut_partial(coerce, T.get_args(tp)[1]), x)  #127 (line in Coconut source)

            if not _coconut_match_check_0:  #129 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #129 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #129 (line in Coconut source)
                    if (T.get_args)(_coconut_match_temp_16):  #129 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_16  #129 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_0 = True  #129 (line in Coconut source)
                if _coconut_match_check_0:  #129 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #129 (line in Coconut source)
                    x = _coconut_match_set_name_x  #129 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(_coconut_partial(coerce, T.get_args(tp)[0]), x)  #129 (line in Coconut source)

            if not _coconut_match_check_0:  #130 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
                if _coconut_match_check_0:  #130 (line in Coconut source)
                    x = _coconut_match_set_name_x  #130 (line in Coconut source)

                    return x  #130 (line in Coconut source)



            if _coconut_match_check_0 is False:  #102 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def coerce[A]', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
            return None  #102 (line in Coconut source)

    _coconut_recursive_func_0 = coerce  #102 (line in Coconut source)



__all__ = ["coerce",]  #133 (line in Coconut source)
