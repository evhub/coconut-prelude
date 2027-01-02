#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdcb78814

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/LeanCheck/IO.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.LeanCheck.IO: check properties, and print what was found.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import putStrLn  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tests  #11 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #14 (line in Coconut source)
    """
    data Result = OK Int | Falsified Int [String] | Exception Int [String] String
    """  #17 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OK], _coconut.typing.Type[Falsified], _coconut.typing.Type[Exception_]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('OK', 'Falsified', 'Exception_')  #14 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #14 (line in Coconut source)
class OK(_coconut_union_Result, _coconut.NamedTuple("OK", [("tests", 'int')]), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('tests',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        tests: int  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests',))  #18 (line in Coconut source)
class Falsified(_coconut_union_Result, _coconut.NamedTuple("Falsified", [("tests", 'int'), ("args", 'T.List[str]')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('tests', 'args')  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        tests: int  #19 (line in Coconut source)
        args: T.List[str]  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, args,) = _coconut.data_field_getters(2)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'args'))  #19 (line in Coconut source)
class Exception_(_coconut_union_Result, _coconut.NamedTuple("Exception_", [("tests", 'int'), ("args", 'T.List[str]'), ("error", 'str')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('tests', 'args', 'error')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        tests: int  #20 (line in Coconut source)
        args: T.List[str]  #20 (line in Coconut source)
        error: str  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests, args, error,) = _coconut.data_field_getters(3)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests', 'args', 'error'))  #20 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = OK | Falsified | Exception_  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (OK, Falsified, Exception_)  #14 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #14 (line in Coconut source)
    Result = _coconut_union_Result  #14 (line in Coconut source)

@_coconut_tco  #23 (line in Coconut source)
def check(prop: T.Any) -> IO[Unit]:  #23 (line in Coconut source)
    """
    check :: Testable a => a -> IO ()
    -- check a property for 200 choices of its arguments, and print the first
    --  for which it's False or raises an error, if there are any
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(checkFor)(200, prop)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #23 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def checkFor(n: int, prop: T.Any) -> IO[Unit]:  #32 (line in Coconut source)
    """
    checkFor :: Testable a => Int -> a -> IO ()
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), checkResultFor(n, prop))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkFor)  #32 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def checkResult(prop: T.Any) -> IO[bool]:  #39 (line in Coconut source)
    """
    checkResult :: Testable a => a -> IO Bool
    -- check, and whether the property was True
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(checkResultFor)(200, prop)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkResult)  #39 (line in Coconut source)


@do  #47 (line in Coconut source)
@_coconut_lazy_annotated  #48 (line in Coconut source)
async def checkResultFor(n: int, prop: T.Any) -> IO[bool]:  #48 (line in Coconut source)
    """
    checkResultFor :: Testable a => Int -> a -> IO Bool
    """  #51 (line in Coconut source)
    result = await IO(lambda: resultOf(n, prop))  #52 (line in Coconut source)
    await putStrLn(showResult(n, result))  #53 (line in Coconut source)
    return pure((_coconut.isinstance)(result, OK))  #54 (line in Coconut source)



@_coconut_tco  #57 (line in Coconut source)
def resultOf(n: int, prop: T.Any) -> Result:  #57 (line in Coconut source)
    """
    resultOf(n, prop) is what testing a property n times finds: the first
    failure, or how many tests there were.
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(_first_failure)(0, iter(_coconut_iter_getitem(tests(prop), _coconut.slice(None, n))))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultOf)  #57 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def _first_failure(before: int, left: T.Iterator[(_coconut.typing.Tuple[T.List[str], _coconut.typing.Callable[[], bool]])]) -> Result:  #65 (line in Coconut source)

        _coconut_case_item_0 = left  #67 (line in Coconut source)
        if _coconut.bool():  #68 (line in Coconut source)
            args = run = rest = _coconut_sentinel  #67 (line in Coconut source)
            _coconut_where_got_0 = safe_call(run)  #72 (line in Coconut source)
            return (Exception_(before + 1, args, _described(_coconut_where_got_0.error)) if _coconut_where_got_0.error is not None  #68 (line in Coconut source)
                else Falsified(before + 1, args) if not _coconut_where_got_0.result  #69 (line in Coconut source)
                else _first_failure(before + 1, rest))  #70 (line in Coconut source)

        return OK(before)  #73 (line in Coconut source)


else:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    @_coconut_match_params('2 before, left', {"before": 'int', "left": 'T.Iterator[(_coconut.typing.Tuple[T.List[str], _coconut.typing.Callable[[], bool]])]', "return": 'Result'})  #65 (line in Coconut source)
    def _first_failure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)

        while True:  #65 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)

            _coconut_match_taken_0 = None  # type: _coconut.typing.Any  #65 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
            if not _coconut_match_check_0:  #67 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("before" not in _coconut_match_kwargs):  #67 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #67 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_args[0]  #67 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut.iter(_coconut_match_args[1])  #67 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_taken_0 = _coconut_match_take(_coconut_match_temp_0, _coconut_match_args[1], 1, _coconut_match_taken_0)  #67 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_1) >= 1:  #67 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #67 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #67 (line in Coconut source)
                                _coconut_match_set_name_args = _coconut_match_temp_2[0]  #67 (line in Coconut source)
                                _coconut_match_set_name_run = _coconut_match_temp_2[1]  #67 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_0  #67 (line in Coconut source)
                                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                    _coconut_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    before = _coconut_match_set_name_before  #67 (line in Coconut source)
                    args = _coconut_match_set_name_args  #67 (line in Coconut source)
                    run = _coconut_match_set_name_run  #67 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #67 (line in Coconut source)
                    if not TYPE_CHECKING:  #67 (line in Coconut source)
                        rest = _coconut_match_rest(rest, _coconut_match_args[1], 1, _coconut_match_taken_0)  #67 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #67 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(before, (| (args, run) |) :: rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #67 (line in Coconut source)

                    _coconut_where_got_0 = safe_call(run)  #72 (line in Coconut source)
                    if _coconut_where_got_0.error is not None:  #68 (line in Coconut source)
                        return Exception_(before + 1, args, _described(_coconut_where_got_0.error))  #68 (line in Coconut source)
                    if not _coconut_where_got_0.result:  #69 (line in Coconut source)
                        return Falsified(before + 1, args)  #69 (line in Coconut source)
                    try:  #70 (line in Coconut source)
                        _coconut_tre_check_0 = _first_failure is _coconut_recursive_func_0  #70 (line in Coconut source)
                    except _coconut.NameError:  #70 (line in Coconut source)
                        _coconut_tre_check_0 = False  #70 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #70 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #67 (line in Coconut source)
                            before + 1, rest,), {}  #70 (line in Coconut source)
                        continue  #67 (line in Coconut source)
                    else:  #70 (line in Coconut source)
                        return _coconut_tail_call_of(_first_failure)(before + 1, rest)  #70 (line in Coconut source)



            if not _coconut_match_check_0:  #73 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("before" not in _coconut_match_kwargs):  #73 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_args[0]  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_0 = True  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    before = _coconut_match_set_name_before  #73 (line in Coconut source)

                    return OK(before)  #73 (line in Coconut source)



            if _coconut_match_check_0 is False:  #65 (line in Coconut source)
                if _coconut_match_taken_0 is not None and _coconut_FunctionMatchError is not _coconut_MatchError and not TYPE_CHECKING:  #65 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_pattern_iterators(_coconut_FunctionMatchError, _coconut_match_args[1], _coconut_match_taken_0)  #65 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _first_failure', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)
            return None  #65 (line in Coconut source)

    _coconut_recursive_func_0 = _first_failure  #65 (line in Coconut source)



def _described(err: BaseException) -> str:  #76 (line in Coconut source)
    return f"{type(err).__name__}: {err}".rstrip(": ")  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #76 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    def showResult(n: int, result: Result) -> str:  #79 (line in Coconut source)
        """
    showResult :: Int -> Result -> String
    -- what checkFor(n, prop) prints
    """  #79 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #79 (line in Coconut source)
            if _coconut.isinstance(result, OK) or _coconut.isinstance(result, Falsified) or _coconut.isinstance(result, Exception_):  #79 (line in Coconut source)
                pass  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                _coconut.match_must_be_total(result)  #79 (line in Coconut source)
        if _coconut.isinstance(result, OK):  #85 (line in Coconut source)
            passed = result.tests  #86 (line in Coconut source)
            return (f"+++ OK, passed {passed} tests"  #86 (line in Coconut source)
                + (" (exhausted)" if passed < n else "")  #87 (line in Coconut source)
                + ".")  #88 (line in Coconut source)
        if _coconut.isinstance(result, Falsified):  #90 (line in Coconut source)
            _coconut_case_i_0 = result.tests  #90 (line in Coconut source)
            _coconut_case_args_0 = result.args  #90 (line in Coconut source)
            return f"*** Failed! Falsifiable (after {_coconut_case_i_0} tests):\n" + _joined(_coconut_case_args_0)  #91 (line in Coconut source)
        if _coconut.isinstance(result, Exception_):  #92 (line in Coconut source)
            _coconut_case_i_1 = result.tests  #92 (line in Coconut source)
            _coconut_case_args_1 = result.args  #92 (line in Coconut source)
            err = result.error  #92 (line in Coconut source)
            return f"*** Failed! Exception '{err}' (after {_coconut_case_i_1} tests):\n" + _joined(_coconut_case_args_1)  #93 (line in Coconut source)


        raise _coconut.NotImplementedError  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    @_coconut_match_params('2 n, result', {"n": 'int', "result": 'Result', "return": 'str'})  #79 (line in Coconut source)
    def showResult(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        """
    showResult :: Int -> Result -> String
    -- what checkFor(n, prop) prints
    """  #79 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        if not _coconut_match_check_1:  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, OK):  #85 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is OK and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, OK, 'OK', 1)  #85 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_passed = _coconut_match_temp_4[0]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                n = _coconut_match_set_name_n  #85 (line in Coconut source)
                passed = _coconut_match_set_name_passed  #85 (line in Coconut source)

                return (f"+++ OK, passed {passed} tests"  #86 (line in Coconut source)
                    + (" (exhausted)" if passed < n else "")  #87 (line in Coconut source)
                    + ".")  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Falsified):  #90 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Falsified and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, Falsified, 'Falsified', 2)  #90 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_6[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_6[1]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                i = _coconut_match_set_name_i  #90 (line in Coconut source)
                args = _coconut_match_set_name_args  #90 (line in Coconut source)

                return f"*** Failed! Falsifiable (after {i} tests):\n" + _joined(args)  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            if _coconut_match_args_len == 2:  #92 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Exception_):  #92 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Exception_ and _coconut.len(_coconut_match_temp_7) == 3 else _coconut_match_data_fields(_coconut_match_temp_7, Exception_, 'Exception_', 3)  #92 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_8[0]  #92 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_8[1]  #92 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_8[2]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                i = _coconut_match_set_name_i  #92 (line in Coconut source)
                args = _coconut_match_set_name_args  #92 (line in Coconut source)
                err = _coconut_match_set_name_err  #92 (line in Coconut source)

                return f"*** Failed! Exception '{err}' (after {i} tests):\n" + _joined(args)  #93 (line in Coconut source)



        if _coconut_match_check_1 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showResult', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




def _joined(args: T.List[str]) -> str:  #96 (line in Coconut source)
    return ("".join([_coconut_comp_arg.removesuffix("\n") + "\n" for _coconut_comp_arg in args])  #97 (line in Coconut source)
        if any(("\n" in arg for arg in args))  #98 (line in Coconut source)
        else " ".join(args))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #96 (line in Coconut source)


def assertHolds(n: int, prop: T.Any) -> None:  #103 (line in Coconut source)
    """
    assertHolds(n, prop) raises an AssertionError with the counterexample, if
    there's one among the first n choices of a property's arguments. Use it in
    a test for pytest.
    """  #108 (line in Coconut source)
    result = resultOf(n, prop)  #109 (line in Coconut source)
    assert (_coconut.isinstance)(result, OK), showResult(n, result)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertHolds)  #103 (line in Coconut source)


__all__ = [  #113 (line in Coconut source)
    "assertHolds",  #114 (line in Coconut source)
    "check",  #115 (line in Coconut source)
    "checkFor",  #116 (line in Coconut source)
    "checkResult",  #117 (line in Coconut source)
    "checkResultFor",  #118 (line in Coconut source)
    "Exception_",  #119 (line in Coconut source)
    "Falsified",  #120 (line in Coconut source)
    "OK",  #121 (line in Coconut source)
    "Result",  #122 (line in Coconut source)
    "resultOf",  #123 (line in Coconut source)
    "showResult"]  #124 (line in Coconut source)
