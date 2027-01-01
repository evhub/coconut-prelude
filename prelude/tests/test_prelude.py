#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2b8d4d32

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_prelude.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Prelude (from prelude import *)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from fractions import Fraction  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA  #8 (line in Coconut source)
from prelude import *  # NOQA  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #8 (line in Coconut source)
from prelude.base.classes import guard  #9 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #10 (line in Coconut source)
import prelude.Data.Tree as Tree  #11 (line in Coconut source)
from prelude.System.Console.ANSI import Dull  #12 (line in Coconut source)
from prelude.tests.helpers import raised  #13 (line in Coconut source)
from prelude.util import constructors_of  #14 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #15 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #15 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #15 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #15 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #15 (line in Coconut source)
from prelude import _coconut_op_U2b_U2b  #15 (line in Coconut source)
from prelude import _coconut_op_U21_U21  #15 (line in Coconut source)
from prelude import _coconut_op_U24_U24  #15 (line in Coconut source)
from prelude import _coconut_op_U25_U25  #15 (line in Coconut source)
from prelude import _coconut_op_U3e_U3d_U3e  #15 (line in Coconut source)
from prelude import _coconut_op_U3c_U26_U3e  #15 (line in Coconut source)


def test_Bool() -> None:  #30 (line in Coconut source)
    assert (isinstance)(True, Bool)  #31 (line in Coconut source)
    assert not_(True) == False  #32 (line in Coconut source)
    assert otherwise is True, TYPE_CHECKING or _coconut_assert_msg('otherwise is True', 'otherwise', otherwise)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Bool)  #30 (line in Coconut source)


def test_Maybe() -> None:  #36 (line in Coconut source)
    assert nothing == Nothing()  #37 (line in Coconut source)
    assert nothing < Just(1) < Just(2)  #38 (line in Coconut source)
    assert nothing <= Just(1) <= Just(1)  #39 (line in Coconut source)
    assert Just(2) > Just(1) > nothing  #40 (line in Coconut source)
    assert Just(1) >= Just(1) >= nothing  #41 (line in Coconut source)
    assert Just(1) == Just(1) != Just(2)  #42 (line in Coconut source)
    assert maybe(1, _coconut_partial((_coconut.operator.add), 1), nothing) == 1  #43 (line in Coconut source)
    assert maybe(1, _coconut_partial((_coconut.operator.add), 1), Just(1)) == 2  #44 (line in Coconut source)
    assert (isinstance)(Just(1), Just)  #45 (line in Coconut source)
    assert not ((isinstance)(nothing, Just))  #46 (line in Coconut source)

    if TYPE_CHECKING:  #48 (line in Coconut source)
        def describe(m: Maybe[int]) -> str:  #48 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #48 (line in Coconut source)
                if _coconut.isinstance(m, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(m, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #48 (line in Coconut source)
                    pass  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut.match_must_be_total(m)  #48 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #51 (line in Coconut source)
            if _coconut.isinstance(m, Just):  #50 (line in Coconut source)
                x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(m))[0]  #50 (line in Coconut source)
                return "Just " + str(x)  #50 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #51 (line in Coconut source)
            if _coconut.is_instance(m, _coconut_case_instance_0):  #51 (line in Coconut source)
                return "Nothing"  #51 (line in Coconut source)

            raise _coconut.NotImplementedError  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        @_coconut_match_params('1 m', {"m": 'Maybe[int]', "return": 'str'}, closure={"Maybe": lambda: Maybe, "int": lambda: int, "str": lambda: str})  #48 (line in Coconut source)
        def describe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
            if not _coconut_match_check_0:  #50 (line in Coconut source)
                if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #50 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #50 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_0 = True  #50 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #50 (line in Coconut source)
                            _coconut_match_check_0 = None  #50 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    x = _coconut_match_set_name_x  #50 (line in Coconut source)

                    return "Just " + str(x)  #50 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #51 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_0 = True  #51 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #51 (line in Coconut source)
                            _coconut_match_check_0 = None  #51 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)

                    return "Nothing"  #51 (line in Coconut source)


            if not _coconut_match_check_0:  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def describe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #48 (line in Coconut source)




    assert describe(Just(1)) == "Just 1"  #53 (line in Coconut source)
    assert describe(nothing) == "Nothing"  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Maybe)  #36 (line in Coconut source)


def test_Either() -> None:  #57 (line in Coconut source)
    assert Left(10) < Right(1)  #58 (line in Coconut source)
    assert Left(1) != Right(1)  #59 (line in Coconut source)
    assert Left(1) < Left(2) < Right(0) < Right(1)  #60 (line in Coconut source)
    assert Left(2) == Left(2)  #61 (line in Coconut source)
    assert either(lambda x: x + 1, lambda x: x * 2, Left(2)) == 3  #62 (line in Coconut source)
    assert either(lambda x: x + 1, lambda x: x * 2, Right(2)) == 4  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Either)  #57 (line in Coconut source)


def test_Ordering() -> None:  #66 (line in Coconut source)
    assert lt == LT()  #67 (line in Coconut source)
    assert eq == EQ()  #68 (line in Coconut source)
    assert gt == GT()  #69 (line in Coconut source)
    assert lt < eq < gt  #70 (line in Coconut source)
    assert [fromEnum(x) for x in (lt, eq, gt)] == [0, 1, 2]  #71 (line in Coconut source)
    assert succ(lt) == eq == pred(gt)  #72 (line in Coconut source)
    assert succ(eq) == gt  #73 (line in Coconut source)
    assert pred(eq) == lt  #74 (line in Coconut source)
    assert toEnum(2, Ordering) == gt  #75 (line in Coconut source)
    assert minBound(Ordering) == lt == minBound(eq)  #76 (line in Coconut source)
    assert maxBound(Ordering) == gt  #77 (line in Coconut source)
    assert (list)(enumFrom(eq)) == [eq, gt]  #78 (line in Coconut source)
    assert (list)(enumFromTo(lt, gt)) == [lt, eq, gt]  #79 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(lt, gt) == lt  #80 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(eq, gt) == gt  #81 (line in Coconut source)
    assert mconcat([eq, eq, gt, lt]) == gt  #82 (line in Coconut source)
    assert and_(  #83 (line in Coconut source)
        ((isinstance)(raised(bad), ValueError)  #84 (line in Coconut source)
        for bad in (_coconut_implicit_lambda(lambda _=None: succ(gt)), _coconut_implicit_lambda(lambda _=None: pred(lt)), _coconut_implicit_lambda(lambda _=None: toEnum(3, Ordering)))))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Ordering)  #66 (line in Coconut source)


def test_Tuples() -> None:  #89 (line in Coconut source)
    assert fst((1, 2)) == 1 == snd((2, 1))  #90 (line in Coconut source)
    if TYPE_CHECKING:  # type: ignore  #91 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(x + y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  # type: ignore  #91 (line in Coconut source)
    else:  # type: ignore  #91 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  # type: ignore  #91 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # type: ignore  #91 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  # type: ignore  #91 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  # type: ignore  #91 (line in Coconut source)
                x = _coconut.unmatched  # type: ignore  #91 (line in Coconut source)
                y = _coconut.unmatched  # type: ignore  #91 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  # type: ignore  #91 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  # type: ignore  #91 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  # type: ignore  #91 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  # type: ignore  #91 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  # type: ignore  #91 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  # type: ignore  #91 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  # type: ignore  #91 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_4[0]  # type: ignore  #91 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_4[1]  # type: ignore  #91 (line in Coconut source)
            if _coconut_match_kwargs:  # type: ignore  #91 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  # type: ignore  #91 (line in Coconut source)
            x = _coconut_match_set_name_x  # type: ignore  #91 (line in Coconut source)
            y = _coconut_match_set_name_y  # type: ignore  #91 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  # type: ignore  #91 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #91 (line in Coconut source)
            return x + y  # type: ignore  #91 (line in Coconut source)

    assert uncurry((_coconut.operator.add))((1, 2)) == 3 == curry(((lambda _coconut_lambda_arg_0: ([(x + y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))(1, 2)  # type: ignore  #91 (line in Coconut source)
    assert curry(uncurry((_coconut_minus)))(3, 2) == 1  # type: ignore  #92 (line in Coconut source)
    assert curry_tuple is curry, TYPE_CHECKING or _coconut_assert_msg('curry_tuple is curry', 'curry_tuple', curry_tuple, 'curry', curry)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Tuples)  #89 (line in Coconut source)


def test_Ord() -> None:  #96 (line in Coconut source)
    assert compare(1, 2) == lt == compare(nothing, Just(1))  #97 (line in Coconut source)
    assert compare(2, 2) == eq == compare(Left(2), Left(2))  #98 (line in Coconut source)
    assert compare(2, 1) == gt == compare(Right(1), Left(0))  #99 (line in Coconut source)
    assert max(1, 2) == 2 == min(2, 3)  #100 (line in Coconut source)
    assert min(eq, gt) == eq == max(lt, eq)  #101 (line in Coconut source)
    assert max("a", "b") == "b"  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Ord)  #96 (line in Coconut source)


def test_Enum() -> None:  #105 (line in Coconut source)
    assert succ(5) == 6 == pred(7)  #106 (line in Coconut source)
    assert fromEnum(10) == 10  #107 (line in Coconut source)
    assert fromEnum("a") == 97  #108 (line in Coconut source)
    assert toEnum(98, str) == "b"  #109 (line in Coconut source)
    assert toEnum(1, bool) is True  #110 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFrom(2), _coconut.slice(None, 2))) == [2, 3]  #111 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFromThen(2, 4), _coconut.slice(None, 3))) == [2, 4, 6]  #112 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(enumFromThen(10, 7), _coconut.slice(None, 3))) == [10, 7, 4]  #113 (line in Coconut source)
    assert (list)(enumFromTo(2, 4)) == [2, 3, 4]  #114 (line in Coconut source)
    assert (  #115 (line in Coconut source)
        (list)(enumFromThenTo(2, 4, 8))  #116 (line in Coconut source)
        == [2, 4, 6, 8]  #117 (line in Coconut source)
        == (list)(enumFromThenTo(2, 4, 9)))  #118 (line in Coconut source)
    assert (list)(enumFromThenTo(2, 4, 1)) == []  #120 (line in Coconut source)
    assert (list)(enumFromThenTo(4, 3, 1)) == [4, 3, 2, 1]  #121 (line in Coconut source)
    assert (  #122 (line in Coconut source)
        (list)(_coconut_iter_getitem(enumFromThen(1, 1), _coconut.slice(None, 3))) == [1, 1, 1] ==  #123 (line in Coconut source)
        (list)(_coconut_iter_getitem(enumFromThenTo(1, 1, 1), _coconut.slice(None, 3))))  #125 (line in Coconut source)
    assert (list)(enumFromTo(1, 1)) == [1,]  #127 (line in Coconut source)
    assert (list)(enumFromTo(3, 1)) == []  #128 (line in Coconut source)
    # Chars enumerate to Strings
    assert enumFromTo("a", "e") == "abcde"  #130 (line in Coconut source)
    assert enumFromThenTo("a", "c", "i") == "acegi"  #131 (line in Coconut source)
    # Haskell's (odd) semantics for floating-point enumerations
    assert (list)(enumFromTo(1.0, 2.5)) == [1.0, 2.0, 3.0]  #133 (line in Coconut source)
    assert (list)(enumFromThenTo(1.0, 1.5, 2.0)) == [1.0, 1.5, 2.0]  #134 (line in Coconut source)
    assert (list)(enumFromThenTo(5.0, 4.0, 3.0)) == [5.0, 4.0, 3.0]  #135 (line in Coconut source)
    assert (list)(enumFrom(False)) == [False, True]  #136 (line in Coconut source)
    assert (list)(enumFromThen(False, True)) == [False, True]  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Enum)  #105 (line in Coconut source)


def test_Bounded() -> None:  #140 (line in Coconut source)
    assert minBound(True) is False  #141 (line in Coconut source)
    assert maxBound(bool) is True  #142 (line in Coconut source)
    assert minBound(eq) == lt  #143 (line in Coconut source)
    assert maxBound(eq) == gt  #144 (line in Coconut source)
    assert minBound((False, gt)) == (False, lt)  #145 (line in Coconut source)
    assert maxBound((True, lt)) == (True, gt)  #146 (line in Coconut source)
    assert maxBound(int) == 2**63 - 1  #147 (line in Coconut source)
    assert minBound("x") == "\x00"  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Bounded)  #140 (line in Coconut source)


def test_Rational() -> None:  #151 (line in Coconut source)
    assert Rational(1, 3) == (over)(1, 3) == (_coconut_op_U25_U25)(1, 3)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Rational)  #151 (line in Coconut source)


def test_Num() -> None:  #155 (line in Coconut source)
    assert negate(2) == -2  #156 (line in Coconut source)
    assert abs(-10) == 10 == abs(Fraction(10))  #157 (line in Coconut source)
    assert signum(0) == 0  #158 (line in Coconut source)
    assert signum(-2) == -1  #159 (line in Coconut source)
    assert signum(-2.5) == -1.0  #160 (line in Coconut source)
    assert signum(Fraction(2, 2)) == 1  #161 (line in Coconut source)
    assert fromInteger(10) == 10  #162 (line in Coconut source)
    assert subtract(2, 1) == -1  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Num)  #155 (line in Coconut source)


def test_Real() -> None:  #166 (line in Coconut source)
    assert toRational(10) == (over)(10, 1)  #167 (line in Coconut source)
    assert toRational((over)(1, 3)) == (over)(1, 3)  #168 (line in Coconut source)
    assert toRational(1.5) == (over)(3, 2)  #169 (line in Coconut source)
    assert realToFrac((over)(1, 2)) == 0.5  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Real)  #166 (line in Coconut source)


def test_Integral() -> None:  #173 (line in Coconut source)
    assert (isinstance)(10, int)  #174 (line in Coconut source)
    assert quot(10, 3) == 3 == div(10, 3)  #175 (line in Coconut source)
    assert rem(10, 3) == 1 == mod(10, 3)  #176 (line in Coconut source)
    assert div(-10, 3) == -4 == div(10, -3)  #177 (line in Coconut source)
    assert quot(-10, 3) == -3 == quot(10, -3)  #178 (line in Coconut source)
    assert mod(-10, 3) == 2  #179 (line in Coconut source)
    assert mod(10, -3) == -2  #180 (line in Coconut source)
    assert rem(-10, 3) == -1  #181 (line in Coconut source)
    assert rem(10, -3) == 1  #182 (line in Coconut source)
    assert quotRem(-10, -3) == (3, -1) == divMod(-10, -3)  #183 (line in Coconut source)
    assert quotRem(10, -3) == (-3, 1)  #184 (line in Coconut source)
    assert quotRem(-10, 3) == (-3, -1)  #185 (line in Coconut source)
    assert toInteger(10) == 10  #186 (line in Coconut source)
    assert power(2, 10) == 1024  #187 (line in Coconut source)
    assert fracPower(2.0, -1) == 0.5  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Integral)  #173 (line in Coconut source)


def test_Fractional() -> None:  #191 (line in Coconut source)
    assert recip((over)(2, 3)) == (over)(3, 2)  #192 (line in Coconut source)
    assert fromRational((over)(1, 3)) == (over)(1, 3)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Fractional)  #191 (line in Coconut source)


def test_RealFrac() -> None:  #196 (line in Coconut source)
    assert properFraction((over)(10, 3)) == (3, (over)(1, 3))  #197 (line in Coconut source)
    assert properFraction(-3.5) == (-3, -0.5)  #198 (line in Coconut source)
    assert truncate((over)(4, 3)) == 1  #199 (line in Coconut source)
    assert round((over)(5, 3)) == 2  #200 (line in Coconut source)
    assert truncate((over)(-4, 3)) == -1  #201 (line in Coconut source)
    assert floor((over)(-4, 3)) == -2  #202 (line in Coconut source)
    assert round((over)(-4, 3)) == -1  #203 (line in Coconut source)
    assert ceiling((over)(-4, 3)) == -1  #204 (line in Coconut source)
    assert ceiling((over)(4, 3)) == 2  #205 (line in Coconut source)
    assert floor((over)(4, 3)) == 1  #206 (line in Coconut source)
    # Haskell rounds halves to even
    assert round(2.5) == 2  #208 (line in Coconut source)
    assert round(3.5) == 4  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_RealFrac)  #196 (line in Coconut source)


def test_RealFloat() -> None:  #212 (line in Coconut source)
    assert floatRadix(1.2) == 2  #213 (line in Coconut source)
    assert floatDigits(0.5) == 53  #214 (line in Coconut source)
    assert floatRange(0.1) == (-1021, 1024)  #215 (line in Coconut source)
    assert scaleFloat(1, 1.5) == 3  #216 (line in Coconut source)
    assert not isNegativeZero(0.0)  #217 (line in Coconut source)
    assert isNegativeZero(float("-0"))  #218 (line in Coconut source)
    assert isIEEE(0.9) is True  #219 (line in Coconut source)
    m, e = decodeFloat(1.5)  #220 (line in Coconut source)
    assert m * 2**e == 1.5 and m.bit_length() == 53  #221 (line in Coconut source)
    assert encodeFloat(m, e) == 1.5  #222 (line in Coconut source)
    assert decodeFloat(0.0) == (0, 0)  #223 (line in Coconut source)
    assert exponent(8.0) == 4  #224 (line in Coconut source)
    assert significand(8.0) == 0.5  #225 (line in Coconut source)
    assert isDenormalized(5e-324)  #226 (line in Coconut source)
    assert not isDenormalized(1.0)  #227 (line in Coconut source)
    assert isNaN(float("nan"))  #228 (line in Coconut source)
    assert isInfinite(float("inf"))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_RealFloat)  #212 (line in Coconut source)


def test_Numeric_functions() -> None:  #232 (line in Coconut source)
    assert even(2)  #233 (line in Coconut source)
    assert not even(3)  #234 (line in Coconut source)
    assert odd(3)  #235 (line in Coconut source)
    assert not odd(2)  #236 (line in Coconut source)
    assert gcd(4, 6) == 2 == gcd(-4, -6)  #237 (line in Coconut source)
    assert lcm(0, 2) == 0 == lcm(2, 0)  #238 (line in Coconut source)
    assert lcm(4, 6) == 12 == lcm(-4, -6)  #239 (line in Coconut source)
    assert fromIntegral(10) == 10  #240 (line in Coconut source)
    assert realToFrac(0.5) == 0.5  #241 (line in Coconut source)
    assert logBase(2, 8) == 3  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Numeric_functions)  #232 (line in Coconut source)


def test_Monoids() -> None:  #245 (line in Coconut source)
    assert mappend(Just([]), mempty) == Just([]) == mappend(mempty, Just([]))  #246 (line in Coconut source)
    assert mappend(nothing, Just([])) == Just([]) == mappend(Just([]), nothing)  #247 (line in Coconut source)
    assert mappend(nothing, pure([1,])) == Just([1,])  #248 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)([1, 2], [3, 4]) == [1, 2, 3, 4]  #249 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)("ab", "cd") == "abcd"  #250 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Just([1, 2]), Just([3, 4])) == Just([1, 2, 3, 4])  #251 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(([1,], "a"), ([2,], "b")) == ([1, 2], "ab")  #252 (line in Coconut source)
    assert mconcat([[1,], [2, 3]]) == [1, 2, 3]  #253 (line in Coconut source)
    assert mconcat([]) == mempty  #254 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)({1: "a"}, {1: "b", 2: "c"}) == {1: "a", 2: "c"}  #255 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)({1}, {2}) == {1, 2}  #256 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e)(show, (_coconut_implicit_lambda(lambda _=None: "!"))))(1) == "1!"  #257 (line in Coconut source)
    assert (asTypeOf)(mempty, ([1,], "a")) == ([], "")  #258 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(None, None) is None  #259 (line in Coconut source)
    try:  #260 (line in Coconut source)
        mappend(1, 2)  #261 (line in Coconut source)
    except TypeError:  #262 (line in Coconut source)
        pass  #263 (line in Coconut source)
    else:  #264 (line in Coconut source)
        assert False  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Monoids)  #245 (line in Coconut source)


def test_Functor() -> None:  #268 (line in Coconut source)
    assert fmap(error, nothing) == nothing  #269 (line in Coconut source)
    assert (_coconut_op_U3c_U24_U3e)(_coconut_partial((_coconut.operator.add), 1), Just(2)) == Just(3)  #270 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), Left(10)) == Left(10)  #271 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), Right(10)) == Right(11)  #272 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), [1, 2, 3]) == [2, 3, 4]  #273 (line in Coconut source)
    assert fmapConst(10, [1, 2, 3]) == [10, 10, 10]  #274 (line in Coconut source)
    assert fmap(_coconut_partial((_coconut.operator.add), 1), _coconut.frozenset([1, 2])) == _coconut.frozenset([2, 3])  #275 (line in Coconut source)
    assert fmap(lambda x: x + 1, lambda x: x * 2)(3) == 7  #276 (line in Coconut source)
    assert (_coconut_op_U3c_U26_U3e)(Just(1), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))) == Just(2)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Functor)  #268 (line in Coconut source)


def test_Applicative() -> None:  #280 (line in Coconut source)
    assert pure("12") == (fmap)(lambda s: s + "2", pure("1"))  #281 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(nothing, Just(10)) == nothing  #282 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(Just(_coconut_partial((_coconut.operator.add), 1)), Just(2)) == Just(3)  #283 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)([_coconut_partial((_coconut.operator.add), 1), _coconut_partial((_coconut.operator.mul), 3)], [10, 20, 30]) == [11, 21, 31, 30, 60, 90]  #284 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)((_coconut_partial((_coconut.operator.add), 1), _coconut_partial((_coconut.operator.mul), 3)), (10, 20, 30)) == (11, 21, 31, 30, 60, 90)  #285 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure(error), nothing) == nothing  #286 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Just(2)) == Just(3)  #287 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), Left(10)) == Left(10)  #288 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), [1, 2, 3]) == [2, 3, 4]  #289 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(pure(_coconut_partial((_coconut.operator.add), 1)), _coconut.frozenset([1, 2])) == _coconut.frozenset([2, 3])  #290 (line in Coconut source)
    assert (_coconut_op_U3c_U2a_U3e)(fail("derp"), Right(1)) == Left("derp")  #291 (line in Coconut source)
    assert seqAr(nothing, Just(1)) == nothing  #292 (line in Coconut source)
    assert seqAl(Just(1), nothing) == nothing  #293 (line in Coconut source)
    assert seqAr(Just(1), Just(2)) == Just(2) == seqAl(Just(2), Just(1))  #294 (line in Coconut source)
    assert seqAr([1, 2], [3, 4]) == [3, 4, 3, 4]  #295 (line in Coconut source)
    assert liftA2((_coconut.operator.add), [1, 2, 3], [10, 20, 30]) == [11, 21, 31, 12, 22, 32, 13, 23, 33]  #296 (line in Coconut source)
    assert liftA2((_coconut_comma_op), Just(1), Just("a")) == Just((1, "a"))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Applicative)  #280 (line in Coconut source)


def test_Monad() -> None:  #300 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(nothing, Just)  #301 (line in Coconut source)
    assert nothing == bindFrom(Just, nothing)  #302 (line in Coconut source)
    assert Just(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), (lambda x: Just(x + 1)))  #303 (line in Coconut source)
    assert Left(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Left(2), Right)  #304 (line in Coconut source)
    assert Left(2) == bindFrom(Right, Left(2))  #305 (line in Coconut source)
    assert Left(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Right(2), Left)  #306 (line in Coconut source)
    assert Just(2) == (_coconut_op_U3e_U3e_U3e)(Just(1), Just(2))  #307 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e)(nothing, Just(2))  #308 (line in Coconut source)
    assert Right(2) == (_coconut_op_U3e_U3e_U3e)(Right(1), Right(2))  #309 (line in Coconut source)
    assert Left(1) == (_coconut_op_U3e_U3e_U3e)(Left(1), Right(2))  #310 (line in Coconut source)
    assert [] == (_coconut_op_U3e_U3e_U3e)([], [1,])  #311 (line in Coconut source)
    assert fail("derp") == (fmap)(_coconut_partial((_coconut.operator.add), 1), fail("derp"))  #312 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), _coconut_forward_compose(str, fail))  #313 (line in Coconut source)
    assert Left(1) == (_coconut_op_U3e_U3e_U3e_U3d)(Left(1), _coconut_forward_compose(str, fail))  #314 (line in Coconut source)
    assert Left("1") == (_coconut_op_U3e_U3e_U3e_U3d)(Right(1), _coconut_forward_compose(str, fail))  #315 (line in Coconut source)
    assert [] == (_coconut_op_U3e_U3e_U3e_U3d)([1, 2], _coconut_forward_compose(str, fail))  #316 (line in Coconut source)
    assert Just(1) == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), return_)  #317 (line in Coconut source)
    assert Just(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Just(1), (lambda _: return_(2)))  #318 (line in Coconut source)
    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(nothing, return_)  #319 (line in Coconut source)
    assert [1,] == (_coconut_op_U3e_U3e_U3e_U3d)([1,], return_)  #320 (line in Coconut source)
    assert [2, 3] == (_coconut_op_U3e_U3e_U3e_U3d)([1, 2], (lambda x: return_(x + 1)))  #321 (line in Coconut source)
    assert [1, 10, 2, 20] == (_coconut_op_U3e_U3e_U3e_U3d)([1, 2], (lambda x: [x, x * 10]))  #322 (line in Coconut source)
    assert [] == (_coconut_op_U3e_U3e_U3e_U3d)([], return_)  #323 (line in Coconut source)
    assert Right(1) == (_coconut_op_U3e_U3e_U3e_U3d)(Right(1), return_)  #324 (line in Coconut source)
    assert Right(2) == (_coconut_op_U3e_U3e_U3e_U3d)(Right(1), (lambda x: return_(x + 1)))  #325 (line in Coconut source)
    assert join(return_(return_(5))) == return_(5)  #326 (line in Coconut source)
    assert Just(1) == join(Just(Just(1)))  #327 (line in Coconut source)
    assert nothing == join(Just(nothing))  #328 (line in Coconut source)
    assert nothing == join(nothing)  #329 (line in Coconut source)
    assert [1, 2, 3, 4, 5, 6] == join([[1, 2, 3], [], [4,], [5, 6]])  #330 (line in Coconut source)
    assert [1,] == join([fail("derp"), return_(1)])  #331 (line in Coconut source)
    safe_recip = (lambda x: nothing if x == 0 else Just(1 / x))  #332 (line in Coconut source)
    assert ((_coconut_op_U3e_U3d_U3e)(safe_recip, safe_recip))(4) == Just(4.0)  #333 (line in Coconut source)
    assert ((_coconut_op_U3e_U3d_U3e)(safe_recip, safe_recip))(0) == nothing  #334 (line in Coconut source)
    glob = [1,]  #335 (line in Coconut source)

    @_coconut_tco  #337 (line in Coconut source)
    def mutate_glob(x: int) -> Maybe[int]:  #337 (line in Coconut source)
        glob[0] = 2  # NOQA (deliberate mutation to check that bind doesn't call the function)  #338 (line in Coconut source)
        return _coconut_tail_call_of(Just)(glob[0])  #339 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mutate_glob, None, lambda: {"int": lambda: int, "Maybe": lambda: Maybe})  #337 (line in Coconut source)


    assert nothing == (_coconut_op_U3e_U3e_U3e_U3d)(nothing, mutate_glob)  #341 (line in Coconut source)
    assert glob[0] == 1, TYPE_CHECKING or _coconut_assert_msg('glob[0] == 1', 'glob[0]', glob[0])  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Monad)  #300 (line in Coconut source)


def test_do() -> None:  #345 (line in Coconut source)
    assert Left(3) == do([  #346 (line in Coconut source)
        Right(1),  #347 (line in Coconut source)
        Right(2),  #348 (line in Coconut source)
        Left(3),  #349 (line in Coconut source)
        Right(4)],  #350 (line in Coconut source)
        lambda *xs: error(repr(xs)))  #351 (line in Coconut source)
    @_coconut_partial(do, [Right(1), Right(2)])  #352 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "Either": lambda: not TYPE_CHECKING and Either, "T": lambda: not TYPE_CHECKING and T})  #353 (line in Coconut source)
    def right3(x: int, y: int) -> Either[T.Any, int]:  #353 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x + y)  #353 (line in Coconut source)

    assert right3 == Right(3)  #354 (line in Coconut source)

    @do  #356 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T, "float": lambda: not TYPE_CHECKING and float})  #357 (line in Coconut source)
    def safe_div(x: int, y: int) -> T.Generator[T.Any, T.Any, float]:  #357 (line in Coconut source)
        a = yield Just(x)  #358 (line in Coconut source)
        b = yield (nothing if y == 0 else Just(y))  #359 (line in Coconut source)
        return a / b  #360 (line in Coconut source)


    assert safe_div(6, 3) == Just(2.0)  #362 (line in Coconut source)
    assert safe_div(6, 0) == nothing  #363 (line in Coconut source)

    @do  #365 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int, "str": lambda: not TYPE_CHECKING and str})  #366 (line in Coconut source)
    def pairs() -> T.Generator[T.Any, T.Any, (_coconut.typing.Tuple[int, str])]:  #366 (line in Coconut source)
        x = yield [1, 2]  #367 (line in Coconut source)
        y = yield ["a", "b"]  #368 (line in Coconut source)
        return (x, y)  #369 (line in Coconut source)


    assert pairs() == [(1, "a"), (1, "b"), (2, "a"), (2, "b")]  #371 (line in Coconut source)

    @do  #373 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T, "_coconut": lambda: not TYPE_CHECKING and _coconut})  #374 (line in Coconut source)
    def pythagorean(n: int) -> T.Generator[T.Any, T.Any, (_coconut.typing.Tuple[int, int, int])]:  #374 (line in Coconut source)
        a = yield (list)(range(1, n))  #375 (line in Coconut source)
        b = yield (list)(range(a, n))  #376 (line in Coconut source)
        c = yield (list)(range(b, n))  #377 (line in Coconut source)
        yield guard(a**2 + b**2 == c**2)  #378 (line in Coconut source)
        return (a, b, c)  #379 (line in Coconut source)


    assert pythagorean(14) == [(3, 4, 5), (5, 12, 13), (6, 8, 10)]  #381 (line in Coconut source)

    @do  #383 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #384 (line in Coconut source)
    def no_binds() -> T.Generator[T.Any, T.Any, int]:  #384 (line in Coconut source)
        return 1  #385 (line in Coconut source)
        yield  #386 (line in Coconut source)


    assert no_binds() == pure(1)  #388 (line in Coconut source)
    assert (asTypeOf)(no_binds(), [0,]) == [1,]  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do)  #345 (line in Coconut source)


def test_Alternative() -> None:  #392 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(nothing, Just(1)) == Just(1)  #393 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(Just(2), Just(1)) == Just(2)  #394 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)([1,], [2,]) == [1, 2]  #395 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(Left(1), Right(2)) == Right(2)  #396 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(empty, Just(1)) == Just(1)  #397 (line in Coconut source)
    assert (_coconut_op_U3c_U7c_U3e)(Just(1), empty) == Just(1)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Alternative)  #392 (line in Coconut source)


def test_Foldable() -> None:  #401 (line in Coconut source)
    assert sequence_([[1,], [2,], [3,]]) == [(),]  #402 (line in Coconut source)
    assert sequence_([[1,], [], [3,]]) == []  #403 (line in Coconut source)
    assert sequence_([Just(1), Just(2), Just(3)]) == Just(())  #404 (line in Coconut source)
    assert sequence_([Just(1), nothing, Just(3)]) == nothing  #405 (line in Coconut source)
    assert sequence_([Right(1), Right(2), Right(3)]) == Right(())  #406 (line in Coconut source)
    assert sequence_([Right(1), Left(2), Right(3)]) == Left(2)  #407 (line in Coconut source)
    assert mapM_(Just, [1, 2, 3]) == Just(())  #408 (line in Coconut source)
    assert foldMap(lambda x: [x, x], [[1,], [2, 3]]) == [[1,], [1,], [2, 3], [2, 3]]  #409 (line in Coconut source)
    assert foldMap(lambda x: [x,], Just(1)) == [1,]  #410 (line in Coconut source)
    assert foldr((_coconut.operator.pow), 2, [1, 2, 3]) == 1  #411 (line in Coconut source)
    assert foldl((_coconut.operator.pow), 2, [1, 2, 3]) == 64  #412 (line in Coconut source)
    assert (list)(foldr(cons, [], [2, 3, 4])) == [2, 3, 4]  #413 (line in Coconut source)
    assert (list)(foldl(flip(cons), [], [2, 3, 4])) == [4, 3, 2]  #414 (line in Coconut source)
    assert foldr1((_coconut_minus), [10, 4, 3]) == 9  #415 (line in Coconut source)
    assert foldl1((_coconut_minus), [10, 4, 3]) == 3  #416 (line in Coconut source)
    assert null([])  #417 (line in Coconut source)
    assert not null([1,])  #418 (line in Coconut source)
    assert null(nothing)  #419 (line in Coconut source)
    assert not null(Just(1))  #420 (line in Coconut source)
    assert null(Left(1))  #421 (line in Coconut source)
    assert null(iter(()))  #422 (line in Coconut source)
    assert length([]) == 0  #423 (line in Coconut source)
    assert length([1, 2, 3]) == 3  #424 (line in Coconut source)
    assert length(Just(1)) == 1  #425 (line in Coconut source)
    assert length(Left(1)) == 0  #426 (line in Coconut source)
    assert length({1: "a", 2: "b"}) == 2  #427 (line in Coconut source)
    assert length((x for x in range(5))) == 5  #428 (line in Coconut source)
    assert (elem)(1, [1, 2, 3])  #429 (line in Coconut source)
    assert not ((elem)(1, [2, 3]))  #430 (line in Coconut source)
    assert (elem)(1, Just(1))  #431 (line in Coconut source)
    assert (elem)("a", {1: "a"})  #432 (line in Coconut source)
    assert maximum([1, 2, 3]) == 3  #433 (line in Coconut source)
    assert minimum([1, 2, 3]) == 1  #434 (line in Coconut source)
    assert sum([2, 3, 4]) == 9  #435 (line in Coconut source)
    assert product([2, 3, 4]) == 24  #436 (line in Coconut source)
    assert sum(Just(3)) == 3  #437 (line in Coconut source)
    assert product([]) == 1  #438 (line in Coconut source)
    assert (list)(toList(Just(1))) == [1,]  #439 (line in Coconut source)
    assert (list)(toList(Right(1))) == [1,]  #440 (line in Coconut source)
    assert (list)(toList(Left(1))) == []  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Foldable)  #401 (line in Coconut source)


@pytest.mark.parametrize("_sequence", [sequenceA, sequence])  #444 (line in Coconut source)
@_coconut_lazy_annotated  #445 (line in Coconut source)
def test_sequence(_sequence: T.Any) -> None:  #445 (line in Coconut source)
    assert _sequence([Just(1), nothing, Just(3)]) == nothing  #446 (line in Coconut source)
    assert _sequence([Right(1), Right(2), Left(3), Right(4)]) == Left(3)  #447 (line in Coconut source)
    assert _sequence([[1, 2, 3], [], [4,], [5, 6]]) == []  #448 (line in Coconut source)
    assert _sequence([Just(1), Just(2), Just(3)]) == Just([1, 2, 3])  #449 (line in Coconut source)
    assert _sequence((Just(1), Just(2))) == Just((1, 2))  #450 (line in Coconut source)
    assert _sequence([Right(1), Right(2), Right(3)]) == Right([1, 2, 3])  #451 (line in Coconut source)
    assert _sequence([[1, 2], [3,]]) == [[1, 3], [2, 3]]  #452 (line in Coconut source)
    assert _sequence(Just([1, 2])) == [Just(1), Just(2)]  #453 (line in Coconut source)
    assert (asTypeOf)(_sequence(nothing), []) == [nothing,]  #454 (line in Coconut source)
    assert _sequence({"a": Just(1), "b": Just(2)}) == Just({"a": 1, "b": 2})  #455 (line in Coconut source)
    assert (asTypeOf)(_sequence([]), Just(None)) == Just([])  #456 (line in Coconut source)



@pytest.mark.parametrize("_traverse", [traverse, mapM])  #459 (line in Coconut source)
@_coconut_lazy_annotated  #460 (line in Coconut source)
def test_traverse(_traverse: T.Any) -> None:  #460 (line in Coconut source)
    assert _traverse(lambda x: [x,], [1, 2, 3]) == [[1, 2, 3],]  #461 (line in Coconut source)
    assert _traverse(Just, [Just(1), nothing, Just(2)]) == Just(  #462 (line in Coconut source)
        [Just(1), nothing, Just(2)])  #463 (line in Coconut source)
    assert _traverse(lambda x: Just(x) if x > 0 else nothing, [1, 2]) == Just([1, 2])  #465 (line in Coconut source)
    assert _traverse(lambda x: Just(x) if x > 0 else nothing, [1, 0]) == nothing  #466 (line in Coconut source)



def test_Miscellaneous_functions() -> None:  #469 (line in Coconut source)
    assert id(10) == 10  #470 (line in Coconut source)
    assert const(10)(5) == 10  #471 (line in Coconut source)
    def _coconut_lambda_1(x: int):  #472 (line in Coconut source)
        return x + 1  #472 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"int": lambda: int})  #472 (line in Coconut source)



    assert ((dot)(abs, (_coconut_lambda_1)))(-3) == 2  #472 (line in Coconut source)
    assert flip((_coconut_minus))(10, 5) == -5  #473 (line in Coconut source)
    assert (apply)(abs, -2) == 2 == (_coconut_op_U24_U24)(abs, -2)  #474 (line in Coconut source)
    assert of((_coconut.operator.truediv), 6)(2) == 3  #475 (line in Coconut source)
    assert of(lambda x, y, z: (x, y, z), 1, 2)(3) == (1, 2, 3)  #476 (line in Coconut source)
    assert until(lambda x: x < 0, _coconut_partial(subtract, 1), 10) == -1  #477 (line in Coconut source)
    assert until(lambda x: x > 10**5, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 0) == 10**5 + 1  #478 (line in Coconut source)
    assert asTypeOf(5, 10) == 5  #479 (line in Coconut source)
    assert asTypeOf(pure([]), nothing) == Just([])  #480 (line in Coconut source)
    assert asTypeOf(fail("herp"), Right(1)) == Left("herp")  #481 (line in Coconut source)
    assert asTypeOf(mempty, Just([])) == nothing  #482 (line in Coconut source)

    class Test(_coconut.collections.namedtuple("Test", ('x',))):  #484 (line in Coconut source)
        __slots__ = ()  #484 (line in Coconut source)
        _coconut_is_data = True  #484 (line in Coconut source)
        __match_args__ = ('x',)  #484 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #484 (line in Coconut source)
        def __eq__(self, other):  #484 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #484 (line in Coconut source)
        def __hash__(self):  #484 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #484 (line in Coconut source)
        if not TYPE_CHECKING:  #484 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #484 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #484 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #484 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #484 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #484 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #484 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #484 (line in Coconut source)

        @staticmethod  #485 (line in Coconut source)
        @_coconut_tco  #486 (line in Coconut source)
        def __mempty__() -> T.Any:  #486 (line in Coconut source)
            return _coconut_tail_call_of(pure)(0)  #486 (line in Coconut source)


        @staticmethod  #488 (line in Coconut source)
        @_coconut_tco  #489 (line in Coconut source)
        def __pure__(x: T.Any) -> Test:  #489 (line in Coconut source)
            return _coconut_tail_call_of(Test)(x)  #489 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "Test": lambda: Test}, data_fields=('x',))  #489 (line in Coconut source)

    assert (asTypeOf)(mempty, Test(1)) == Test(0)  #491 (line in Coconut source)
    errs = [  #492 (line in Coconut source)
        raised(lambda: raise_error("derp"))  #493 (line in Coconut source)
        for raise_error in [error, errorWithoutStackTrace]]  #494 (line in Coconut source)
    assert and_(((isinstance)(err, ErrorCall) and str(err) == "derp" for err in errs)), errs  #496 (line in Coconut source)
    try:  #497 (line in Coconut source)
        undefined + 1  # pyright: ignore  #498 (line in Coconut source)
    except ErrorCall:  #499 (line in Coconut source)
        pass  #500 (line in Coconut source)
    except TypeError:  #501 (line in Coconut source)
        pass  #502 (line in Coconut source)
    else:  #503 (line in Coconut source)
        assert False  #504 (line in Coconut source)
    try:  #505 (line in Coconut source)
        bool(undefined)  #506 (line in Coconut source)
    except ErrorCall:  #507 (line in Coconut source)
        pass  #508 (line in Coconut source)
    else:  #509 (line in Coconut source)
        assert False  #510 (line in Coconut source)
    assert repr(undefined) == "undefined"  #511 (line in Coconut source)
    assert seq(1, 2) == 2  #512 (line in Coconut source)
    assert (cbv)(abs, -2) == 2  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Miscellaneous_functions)  #469 (line in Coconut source)


def test_currying() -> None:  #516 (line in Coconut source)
    assert curried((_coconut.operator.add))(1)(2) == 3 == curried((_coconut.operator.add))(1, 2)  #517 (line in Coconut source)
    add3 = curried(lambda x, y, z: x + y + z)  #518 (line in Coconut source)
    assert add3(1)(2)(3) == add3(1, 2)(3) == add3(1)(2, 3) == add3(1, 2, 3) == 6  #519 (line in Coconut source)
    assert uncurried(curried((_coconut.operator.add)))(1, 2) == 3  #520 (line in Coconut source)
    assert uncurried(lambda x: lambda y: x - y)(3, 2) == 1  #521 (line in Coconut source)
    assert of(lambda x: lambda y: x * y, 2, 3) == 6  #522 (line in Coconut source)
    assert of(lambda x, y=1: x + y, 1, y=2) == 3  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_currying)  #516 (line in Coconut source)


def test_List_operations() -> None:  #526 (line in Coconut source)
    assert (list)(cons(1, [2, 3])) == [1, 2, 3]  #527 (line in Coconut source)
    assert (list)(map(_coconut_partial((_coconut.operator.add), 1), [1, 2, 3])) == [2, 3, 4]  #528 (line in Coconut source)
    assert (list)((_coconut_op_U2b_U2b)([1, 2], [3, 4])) == [1, 2, 3, 4]  #529 (line in Coconut source)
    assert (_coconut_op_U2b_U2b)("ab", "cd") == "abcd"  #530 (line in Coconut source)
    assert (list)(filter(lambda x: x > 1, [1, 2, 3])) == [2, 3]  #531 (line in Coconut source)
    assert filter(((lambda _coconut_obj: _coconut_obj.isupper()) if TYPE_CHECKING else _coconut.operator.methodcaller("isupper")), "aBcD") == "BD"  #532 (line in Coconut source)
    assert head([1, 2, 3]) == 1  #533 (line in Coconut source)
    assert last([1, 2, 3]) == 3  #534 (line in Coconut source)
    assert tail([1, 2, 3]) == [2, 3]  #535 (line in Coconut source)
    assert init([1, 2, 3]) == [1, 2]  #536 (line in Coconut source)
    assert (_coconut_op_U21_U21)([1, 2, 3], 1) == 2 == (at)(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: 1, lambda: 2, lambda: 3)), 1)  #537 (line in Coconut source)
    assert reverse([1, 2, 3]) == [3, 2, 1]  #538 (line in Coconut source)
    assert reverse("abc") == "cba"  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_List_operations)  #526 (line in Coconut source)


def test_Special_folds() -> None:  #542 (line in Coconut source)
    assert and_([True, True])  #543 (line in Coconut source)
    assert or_([False, True])  #544 (line in Coconut source)
    assert any(_coconut_partial((_coconut.operator.eq), 2), [1, 2, 3])  #545 (line in Coconut source)
    assert not all(_coconut_partial((_coconut.operator.eq), 2), [1, 2, 3])  #546 (line in Coconut source)
    assert (list)(concat([])) == []  #547 (line in Coconut source)
    assert (list)(concat([[],])) == []  #548 (line in Coconut source)
    assert (list)(concat([[1,], [2, 3]])) == [1, 2, 3]  #549 (line in Coconut source)
    assert (list)(concatMap(lambda x: [x, x], [1, 2])) == [1, 1, 2, 2]  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Special_folds)  #542 (line in Coconut source)


def test_Scans() -> None:  #553 (line in Coconut source)
    assert (list)(scanl((_coconut.operator.add), 0, [1, 2, 3])) == [0, 1, 3, 6]  #554 (line in Coconut source)
    assert (list)(scanl1((_coconut.operator.add), [1, 2, 3])) == [1, 3, 6]  #555 (line in Coconut source)
    assert (list)(scanr((_coconut.operator.add), 0, [1, 2, 3])) == [6, 5, 3, 0]  #556 (line in Coconut source)
    assert (list)(scanr1((_coconut.operator.add), [1, 2, 3])) == [6, 5, 3]  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Scans)  #553 (line in Coconut source)


def test_Infinite_lists() -> None:  #560 (line in Coconut source)
    assert (list)((take)(3, iterate(_coconut_partial(subtract, 1), 3))) == [3, 2, 1]  #561 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(repeat(1), _coconut.slice(None, 3))) == [1, 1, 1] == replicate(3, 1)  #562 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(cycle([1, 2]), _coconut.slice(None, 4))) == [1, 2, 1, 2]  #563 (line in Coconut source)
    assert (list)(take(5, (map)(lambda x: x * x, enumFrom(1)))) == [1, 4, 9, 16, 25]  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Infinite_lists)  #560 (line in Coconut source)


def test_Sublists() -> None:  #567 (line in Coconut source)
    assert take(2, [1, 2, 3]) == [1, 2]  #568 (line in Coconut source)
    assert drop(2, [1, 2, 3]) == [3,]  #569 (line in Coconut source)
    assert take(-1, [1,]) == []  #570 (line in Coconut source)
    assert (fmap)(list, splitAt(2, [1, 2, 3, 4])) == ([1, 2], [3, 4])  #571 (line in Coconut source)
    assert (list)(takeWhile(lambda x: x < 2, [0, 1, 2, 3])) == [0, 1]  #572 (line in Coconut source)
    assert (list)(dropWhile(lambda x: x < 2, [0, 1, 2, 3])) == [2, 3]  #573 (line in Coconut source)
    assert span(lambda x: x < 2, [0, 1, 2, 3]) == ([0, 1], [2, 3])  #574 (line in Coconut source)
    assert break_(lambda x: x > 2, [1, 2, 3]) == ([1, 2], [3,])  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Sublists)  #567 (line in Coconut source)


def test_Searching_lists() -> None:  #578 (line in Coconut source)
    assert (notElem)(10, [1, 2, 3])  #579 (line in Coconut source)
    assert lookup("b", [("a", 1), ("b", 2), ("c", 3)]) == Just(2)  #580 (line in Coconut source)
    assert lookup("b", [("a", 1),]) == nothing  #581 (line in Coconut source)
    assert lookup("a", []) == nothing  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Searching_lists)  #578 (line in Coconut source)


def test_Zipping_and_unzipping_lists() -> None:  #585 (line in Coconut source)
    assert (list)(zip([1, 2], [3, 4])) == [(1, 3), (2, 4)]  #586 (line in Coconut source)
    assert unzip([(1, 3), (2, 4)]) == ([1, 2], [3, 4])  #587 (line in Coconut source)
    assert (list)(zip3([1, 2], [3, 4], [5, 6])) == [(1, 3, 5), (2, 4, 6)]  #588 (line in Coconut source)
    assert unzip3([(1, 3, 5), (2, 4, 6)]) == ([1, 2], [3, 4], [5, 6])  #589 (line in Coconut source)
    assert (list)(zipWith((_coconut.operator.add), [1, 2], [10, 20])) == [11, 22]  #590 (line in Coconut source)
    assert (list)(zipWith3(lambda x, y, z: x + y + z, [1, 2], [10, 20], [100, 200])) == [  #591 (line in Coconut source)
        111, 222]  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Zipping_and_unzipping_lists)  #585 (line in Coconut source)


def test_Functions_on_strings() -> None:  #596 (line in Coconut source)
    assert lines("\nabc\ndef\n") == ["", "abc", "def"]  #597 (line in Coconut source)
    assert lines("") == []  #598 (line in Coconut source)
    assert lines("a\n\nb") == ["a", "", "b"]  #599 (line in Coconut source)
    assert words(" abc def ") == ["abc", "def"]  #600 (line in Coconut source)
    assert unlines(["abc", "def"]) == "abc\ndef\n"  #601 (line in Coconut source)
    assert unlines(["abc",]) == "abc\n"  #602 (line in Coconut source)
    assert unlines([]) == ""  #603 (line in Coconut source)
    assert unwords(["abc", "def"]) == "abc def"  #604 (line in Coconut source)
    assert unwords(["abc",]) == "abc"  #605 (line in Coconut source)
    assert unwords([]) == ""  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Functions_on_strings)  #596 (line in Coconut source)


def test_Show() -> None:  #609 (line in Coconut source)
    assert show(1) == "1"  #610 (line in Coconut source)
    assert show("abc") == '"abc"'  #611 (line in Coconut source)
    assert show('a"b\n') == '"a\\"b\\n"'  #612 (line in Coconut source)
    assert show(Just(-1)) == "Just (-1)"  #613 (line in Coconut source)
    assert show(Just(Just([1, 2]))) == "Just (Just [1,2])"  #614 (line in Coconut source)
    assert show(Left((1, "a"))) == 'Left (1,"a")'  #615 (line in Coconut source)
    assert show(nothing) == "Nothing"  #616 (line in Coconut source)
    assert show([lt, eq, gt]) == "[LT,EQ,GT]"  #617 (line in Coconut source)
    assert show(True) == "True"  #618 (line in Coconut source)
    assert show(None) == "()" == show(())  #619 (line in Coconut source)
    assert show((over)(1, 3)) == "1 % 3"  #620 (line in Coconut source)
    assert show(Just((over)(-1, 3))) == "Just ((-1) % 3)"  #621 (line in Coconut source)
    assert show(0.1) == "0.1"  #622 (line in Coconut source)
    assert show(0.01) == "1.0e-2"  #623 (line in Coconut source)
    assert show(1e7) == "1.0e7"  #624 (line in Coconut source)
    assert show(1234567.0) == "1234567.0"  #625 (line in Coconut source)
    assert show(-1.5) == "-1.5"  #626 (line in Coconut source)
    assert show(float("inf")) == "Infinity"  #627 (line in Coconut source)
    assert show({1: "a"}) == 'fromList [(1,"a")]'  #628 (line in Coconut source)
    assert show("\xe9" + "1") == '"\\233\\&1"'  #629 (line in Coconut source)
    assert show("123") == '"123"'  #630 (line in Coconut source)
    assert show("\x0eH\x0f1") == r'"\SO\&H\SI1"'  #631 (line in Coconut source)
    assert show(pure(1)) == "pure 1"  #632 (line in Coconut source)
    assert shows(3)("abc") == "3abc"  #633 (line in Coconut source)
    assert showList([1,])("abc") == "[1]abc"  #634 (line in Coconut source)
    assert showList(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: 1, lambda: 2)))("") == "[1,2]"  #635 (line in Coconut source)
    assert showString("abc")("def") == "abcdef"  #636 (line in Coconut source)
    assert showChar("a")("bcd") == "abcd"  #637 (line in Coconut source)
    assert showParen(True, showString("abc"))("def") == "(abc)def"  #638 (line in Coconut source)
    assert showParen(False, showString("abc"))("def") == "abcdef"  #639 (line in Coconut source)
    assert showsPrec(11, -5)("") == "(-5)"  #640 (line in Coconut source)

    class P(_coconut.collections.namedtuple("P", ('x', 'y'))):  #642 (line in Coconut source)
        __slots__ = ()  #642 (line in Coconut source)
        _coconut_is_data = True  #642 (line in Coconut source)
        __match_args__ = ('x', 'y')  #642 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #642 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #642 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #642 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #642 (line in Coconut source)
        def __eq__(self, other):  #642 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #642 (line in Coconut source)
        def __hash__(self):  #642 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #642 (line in Coconut source)
        if not TYPE_CHECKING:  #642 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #642 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #642 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #642 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #642 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #642 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #642 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #642 (line in Coconut source)

        def __show__(self) -> str:  #643 (line in Coconut source)
            return "P!"  #643 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str}, data_fields=('x', 'y'))  #643 (line in Coconut source)

    assert show(Just(P(1, 2))) == "Just P!"  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Show)  #609 (line in Coconut source)


def test_Read() -> None:  #648 (line in Coconut source)
    assert read("[]") == []  #649 (line in Coconut source)
    assert read("10") == 10  #650 (line in Coconut source)
    assert read("-10") == -10  #651 (line in Coconut source)
    assert read(' "abc" ') == "abc"  #652 (line in Coconut source)
    assert read("Just (-1)") == Just(-1)  #653 (line in Coconut source)
    assert read("[Left 1,Right (Just LT)]") == [Left(1), Right(Just(lt))]  #654 (line in Coconut source)
    assert read("(1,True,'x')") == (1, True, "x")  #655 (line in Coconut source)
    assert read("1 % 3") == (over)(1, 3)  #656 (line in Coconut source)
    assert read("1", float) == 1.0  #657 (line in Coconut source)
    assert read("1.5e3") == 1500.0  #658 (line in Coconut source)
    xs = [  #659 (line in Coconut source)
        Just([1, 2]), (nothing, "a\nb"), [lt, gt], Left((over)(-1, 2)), 1.0e-2, {1: (2, 3)}]  #660 (line in Coconut source)
    assert [read(show(x)) for x in xs] == xs  #662 (line in Coconut source)
    bads = ["Just", "[1,", "Foo 1", "1 2"]  #663 (line in Coconut source)
    assert (  #664 (line in Coconut source)
        [(isinstance)(raised(lambda: read(bad)), ValueError) for bad in bads]  #665 (line in Coconut source)
        == [True,] * len(bads))  #666 (line in Coconut source)
    try:  #668 (line in Coconut source)
        read("1", str)  #669 (line in Coconut source)
    except ValueError:  #670 (line in Coconut source)
        pass  #671 (line in Coconut source)
    else:  #672 (line in Coconut source)
        assert False  #673 (line in Coconut source)
    assert reads("1 rest") == [(1, " rest"),]  #674 (line in Coconut source)
    assert lex(" hello world") == [("hello", " world"),]  #675 (line in Coconut source)
    assert lex("<= 1") == [("<=", " 1"),]  #676 (line in Coconut source)
    assert lex("") == [("", ""),]  #677 (line in Coconut source)
    assert lex("12.5e-3 x") == [("12.5e-3", " x"),]  #678 (line in Coconut source)
    assert lex("'a' b") == [("'a'", " b"),]  #679 (line in Coconut source)
    assert readParen(True, reads)("(1) x") == [(1, " x"),]  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Read)  #648 (line in Coconut source)


def test_IO() -> None:  #683 (line in Coconut source)
    assert unIO(pure(5)) == 5  #684 (line in Coconut source)
    assert unIO(mempty) == mempty  #685 (line in Coconut source)
    assert unIO(mappend(mempty, asIO(pure(gt)))) == gt  #686 (line in Coconut source)
    assert unIO((fmap)(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()), pure(5))) == 10  #687 (line in Coconut source)
    try:  #688 (line in Coconut source)
        unIO(fail("herp"))  #689 (line in Coconut source)
    except IOError as err:  #690 (line in Coconut source)
        assert str(err) == "herp"  #691 (line in Coconut source)
    else:  #692 (line in Coconut source)
        assert False, "expected error"  #693 (line in Coconut source)
    assert 6 == unIO((_coconut_op_U3e_U3e_U3e_U3d)(pure(5), (lambda x: pure(x + 1))))  #694 (line in Coconut source)
    @_coconut_partial(do, [asIO(pure(1)), pure(2)])  #695 (line in Coconut source)
    @_coconut_tco  #696 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #696 (line in Coconut source)
    def three(x1: int, x2: int) -> T.Any:  #696 (line in Coconut source)
        return _coconut_tail_call_of(pure)(x1 + x2)  #696 (line in Coconut source)

    assert unIO(three) == 3  #697 (line in Coconut source)
    # IO is stack-safe
    assert unIO(mapM_(pure, range(10**5))) == ()  #699 (line in Coconut source)
    assert (  #700 (line in Coconut source)
        unIO(foldl(lambda acc, x: (_coconut_op_U3e_U3e_U3e_U3d)(acc, (lambda y: pure(x + y))), pure(0), range(10**4)))  #701 (line in Coconut source)
        == sum(range(10**4)))  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IO)  #683 (line in Coconut source)


def test_IO_output(capsys: T.Any) -> None:  #706 (line in Coconut source)
    unIO((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(putStrLn("hello"), putStr("a")), print(Just("b"))), mapM_(print, [1, 2])))  #707 (line in Coconut source)
    assert capsys.readouterr().out == 'hello\naJust "b"\n1\n2\n'  #708 (line in Coconut source)

    @runIO  #710 (line in Coconut source)
    @do  #711 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #712 (line in Coconut source)
    def main() -> T.Generator[T.Any, T.Any, int]:  #712 (line in Coconut source)
        yield putStrLn("start")  #713 (line in Coconut source)
        x = yield pure(1)  #714 (line in Coconut source)
        yield print(x)  #715 (line in Coconut source)
        return x + 1  #716 (line in Coconut source)


    assert main() == 2  #718 (line in Coconut source)
    assert capsys.readouterr().out == "start\n1\n"  #719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IO_output)  #706 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #722 (line in Coconut source)
    path = str(tmp_path / "test.txt")  #723 (line in Coconut source)
    unIO((_coconut_op_U3e_U3e_U3e)(writeFile(path, "a\n"), appendFile(path, "b\n")))  #724 (line in Coconut source)
    assert unIO(readFile(path)) == "a\nb\n"  #725 (line in Coconut source)
    assert unIO((fmap)(lines, readFile(path))) == ["a", "b"]  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #722 (line in Coconut source)


def test_Exception_handling() -> None:  #729 (line in Coconut source)
    try:  #730 (line in Coconut source)
        unIO(ioError(IOError("derp")))  #731 (line in Coconut source)
    except IOError as err:  #732 (line in Coconut source)
        assert str(err) == "derp"  #733 (line in Coconut source)
    else:  #734 (line in Coconut source)
        assert False, "expected error"  #735 (line in Coconut source)
    assert (isinstance)(userError("derp"), IOError)  #736 (line in Coconut source)
    assert str(userError("derp")) == "derp"  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Exception_handling)  #729 (line in Coconut source)


def test_function_monad() -> None:  #740 (line in Coconut source)
    assert liftA2((_coconut_comma_op), id, id)(1) == (1, 1) == lift((_coconut_comma_op))(ident, ident)(1)  #741 (line in Coconut source)
    assert ((fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))(3) == 7  #742 (line in Coconut source)
    assert pure(5)(10) == 5  #743 (line in Coconut source)
    assert ((ap)(_coconut_partial(_coconut_partial, (_coconut.operator.mul)), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))(3) == 12 == (((_coconut_op_U3e_U3e_U3e_U3d)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), _coconut_partial(_coconut_partial, (_coconut.operator.mul)))))(3)  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_function_monad)  #740 (line in Coconut source)


def test_deriving() -> None:  #747 (line in Coconut source)
    @deriving(Ord, Enum, Bounded, Read)  #748 (line in Coconut source)
    @_coconut.class_named(_coconut_py_str('Color'))  #749 (line in Coconut source)
    class _coconut_union_Color(_coconut.union_base):  #749 (line in Coconut source)
        __slots__ = ()  #749 (line in Coconut source)
        if TYPE_CHECKING:  #749 (line in Coconut source)
            __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Red], _coconut.typing.Type[Green], _coconut.typing.Type[Blue]], ...]]'  #749 (line in Coconut source)
            __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #749 (line in Coconut source)
        else:  #749 (line in Coconut source)
            _coconut_union_variants = ('Red', 'Green', 'Blue')  #749 (line in Coconut source)
    class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #750 (line in Coconut source)
        __slots__ = ()  #750 (line in Coconut source)
        _coconut_is_data = True  #750 (line in Coconut source)
        __match_args__ = ()  #750 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #750 (line in Coconut source)
        def __eq__(self, other):  #750 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #750 (line in Coconut source)
        def __hash__(self):  #750 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #750 (line in Coconut source)
        if not TYPE_CHECKING:  #750 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #750 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #750 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #750 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #750 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #750 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #750 (line in Coconut source)

    class Green(_coconut_union_Color, _coconut.collections.namedtuple("Green", ()), _coconut.union_variant):  #751 (line in Coconut source)
        __slots__ = ()  #751 (line in Coconut source)
        _coconut_is_data = True  #751 (line in Coconut source)
        __match_args__ = ()  #751 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #751 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #751 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #751 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #751 (line in Coconut source)
        def __eq__(self, other):  #751 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #751 (line in Coconut source)
        def __hash__(self):  #751 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #751 (line in Coconut source)
        if not TYPE_CHECKING:  #751 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #751 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #751 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #751 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #751 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #751 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #751 (line in Coconut source)

    class Blue(_coconut_union_Color, _coconut.collections.namedtuple("Blue", ()), _coconut.union_variant):  #752 (line in Coconut source)
        __slots__ = ()  #752 (line in Coconut source)
        _coconut_is_data = True  #752 (line in Coconut source)
        __match_args__ = ()  #752 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #752 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #752 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #752 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #752 (line in Coconut source)
        def __eq__(self, other):  #752 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #752 (line in Coconut source)
        def __hash__(self):  #752 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #752 (line in Coconut source)
        if not TYPE_CHECKING:  #752 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #752 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #752 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #752 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #752 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #752 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #752 (line in Coconut source)


    if TYPE_CHECKING:  #749 (line in Coconut source)
        Color = Red | Green | Blue  #749 (line in Coconut source)
    else:  #749 (line in Coconut source)
        _coconut_union_Color.__union_variants__ = (Red, Green, Blue)  #749 (line in Coconut source)
        _coconut_union_Color.__union__ = _coconut_union_Color  #749 (line in Coconut source)
        Color = _coconut_union_Color  #749 (line in Coconut source)

    assert Red() < Green() < Blue()  #754 (line in Coconut source)
    assert minBound(Color) == Red()  #755 (line in Coconut source)
    assert maxBound(Green()) == Blue()  #756 (line in Coconut source)
    assert (list)(enumFrom(Green())) == [Green(), Blue()]  #757 (line in Coconut source)
    assert succ(Red()) == Green()  #758 (line in Coconut source)
    assert toEnum(2, Color) == Blue()  #759 (line in Coconut source)
    assert fromEnum(Blue()) == 2  #760 (line in Coconut source)
    assert read("[Red,Blue]") == [Red(), Blue()]  #761 (line in Coconut source)
    assert show(Green()) == "Green"  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deriving)  #747 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #766 (line in Coconut source)
if TYPE_CHECKING:  #766 (line in Coconut source)
    class _coconut_data_fields_Pt(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #766 (line in Coconut source)
        __match_args__ = ('x', 'y')  #766 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', y: '_coconut_typevar_A_0'):  #766 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #766 (line in Coconut source)
        @_coconut.property  #766 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #766 (line in Coconut source)
            raise _coconut.NotImplementedError()  #766 (line in Coconut source)
        @_coconut.property  #766 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_0':  #766 (line in Coconut source)
            raise _coconut.NotImplementedError()  #766 (line in Coconut source)
else:  #766 (line in Coconut source)
    class _coconut_data_fields_Pt(_coconut.NamedTuple("Pt", [("x", '_coconut_typevar_A_0'), ("y", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #766 (line in Coconut source)
        __slots__ = ()  #766 (line in Coconut source)
@deriving(Ord, Read)  #765 (line in Coconut source)
class Pt(_coconut_data_fields_Pt[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #766 (line in Coconut source)
    __slots__ = ()  #766 (line in Coconut source)
    _coconut_is_data = True  #766 (line in Coconut source)
    __match_args__ = ('x', 'y')  #766 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #766 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #766 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #766 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #766 (line in Coconut source)
    def __eq__(self, other):  #766 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #766 (line in Coconut source)
    def __hash__(self):  #766 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #766 (line in Coconut source)
    if not TYPE_CHECKING:  #766 (line in Coconut source)
        x: _coconut_typevar_A_0  #766 (line in Coconut source)
        y: _coconut_typevar_A_0  #766 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #766 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #766 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #766 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #766 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #766 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #766 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #766 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #766 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #766 (line in Coconut source)


def test_deriving_for_one_constructor() -> None:  #769 (line in Coconut source)
    assert read("Pt 1 (-2)") == Pt(1, -2)  #770 (line in Coconut source)
    assert Pt(1, 2) < Pt(1, 3) <= Pt(1, 3) and max(Pt(0, 9), Pt(1, 0)) == Pt(1, 0)  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deriving_for_one_constructor)  #769 (line in Coconut source)


def test_deriving_errors() -> None:  #774 (line in Coconut source)
    assert "import Ord, and give that" in str(raised(lambda: deriving("Ord")))  #775 (line in Coconut source)
    assert "cannot derive Pt (can derive Eq, " in str(raised(lambda: deriving(Pt)))  #776 (line in Coconut source)
    assert "nullary, unlike Pt" in str(raised(lambda: deriving(Enum)(Pt)))  #777 (line in Coconut source)
    assert "nullary, unlike Shape" in str(raised(lambda: toEnum(0, Shape)))  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deriving_errors)  #774 (line in Coconut source)


@deriving(Enum)  #781 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Shape'))  #782 (line in Coconut source)
class _coconut_union_Shape(_coconut.union_base):  #782 (line in Coconut source)
    __slots__ = ()  #782 (line in Coconut source)
    if TYPE_CHECKING:  #782 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Dot], _coconut.typing.Type[Circle]], ...]]'  #782 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #782 (line in Coconut source)
    else:  #782 (line in Coconut source)
        _coconut_union_variants = ('Dot', 'Circle')  #782 (line in Coconut source)
class Dot(_coconut_union_Shape, _coconut.collections.namedtuple("Dot", ()), _coconut.union_variant):  #783 (line in Coconut source)
    __slots__ = ()  #783 (line in Coconut source)
    _coconut_is_data = True  #783 (line in Coconut source)
    __match_args__ = ()  #783 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #783 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #783 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #783 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #783 (line in Coconut source)
    def __eq__(self, other):  #783 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #783 (line in Coconut source)
    def __hash__(self):  #783 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #783 (line in Coconut source)
    if not TYPE_CHECKING:  #783 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #783 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #783 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #783 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #783 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #783 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #783 (line in Coconut source)

class Circle(_coconut_union_Shape, _coconut.NamedTuple("Circle", [("radius", 'float')]), _coconut.union_variant):  #784 (line in Coconut source)
    __slots__ = ()  #784 (line in Coconut source)
    _coconut_is_data = True  #784 (line in Coconut source)
    __match_args__ = ('radius',)  #784 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #784 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #784 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #784 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #784 (line in Coconut source)
    def __eq__(self, other):  #784 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #784 (line in Coconut source)
    def __hash__(self):  #784 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #784 (line in Coconut source)
    if not TYPE_CHECKING:  #784 (line in Coconut source)
        radius: float  #784 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #784 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #784 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #784 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #784 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #784 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #784 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #784 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #784 (line in Coconut source)


if TYPE_CHECKING:  #782 (line in Coconut source)
    Shape: _coconut.typing.TypeAlias = Dot | Circle  #782 (line in Coconut source)
else:  #782 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Dot, Circle)  #782 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #782 (line in Coconut source)
    Shape = _coconut_union_Shape  #782 (line in Coconut source)

class Described(T.Protocol):  #787 (line in Coconut source)
    """A program's own class, which says what a value is made of."""  #788 (line in Coconut source)
    def described(self) -> str:  #789 (line in Coconut source)
        return "?"  #789 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #789 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #789 (line in Coconut source)

@derivable(Described)  #792 (line in Coconut source)
@_coconut_lazy_annotated  #793 (line in Coconut source)
def _(tp: T.Any) -> None:  #793 (line in Coconut source)
    tp.described = lambda self: (f"{type(self).__name__}, one of {len(constructors_of(tp))}, with {', '.join(self._fields) or 'no fields'}")  # NOQA (deriving a method)  #794 (line in Coconut source)



@deriving(Described, Eq, Show)  #799 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Animal'))  #800 (line in Coconut source)
class _coconut_union_Animal(_coconut.union_base):  #800 (line in Coconut source)
    __slots__ = ()  #800 (line in Coconut source)
    if TYPE_CHECKING:  #800 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Cat], _coconut.typing.Type[Fish]], ...]]'  #800 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Animal]]'  #800 (line in Coconut source)
    else:  #800 (line in Coconut source)
        _coconut_union_variants = ('Cat', 'Fish')  #800 (line in Coconut source)
class Cat(_coconut_union_Animal, _coconut.NamedTuple("Cat", [("name", 'str'), ("lives", 'int')]), _coconut.union_variant):  #801 (line in Coconut source)
    __slots__ = ()  #801 (line in Coconut source)
    _coconut_is_data = True  #801 (line in Coconut source)
    __match_args__ = ('name', 'lives')  #801 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #801 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #801 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #801 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #801 (line in Coconut source)
    def __eq__(self, other):  #801 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #801 (line in Coconut source)
    def __hash__(self):  #801 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #801 (line in Coconut source)
    if not TYPE_CHECKING:  #801 (line in Coconut source)
        name: str  #801 (line in Coconut source)
        lives: int  #801 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #801 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #801 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #801 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #801 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #801 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, lives,) = _coconut.data_field_getters(2)  #801 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #801 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'lives'))  #801 (line in Coconut source)
class Fish(_coconut_union_Animal, _coconut.collections.namedtuple("Fish", ()), _coconut.union_variant):  #802 (line in Coconut source)
    __slots__ = ()  #802 (line in Coconut source)
    _coconut_is_data = True  #802 (line in Coconut source)
    __match_args__ = ()  #802 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #802 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #802 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #802 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #802 (line in Coconut source)
    def __eq__(self, other):  #802 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #802 (line in Coconut source)
    def __hash__(self):  #802 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #802 (line in Coconut source)
    if not TYPE_CHECKING:  #802 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #802 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #802 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #802 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #802 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #802 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #802 (line in Coconut source)



if TYPE_CHECKING:  #800 (line in Coconut source)
    Animal: _coconut.typing.TypeAlias = Cat | Fish  #800 (line in Coconut source)
else:  #800 (line in Coconut source)
    _coconut_union_Animal.__union_variants__ = (Cat, Fish)  #800 (line in Coconut source)
    _coconut_union_Animal.__union__ = _coconut_union_Animal  #800 (line in Coconut source)
    Animal = _coconut_union_Animal  #800 (line in Coconut source)

def test_derivable() -> None:  #805 (line in Coconut source)
    cat: T.Any = Cat("Tom", 9)  #806 (line in Coconut source)
    fish: T.Any = Fish()  #807 (line in Coconut source)
    assert (  #808 (line in Coconut source)
        cat.described() == "Cat, one of 2, with name, lives"  #809 (line in Coconut source)
        and fish.described() == "Fish, one of 2, with no fields")  #810 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_derivable)  #805 (line in Coconut source)


def lipstick() -> T.Any:  #814 (line in Coconut source)
    @deriving(Read)  #815 (line in Coconut source)
    @_coconut.class_named(_coconut_py_str('Lipstick'))  #816 (line in Coconut source)
    class _coconut_union_Lipstick(_coconut.union_base):  #816 (line in Coconut source)
        __slots__ = ()  #816 (line in Coconut source)
        if TYPE_CHECKING:  #816 (line in Coconut source)
            __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Rouge], _coconut.typing.Type[Vivid]], ...]]'  #816 (line in Coconut source)
            __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Lipstick]]'  #816 (line in Coconut source)
        else:  #816 (line in Coconut source)
            _coconut_union_variants = ('Rouge', 'Vivid')  #816 (line in Coconut source)
    class Rouge(_coconut_union_Lipstick, _coconut.collections.namedtuple("Rouge", ()), _coconut.union_variant):  #817 (line in Coconut source)
        __slots__ = ()  #817 (line in Coconut source)
        _coconut_is_data = True  #817 (line in Coconut source)
        __match_args__ = ()  #817 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #817 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #817 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #817 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #817 (line in Coconut source)
        def __eq__(self, other):  #817 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #817 (line in Coconut source)
        def __hash__(self):  #817 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #817 (line in Coconut source)
        if not TYPE_CHECKING:  #817 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #817 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #817 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #817 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #817 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #817 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #817 (line in Coconut source)

    class Vivid(_coconut_union_Lipstick, _coconut.collections.namedtuple("Vivid", ()), _coconut.union_variant):  #818 (line in Coconut source)
        __slots__ = ()  #818 (line in Coconut source)
        _coconut_is_data = True  #818 (line in Coconut source)
        __match_args__ = ()  #818 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #818 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #818 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #818 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #818 (line in Coconut source)
        def __eq__(self, other):  #818 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #818 (line in Coconut source)
        def __hash__(self):  #818 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #818 (line in Coconut source)
        if not TYPE_CHECKING:  #818 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #818 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #818 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #818 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #818 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #818 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #818 (line in Coconut source)


    if TYPE_CHECKING:  #816 (line in Coconut source)
        Lipstick = Rouge | Vivid  #816 (line in Coconut source)
    else:  #816 (line in Coconut source)
        _coconut_union_Lipstick.__union_variants__ = (Rouge, Vivid)  #816 (line in Coconut source)
        _coconut_union_Lipstick.__union__ = _coconut_union_Lipstick  #816 (line in Coconut source)
        Lipstick = _coconut_union_Lipstick  #816 (line in Coconut source)

    return Lipstick  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lipstick)  #814 (line in Coconut source)


def wine() -> T.Any:  #823 (line in Coconut source)
    @deriving(Read)  #824 (line in Coconut source)
    @_coconut.class_named(_coconut_py_str('Wine'))  #825 (line in Coconut source)
    class _coconut_union_Wine(_coconut.union_base):  #825 (line in Coconut source)
        __slots__ = ()  #825 (line in Coconut source)
        if TYPE_CHECKING:  #825 (line in Coconut source)
            __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Rouge], _coconut.typing.Type[Bottles], _coconut.typing.Type[Node]], ...]]'  #825 (line in Coconut source)
            __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Wine]]'  #825 (line in Coconut source)
        else:  #825 (line in Coconut source)
            _coconut_union_variants = ('Rouge', 'Bottles', 'Node')  #825 (line in Coconut source)
    class Rouge(_coconut_union_Wine, _coconut.collections.namedtuple("Rouge", ()), _coconut.union_variant):  #826 (line in Coconut source)
        __slots__ = ()  #826 (line in Coconut source)
        _coconut_is_data = True  #826 (line in Coconut source)
        __match_args__ = ()  #826 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #826 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #826 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #826 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #826 (line in Coconut source)
        def __eq__(self, other):  #826 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #826 (line in Coconut source)
        def __hash__(self):  #826 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #826 (line in Coconut source)
        if not TYPE_CHECKING:  #826 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #826 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #826 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #826 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #826 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #826 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #826 (line in Coconut source)

    class Bottles(_coconut_union_Wine, _coconut.NamedTuple("Bottles", [("n", 'int')]), _coconut.union_variant):  #827 (line in Coconut source)
        __slots__ = ()  #827 (line in Coconut source)
        _coconut_is_data = True  #827 (line in Coconut source)
        __match_args__ = ('n',)  #827 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #827 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #827 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #827 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #827 (line in Coconut source)
        def __eq__(self, other):  #827 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #827 (line in Coconut source)
        def __hash__(self):  #827 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #827 (line in Coconut source)
        if not TYPE_CHECKING:  #827 (line in Coconut source)
            n: int  #827 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #827 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #827 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #827 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #827 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #827 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #827 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #827 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"int": lambda: int}, data_fields=('n',))  #827 (line in Coconut source)
    class Node(_coconut_union_Wine, _coconut.NamedTuple("Node", [("x", 'int')]), _coconut.union_variant):  #828 (line in Coconut source)
        __slots__ = ()  #828 (line in Coconut source)
        _coconut_is_data = True  #828 (line in Coconut source)
        __match_args__ = ('x',)  #828 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #828 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #828 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #828 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #828 (line in Coconut source)
        def __eq__(self, other):  #828 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #828 (line in Coconut source)
        def __hash__(self):  #828 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #828 (line in Coconut source)
        if not TYPE_CHECKING:  #828 (line in Coconut source)
            x: int  #828 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #828 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #828 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #828 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #828 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #828 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #828 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #828 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"int": lambda: int}, data_fields=('x',))  #828 (line in Coconut source)

    if TYPE_CHECKING:  #825 (line in Coconut source)
        Wine = Rouge | Bottles | Node  #825 (line in Coconut source)
    else:  #825 (line in Coconut source)
        _coconut_union_Wine.__union_variants__ = (Rouge, Bottles, Node)  #825 (line in Coconut source)
        _coconut_union_Wine.__union__ = _coconut_union_Wine  #825 (line in Coconut source)
        Wine = _coconut_union_Wine  #825 (line in Coconut source)

    return Wine  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wine)  #823 (line in Coconut source)


def test_reading_constructors_with_the_same_name() -> None:  #833 (line in Coconut source)
    types = [lipstick(), wine()]  #834 (line in Coconut source)
    assert (isinstance)(raised(lambda: read("Rouge")), ValueError)  #835 (line in Coconut source)
    assert [(issubclass)(type(read("Rouge", tp)), tp) for tp in types] == [True, True]  #836 (line in Coconut source)
    assert read("Bottles 2").n == 2  #837 (line in Coconut source)
    # the prelude's own constructors don't get in the way of a program's
    assert (issubclass)(type(read("Vivid")), types[0]) and read("Dull") == Dull()  #839 (line in Coconut source)
    assert (  #840 (line in Coconut source)
        read("Node 5").x == 5  #841 (line in Coconut source)
        and read("Node {rootLabel = 1, subForest = []}") == Tree.Node(1, []))  #842 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading_constructors_with_the_same_name)  #833 (line in Coconut source)


def test_definesBind() -> None:  #846 (line in Coconut source)
    @definesBind  #847 (line in Coconut source)
    class FunctionMonad(_coconut.collections.namedtuple("FunctionMonad", ('func',))):  #848 (line in Coconut source)
        __slots__ = ()  #848 (line in Coconut source)
        _coconut_is_data = True  #848 (line in Coconut source)
        __match_args__ = ('func',)  #848 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #848 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #848 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #848 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #848 (line in Coconut source)
        def __eq__(self, other):  #848 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #848 (line in Coconut source)
        def __hash__(self):  #848 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #848 (line in Coconut source)
        if not TYPE_CHECKING:  #848 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #848 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #848 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #848 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #848 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #848 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #848 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #848 (line in Coconut source)

        @staticmethod  #849 (line in Coconut source)
        @_coconut_tco  #850 (line in Coconut source)
        def __pure__(x: T.Any) -> FunctionMonad:  #850 (line in Coconut source)
            return _coconut_tail_call_of(FunctionMonad)(lambda e: x)  #851 (line in Coconut source)


        @_coconut_tco  #853 (line in Coconut source)
        def __bind__(self, f: T.Any) -> FunctionMonad:  #853 (line in Coconut source)
            return _coconut_tail_call_of(FunctionMonad)(lambda r: (((f)((self.func)(r))).func)(r))  #854 (line in Coconut source)


        @_coconut_tco  #856 (line in Coconut source)
        def __call__(self, *args: T.Any) -> T.Any:  #856 (line in Coconut source)
            return _coconut_tail_call_of(self.func)(*args)  #857 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "FunctionMonad": lambda: FunctionMonad}, data_fields=('func',))  #857 (line in Coconut source)

    assert 8 == ((fmap)(_coconut_partial((_coconut.operator.mul), 2), FunctionMonad(_coconut_partial((_coconut.operator.add), 1))))(3)  # type: ignore  #859 (line in Coconut source)
    assert 6 == ((join)(FunctionMonad(lambda x: FunctionMonad(lambda y: x + y))))(3)  #860 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_definesBind)  #846 (line in Coconut source)
