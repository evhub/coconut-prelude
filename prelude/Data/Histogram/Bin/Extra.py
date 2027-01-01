#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb1a8270f

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Histogram/Bin/Extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Histogram.Bin.Extra: bins for pairs of enumerations, and bins in another
order.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

from prelude.base.classes import liftA2  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.enum import fromEnum  #9 (line in Coconut source)
from prelude.base.enum import toEnum  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import flip  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Data.Histogram.Bin.Bin2D import Bin2D  #13 (line in Coconut source)
from prelude.Data.Histogram.Bin.BinI import binI  #14 (line in Coconut source)
from prelude.Data.Histogram.Bin.BinI import BinI  #14 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import Bin  #15 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import fromIndex  #15 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import IntervalBin  #15 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import nBins  #15 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import toIndex  #15 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import UniformBin  #15 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import keyword  #23 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import readBin  #23 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import value  #23 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import pfail  #24 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import ReadPrec  #24 (line in Coconut source)
from prelude.util import type_parts  #25 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    def fromEnum2D(x: T.Any) -> (_coconut.typing.Tuple[int, int]):  #28 (line in Coconut source)
        """
    class Enum2D a where
        fromEnum2D :: a -> (Int, Int)
        toEnum2D   :: (Int, Int) -> a
    -- pairs of enumerations, and any type that defines __fromEnum2D__, and a
    --  static __toEnum2D__
    """  #28 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #28 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.tuple) and _coconut.len(x) == 2:  #28 (line in Coconut source)
                pass  #28 (line in Coconut source)
            else:  #28 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(x, x if not _coconut.isinstance(x, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #28 (line in Coconut source)
        _coconut_case_x_0 = x  #37 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__fromEnum2D__"):  #37 (line in Coconut source)
            return method(_coconut_case_x_0, "__fromEnum2D__")()  #37 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #38 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 2:  #38 (line in Coconut source)
            _coconut_case_x_1 = y = _coconut_sentinel  #38 (line in Coconut source)
            return (fromEnum(_coconut_case_x_1), fromEnum(y))  #38 (line in Coconut source)


        raise _coconut.NotImplementedError  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '(_coconut.typing.Tuple[int, int])'})  #28 (line in Coconut source)
    def fromEnum2D(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)
        """
    class Enum2D a where
        fromEnum2D :: a -> (Int, Int)
        toEnum2D   :: (Int, Int) -> a
    -- pairs of enumerations, and any type that defines __fromEnum2D__, and a
    --  static __toEnum2D__
    """  #28 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #28 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #37 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #37 (line in Coconut source)
                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                    _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                x = _coconut_match_set_name_x  #37 (line in Coconut source)
                if (defines)(x, "__fromEnum2D__"):  #37 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__fromEnum2D__"))()  #37 (line in Coconut source)
                else:  #37 (line in Coconut source)
                    _coconut_match_check_0 = False  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #38 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #38 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #38 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[1]  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                x = _coconut_match_set_name_x  #38 (line in Coconut source)
                y = _coconut_match_set_name_y  #38 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #38 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #38 (line in Coconut source)

                return (fromEnum(x), fromEnum(y))  #38 (line in Coconut source)



        if _coconut_match_check_0 is False:  #28 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromEnum2D', _coconut_match_args, _coconut_match_kwargs)  #28 (line in Coconut source)




if TYPE_CHECKING:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def toEnum2D(ij: (_coconut.typing.Tuple[int, int]), tp: T.Any) -> T.Any:  #41 (line in Coconut source)
        """
    toEnum2D :: Enum2D a => (Int, Int) -> a
    """  #41 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #41 (line in Coconut source)
            if _coconut.isinstance(ij, _coconut.tuple) and _coconut.len(ij) == 2:  #41 (line in Coconut source)
                pass  #41 (line in Coconut source)
            else:  #41 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(ij, ij if not _coconut.isinstance(ij, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #41 (line in Coconut source)
        _coconut_case_tp_0 = tp  #46 (line in Coconut source)
        if (defines)(_coconut_case_tp_0, "__toEnum2D__"):  #46 (line in Coconut source)
            return method(_coconut_case_tp_0, "__toEnum2D__")(ij)  #46 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ij,)))  #47 (line in Coconut source)
        if _coconut.isinstance(ij, _coconut.abc.Sequence) and _coconut.len(ij) == 2:  #47 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #47 (line in Coconut source)
            i = ij[0]  # pyright: ignore[reportGeneralTypeIssues]  #47 (line in Coconut source)
            j = ij[1]  # pyright: ignore[reportGeneralTypeIssues]  #47 (line in Coconut source)
            _coconut_where_x_0, _coconut_where_y_0 = type_parts(_coconut_case_tp_1)[1]  #48 (line in Coconut source)


            return (toEnum(i, _coconut_where_x_0), toEnum(j, _coconut_where_y_0))  #47 (line in Coconut source)

        raise _coconut.NotImplementedError  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    @_coconut_match_params('0 ij, tp', {"ij": '(_coconut.typing.Tuple[int, int])', "tp": 'T.Any', "return": 'T.Any'})  #41 (line in Coconut source)
    def toEnum2D(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)
        """
    toEnum2D :: Enum2D a => (Int, Int) -> a
    """  #41 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #41 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #41 (line in Coconut source)
        if not _coconut_match_check_1:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ij" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ij")  #46 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #46 (line in Coconut source)
                _coconut_match_set_name_ij = _coconut_match_temp_2  #46 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #46 (line in Coconut source)
                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                    _coconut_match_check_1 = True  #46 (line in Coconut source)
            if _coconut_match_check_1:  #46 (line in Coconut source)
                ij = _coconut_match_set_name_ij  #46 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #46 (line in Coconut source)
                if (defines)(tp, "__toEnum2D__"):  #46 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__toEnum2D__"))(ij)  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut_match_check_1 = False  #46 (line in Coconut source)

        if not _coconut_match_check_1:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #47 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #47 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #47 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_4[0]  #47 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_4[1]  #47 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_5  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_1 = True  #47 (line in Coconut source)
            if _coconut_match_check_1:  #47 (line in Coconut source)
                i = _coconut_match_set_name_i  #47 (line in Coconut source)
                j = _coconut_match_set_name_j  #47 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #47 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #47 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((i, j), tp)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #47 (line in Coconut source)

                _coconut_where_x_0, _coconut_where_y_0 = type_parts(tp)[1]  #48 (line in Coconut source)


                return (toEnum(i, _coconut_where_x_0), toEnum(j, _coconut_where_y_0))  #47 (line in Coconut source)


        if _coconut_match_check_1 is False:  #41 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toEnum2D', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #51 (line in Coconut source)
if TYPE_CHECKING:  #51 (line in Coconut source)
    class _coconut_data_fields_BinEnum2D(_coconut.typing.Tuple['Bin2D[BinI, BinI]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #51 (line in Coconut source)
        __match_args__ = ('both', 'of')  #51 (line in Coconut source)
        def __new__(cls, both: 'Bin2D[BinI, BinI]', of: 'T.Any') -> 'BinEnum2D[_coconut.typing.Any]':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def both(self) -> 'Bin2D[BinI, BinI]':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def of(self) -> 'T.Any':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    class _coconut_data_fields_BinEnum2D(_coconut.NamedTuple("BinEnum2D", [("both", 'Bin2D[BinI, BinI]'), ("of", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #51 (line in Coconut source)
        __slots__ = ()  #51 (line in Coconut source)
class BinEnum2D(_coconut_data_fields_BinEnum2D[_coconut_typevar_A_0], Bin[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #51 (line in Coconut source)
    """
    newtype BinEnum2D i = BinEnum2D (Bin2D BinI BinI)  -- (with the type whose values they are)
    """  #54 (line in Coconut source)

    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('both', 'of')  #51 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        both: Bin2D[BinI, BinI]  #51 (line in Coconut source)
        of: T.Any  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (both, of,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #51 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #51 (line in Coconut source)
        __iter_getitem__ = None  #51 (line in Coconut source)

    @_coconut_tco  #56 (line in Coconut source)
    def __toIndex__(self, x: _coconut_typevar_A_0) -> int:  #56 (line in Coconut source)
        return _coconut_tail_call_of(self.both.__toIndex__)(fromEnum2D(x))  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __fromIndex__(self, i: int) -> _coconut_typevar_A_0:  #58 (line in Coconut source)
        return _coconut_tail_call_of(toEnum2D)(self.both.__fromIndex__(i), self.of)  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __nBins__(self) -> int:  #60 (line in Coconut source)
        return _coconut_tail_call_of(self.both.__nBins__)()  #60 (line in Coconut source)


    def __show__(self) -> str:  #62 (line in Coconut source)
        _coconut_where_lo_0 = show(self.__fromIndex__(0))  #64 (line in Coconut source)
        _coconut_where_hi_0 = show(self.__fromIndex__(self.__nBins__() - 1))  #65 (line in Coconut source)

        return f"# BinEnum2D\n# Low  = {_coconut_where_lo_0}\n# High = {_coconut_where_hi_0}\n"  #63 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def __readBin__(tp: T.Any) -> ReadPrec[BinEnum2D[T.Any]]:  #68 (line in Coconut source)
        return _coconut_tail_call_of(keyword("BinEnum2D").__bind__)(  #69 (line in Coconut source)
            lambda _: liftA2(_coconut_complex_partial(binEnum2D, {2: tp}, 3, ()), value("Low", tp), value("High", tp)))  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('both', 'of'))  #69 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #74 (line in Coconut source)

def binEnum2D(lo: _coconut_typevar_A_1, hi: _coconut_typevar_A_1, tp: T.Any=None) -> BinEnum2D[_coconut_typevar_A_1]:  #74 (line in Coconut source)
    """
    binEnum2D :: Enum2D i => i -> i -> BinEnum2D i
    -- (the type is that of the first value, unless it's given)
    """  #78 (line in Coconut source)
    _coconut_where_ix_0, _coconut_where_iy_0 = fromEnum2D(lo)  #83 (line in Coconut source)
    _coconut_where_jx_0, _coconut_where_jy_0 = fromEnum2D(hi)  #84 (line in Coconut source)


    return BinEnum2D(  #79 (line in Coconut source)
        Bin2D(binI(_coconut_where_ix_0, _coconut_where_jx_0), binI(_coconut_where_iy_0, _coconut_where_jy_0)),  #80 (line in Coconut source)
        ((T.Tuple[type(lo[0]), type(lo[1])] if type(lo) is tuple else type(lo)) if tp is None else tp))  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(binEnum2D)  #74 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #87 (line in Coconut source)
if TYPE_CHECKING:  #87 (line in Coconut source)
    class _coconut_data_fields_BinPermute(_coconut.typing.Tuple['_coconut_typevar_B_0', 'T.Tuple[int, ...]', 'T.Tuple[int, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0]):  #87 (line in Coconut source)
        __match_args__ = ('permutedBin', 'permuteTo', 'permuteFrom')  #87 (line in Coconut source)
        def __new__(cls,  #87 (line in Coconut source)
            permutedBin: '_coconut_typevar_B_0',  #88 (line in Coconut source)
            permuteTo: 'T.Tuple[int, ...]',  #89 (line in Coconut source)
            permuteFrom: 'T.Tuple[int, ...]'):  #90 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def permutedBin(self) -> '_coconut_typevar_B_0':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def permuteTo(self) -> 'T.Tuple[int, ...]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def permuteFrom(self) -> 'T.Tuple[int, ...]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    class _coconut_data_fields_BinPermute(_coconut.NamedTuple("BinPermute", [("permutedBin", '_coconut_typevar_B_0'), ("permuteTo", 'T.Tuple[int, ...]'), ("permuteFrom", 'T.Tuple[int, ...]')]), _coconut.typing.Generic[_coconut_typevar_B_0]):  #87 (line in Coconut source)
        __slots__ = ()  #87 (line in Coconut source)
class BinPermute(_coconut_data_fields_BinPermute[_coconut_typevar_B_0],  #87 (line in Coconut source)
    IntervalBin[T.Any], UniformBin[T.Any], _coconut.typing.Generic[_coconut_typevar_B_0]):  #91 (line in Coconut source)
    """
    data BinPermute b = BinPermute
        { permutedBin :: b           -- the bins whose order is changed
        , permuteTo   :: Vector Int  -- the new index of each
        , permuteFrom :: Vector Int  -- the old index of each
        }
    """  #98 (line in Coconut source)

    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('permutedBin', 'permuteTo', 'permuteFrom')  #87 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        permutedBin: _coconut_typevar_B_0  #87 (line in Coconut source)
        permuteTo: T.Tuple[int, ...]  #87 (line in Coconut source)
        permuteFrom: T.Tuple[int, ...]  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (permutedBin, permuteTo, permuteFrom,) = _coconut.data_field_getters(3)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #87 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #87 (line in Coconut source)
        __iter_getitem__ = None  #87 (line in Coconut source)

    def __toIndex__(self, x: T.Any) -> int:  #100 (line in Coconut source)
        # (Haskell's fails for a value that's in no bin)
        _coconut_where_i_0 = toIndex(T.cast(T.Any, self.permutedBin), x)  #103 (line in Coconut source)

        return self.permuteTo[_coconut_where_i_0] if 0 <= _coconut_where_i_0 < len(self.permuteTo) else _coconut_where_i_0  #102 (line in Coconut source)


    @_coconut_tco  #105 (line in Coconut source)
    def __fromIndex__(self, i: int) -> T.Any:  #105 (line in Coconut source)
        return _coconut_tail_call_of(fromIndex)(T.cast(T.Any, self.permutedBin), self.permuteFrom[i])  #106 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def __nBins__(self) -> int:  #108 (line in Coconut source)
        return _coconut_tail_call_of(nBins)(T.cast(T.Any, self.permutedBin))  #108 (line in Coconut source)


    def __binInterval__(self, i: int) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #110 (line in Coconut source)
        return T.cast(T.Any, self.permutedBin).__binInterval__(self.permuteFrom[i])  #111 (line in Coconut source)


    def __binSizeN__(self, i: int) -> T.Any:  #113 (line in Coconut source)
        return T.cast(T.Any, self.permutedBin).__binSizeN__(self.permuteFrom[i])  #114 (line in Coconut source)


    def __binSize__(self) -> T.Any:  #116 (line in Coconut source)
        return T.cast(T.Any, self.permutedBin).__binSize__()  #116 (line in Coconut source)


    def __show__(self) -> str:  #118 (line in Coconut source)
        return f"# BinPermute\n# Permutation = {show(list(self.permuteTo))}\n{show(self.permutedBin)}"  #119 (line in Coconut source)


    @staticmethod  #121 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def __readBin__(tp: T.Any) -> ReadPrec[BinPermute[T.Any]]:  #122 (line in Coconut source)
        return _coconut_tail_call_of(keyword("BinPermute")  #123 (line in Coconut source)
            .__bind__(lambda _: liftA2(  #124 (line in Coconut source)
                flip(permuteByTable), value("Permutation", T.List[int]), readBin(tp)))  #125 (line in Coconut source)
            .__bind__)(lambda found: pure(found.x) if (isinstance)(found, Just) else pfail)  #127 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('permutedBin', 'permuteTo', 'permuteFrom'))  #122 (line in Coconut source)

_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def permuteByTable(b: _coconut_typevar_B_1, table: _coconut.typing.Iterable[int]) -> Maybe[BinPermute[_coconut_typevar_B_1]]:  #131 (line in Coconut source)
    """
    permuteByTable :: Bin b => b -> Vector Int -> Maybe (BinPermute b)
    -- with the new index of each bin, or Nothing if they aren't a permutation
    """  #135 (line in Coconut source)
    _coconut_where_to_0 = tuple(table)  #141 (line in Coconut source)


    if sorted(_coconut_where_to_0) == list(range(nBins(T.cast(T.Any, b)))):  #138 (line in Coconut source)
        return _coconut_tail_call_of(Just)(BinPermute(b, _coconut_where_to_0, tuple(sorted(range(len(_coconut_where_to_0)), key=_coconut_where_to_0.__getitem__))))  #137 (line in Coconut source)
    return nothing  #139 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(permuteByTable)  #131 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def permuteBin(b: _coconut_typevar_B_2, f: _coconut.typing.Callable[[int], int]) -> Maybe[BinPermute[_coconut_typevar_B_2]]:  #144 (line in Coconut source)
    """
    permuteBin :: Bin b => b -> (Int -> Int) -> Maybe (BinPermute b)
    -- with a function from the old index of each bin to the new one
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(permuteByTable)(b, map(f, range(nBins(T.cast(T.Any, b)))))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permuteBin)  #144 (line in Coconut source)


__all__ = [  #152 (line in Coconut source)
    "fromEnum2D",  #153 (line in Coconut source)
    "toEnum2D",  #154 (line in Coconut source)
    "BinEnum2D",  #155 (line in Coconut source)
    "binEnum2D",  #156 (line in Coconut source)
    "BinPermute",  #157 (line in Coconut source)
    "permuteByTable",  #158 (line in Coconut source)
    "permuteBin"]  #159 (line in Coconut source)
