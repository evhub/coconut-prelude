#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfb9ce3d6

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_diagrams.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Diagrams: shapes, how they're put together, trails, and arrows.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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

import math  #7 (line in Coconut source)

from prelude import fmap  #9 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import mempty  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #9 (line in Coconut source)
from prelude.Control.Lens import over  #10 (line in Coconut source)
from prelude.Control.Lens import set as setL  #10 (line in Coconut source)
from prelude.Control.Lens import view  #10 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #11 (line in Coconut source)
from prelude.Data.Monoid.Inf import PosFinite  #12 (line in Coconut source)
from prelude.Data.Monoid.Inf import PosInfinity  #12 (line in Coconut source)
from prelude.Diagrams.BoundingBox import contains  #13 (line in Coconut source)
from prelude.Diagrams.BoundingBox import inside  #13 (line in Coconut source)
from prelude.Diagrams.BoundingBox import intersection  #13 (line in Coconut source)
from prelude.Diagrams.BoundingBox import outside  #13 (line in Coconut source)
from prelude.Diagrams.BoundingBox import union  #13 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Diagrams.Prelude")  # NOQA  #14 (line in Coconut source)
from prelude.Diagrams.Prelude import *  # NOQA  #14 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #14 (line in Coconut source)
from prelude.Diagrams.Prelude import _coconut_op_U2e_U3e  #15 (line in Coconut source)
from prelude.Diagrams.Prelude import _coconut_op_U2e_U3e_U3e  #15 (line in Coconut source)
from prelude.Diagrams.Prelude import _coconut_op_U7c_U7c_U7c  #15 (line in Coconut source)
from prelude.Diagrams.Prelude import _coconut_op_U3d_U3d_U3d  #15 (line in Coconut source)
from prelude.Diagrams.Prelude import _coconut_op_U40_U40  #15 (line in Coconut source)
from prelude.Diagrams.Prelude import _coconut_op_U7e_U7e  #15 (line in Coconut source)
from prelude.Diagrams.Trail import trailPoints  #23 (line in Coconut source)
from prelude.Diagrams.Solve.Polynomial import cubForm  #24 (line in Coconut source)
from prelude.Diagrams.Solve.Polynomial import quadForm  #24 (line in Coconut source)
from prelude.Diagrams.Solve.Tridiagonal import solveCyclicTriDiagonal  #25 (line in Coconut source)
from prelude.Diagrams.Solve.Tridiagonal import solveTriDiagonal  #25 (line in Coconut source)
from prelude.Diagrams.TwoD.Curvature import curvature  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Curvature import radiusOfCurvature  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Curvature import squaredCurvature  #26 (line in Coconut source)
from prelude.Diagrams.TwoD.Offset import ExpandOpts  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Offset import OffsetOpts  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Offset import expandTrail_  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Offset import offsetPath  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Offset import offsetSegment  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Offset import offsetTrail  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Offset import offsetTrail_  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Points import convexHull2D  #40 (line in Coconut source)
from prelude.Diagrams.TwoD.Segment import closestParam  #41 (line in Coconut source)
from prelude.Diagrams.TwoD.Segment import closestPoint  #41 (line in Coconut source)
from prelude.Diagrams.TwoD.Segment import intersectPointsS  #41 (line in Coconut source)
from prelude.Diagrams.Transform.Matrix import fromMat22  #42 (line in Coconut source)
from prelude.Diagrams.Transform.Matrix import mat22  #42 (line in Coconut source)
from prelude.Diagrams.Transform.Matrix import mkMat  #42 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def numbers(x: T.Any) -> T.List[float]:  #45 (line in Coconut source)
        """All of the numbers in something, to compare them approximately."""  #45 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, V2, 'V2', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, PosFinite, 'PosFinite', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, BoundingBox, 'BoundingBox', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_item_0 = x  #48 (line in Coconut source)
        if _coconut.bool():  #48 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #48 (line in Coconut source)
            return [_coconut_case_x_0,]  #48 (line in Coconut source)
        if _coconut.isinstance(x, P) and _coconut.bool():  #49 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(P)(x))[0]  #49 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, V2)  #49 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_1))[0]  #49 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_1))[1]  #49 (line in Coconut source)
            return [_coconut_case_x_1, y]  #49 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #50 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #50 (line in Coconut source)
            return numbers(_coconut_case_x_2)  #50 (line in Coconut source)
        if _coconut.isinstance(x, PosFinite):  #51 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #51 (line in Coconut source)
            return [_coconut_case_x_3,]  #51 (line in Coconut source)
        if _coconut.isinstance(x, BoundingBox):  #52 (line in Coconut source)
            corners = _coconut_sentinel  #52 (line in Coconut source)
            return numbers(corners)  #52 (line in Coconut source)
        xs = _coconut_sentinel  #53 (line in Coconut source)
        return [n for x in xs for n in numbers(x)]  #53 (line in Coconut source)


else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[float]'})  #45 (line in Coconut source)
    def numbers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)
        """All of the numbers in something, to compare them approximately."""  #45 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #45 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #45 (line in Coconut source)
        while True:  #45 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #45 (line in Coconut source)
            if not _coconut_match_check_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #48 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, (int, float)):  #48 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    x = _coconut_match_set_name_x  #48 (line in Coconut source)

                    return [x,]  #48 (line in Coconut source)

            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
                if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P)):  #49 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, P, 'P', 1, data=False)  #49 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #49 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #49 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_3, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2)):  #49 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, V2, 'V2', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                                if _coconut_match_temp_4 is not None:  #49 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_4[0]  #49 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_4[1]  #49 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                        _coconut_match_check_0 = True  #49 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #49 (line in Coconut source)
                                    _coconut_match_check_0 = None  #49 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_3, V2, 'V2', 2, ())  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    x = _coconut_match_set_name_x  #49 (line in Coconut source)
                    y = _coconut_match_set_name_y  #49 (line in Coconut source)

                    return [x, y]  #49 (line in Coconut source)

            if not _coconut_match_check_0:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
                if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #50 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1, data=False)  #50 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #50 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    x = _coconut_match_set_name_x  #50 (line in Coconut source)

                    try:  #50 (line in Coconut source)
                        _coconut_tre_check_0 = numbers is _coconut_recursive_func_0  #50 (line in Coconut source)
                    except _coconut.NameError:  #50 (line in Coconut source)
                        _coconut_tre_check_0 = False  #50 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #50 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #50 (line in Coconut source)
                        continue  #50 (line in Coconut source)
                    else:  #50 (line in Coconut source)
                        return _coconut_tail_call_of(numbers)(x)  #50 (line in Coconut source)


            if not _coconut_match_check_0:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, PosFinite if TYPE_CHECKING or _coconut_type(PosFinite) is _coconut_type else _coconut_checkable(PosFinite)):  #51 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, PosFinite, 'PosFinite', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #51 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_0 = True  #51 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #51 (line in Coconut source)
                            _coconut_match_check_0 = None  #51 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, PosFinite, 'PosFinite', 1, ())  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    x = _coconut_match_set_name_x  #51 (line in Coconut source)

                    return [x,]  #51 (line in Coconut source)

            if not _coconut_match_check_0:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, BoundingBox if TYPE_CHECKING or _coconut_type(BoundingBox) is _coconut_type else _coconut_checkable(BoundingBox)):  #52 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, BoundingBox, 'BoundingBox', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #52 (line in Coconut source)
                            _coconut_match_set_name_corners = _coconut_match_temp_10[0]  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_0 = True  #52 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #52 (line in Coconut source)
                            _coconut_match_check_0 = None  #52 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, BoundingBox, 'BoundingBox', 1, ())  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)
                    corners = _coconut_match_set_name_corners  #52 (line in Coconut source)

                    try:  #52 (line in Coconut source)
                        _coconut_tre_check_0 = numbers is _coconut_recursive_func_0  #52 (line in Coconut source)
                    except _coconut.NameError:  #52 (line in Coconut source)
                        _coconut_tre_check_0 = False  #52 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #52 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(corners)  #52 (line in Coconut source)
                        continue  #52 (line in Coconut source)
                    else:  #52 (line in Coconut source)
                        return _coconut_tail_call_of(numbers)(corners)  #52 (line in Coconut source)


            if not _coconut_match_check_0:  #53 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #53 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_11  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #53 (line in Coconut source)

                    return [n for x in xs for n in numbers(x)]  #53 (line in Coconut source)



            if not _coconut_match_check_0:  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def numbers', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #45 (line in Coconut source)
            return None  #45 (line in Coconut source)

    _coconut_recursive_func_0 = numbers  #45 (line in Coconut source)



@_coconut_tco  #56 (line in Coconut source)
def close(x: T.Any, y: T.Any, eps: float=1e-6) -> bool:  #56 (line in Coconut source)
    ns, ms = numbers(x), numbers(y)  #57 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        return len(ns) == len(ms) and all((abs(n - m) < eps for n, m in zip(ns, ms)))  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_tail_operand_0 = len(ns) == len(ms)  #58 (line in Coconut source)
        if not _coconut_tail_operand_0:  #58 (line in Coconut source)
            return _coconut_tail_operand_0  #58 (line in Coconut source)
        return _coconut_tail_call_of(all)((abs(n - m) < eps for n, m in zip(ns, ms)))  #58 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(close)  #56 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def corners(x: T.Any) -> T.List[float]:  #61 (line in Coconut source)
    """The least x and y, and the greatest."""  #62 (line in Coconut source)
    return _coconut_tail_call_of(numbers)(boundingBox(x))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(corners)  #61 (line in Coconut source)


def test_sizes() -> None:  #66 (line in Coconut source)
    assert width(circle(1)) == 2 and height(rect(3, 2)) == 2  #67 (line in Coconut source)
    assert close(width((_coconut_op_U7c_U7c_U7c)(circle(1), square(2))), 4) and close(  #68 (line in Coconut source)
        height((_coconut_op_U3d_U3d_U3d)((_coconut_op_U3d_U3d_U3d)(circle(1), square(2)), triangle(1))), 4 + math.sqrt(3) / 2)  #69 (line in Coconut source)
    assert close(corners(hsep(1, [circle(1), circle(1)])), [-1, -1, 4, 1])  #71 (line in Coconut source)
    assert close(corners(alignTL(square(2))), [0, -2, 2, 0]) and close(  #72 (line in Coconut source)
        corners(centerXY(alignTL(square(2)))), [-1, -1, 1, 1])  #73 (line in Coconut source)
    assert close(corners(frame(1, circle(1))), [-2, -2, 2, 2]) and close(  #75 (line in Coconut source)
        corners(pad(2, circle(1))), [-2, -2, 2, 2])  #76 (line in Coconut source)
    assert close(corners(sized(mkWidth(4), rect(2, 1))), [-2, -1, 2, 1])  #78 (line in Coconut source)
    assert close(corners((translateY)(1, (scaleX)(2, circle(1)))), [-2, 0, 2, 2])  #79 (line in Coconut source)
    assert close(extentX(square(2)), [-1, 1])  #80 (line in Coconut source)
    assert close([diameter(unitX, square(2)), radius(unitX, square(2))], [2, 1])  #81 (line in Coconut source)
    assert close(size(rect(3, 2)), [3, 2]) and close(width(strutX(3)), 3)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sizes)  #66 (line in Coconut source)


def test_queries() -> None:  #85 (line in Coconut source)
    assert [inquire(circle(1), p2(x, x)) for x in (0.5, 0.9)] == [True, False]  #86 (line in Coconut source)
    ring = stroke((_coconut_op_U3c_U3e)(toPath(circle(1)), toPath((stroke)((reversePath)(circle(0.5))))))  #87 (line in Coconut source)
    assert [inquire(ring, p2(x, 0)) for x in (0.2, 0.7)] == [False, True]  #88 (line in Coconut source)
    assert sample((value)("in", circle(1)), origin) == "in"  #89 (line in Coconut source)
    assert inquire((resetValue)((value)("in", circle(1))), origin)  #90 (line in Coconut source)
    assert not inquire((clearValue)((value)("in", circle(1))), origin)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_queries)  #85 (line in Coconut source)


def test_traces() -> None:  #94 (line in Coconut source)
    assert close(maxTraceP(origin, unitX, square(2)), [1, 0]) and close(  #95 (line in Coconut source)
        traceP(p2(-3, 0), unitX, square(2)), [-1, 0])  #96 (line in Coconut source)
    assert maxTraceP(p2(0, 3), unitX, square(2)) == nothing  #98 (line in Coconut source)
    assert close(envelopeP(unitX + unitY, circle(1)), [math.sqrt(0.5),] * 2, 1e-3)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traces)  #94 (line in Coconut source)


def test_names() -> None:  #102 (line in Coconut source)
    d = hsep(1, [(named)("a", circle(1)), (named)("b", circle(1))])  #103 (line in Coconut source)
    assert dict(names(d)).keys() == {toName("a"), toName("b")}  #104 (line in Coconut source)
    assert (  #105 (line in Coconut source)
        close(lookupName("b", d).__fmap__(location), [3, 0])  #106 (line in Coconut source)
        and lookupName("c", d) == nothing)  #107 (line in Coconut source)
    both = (_coconut_op_U7c_U7c_U7c)(((_coconut_op_U2e_U3e_U3e)("left", d)), ((_coconut_op_U2e_U3e_U3e)("right", d)))  #109 (line in Coconut source)
    assert (  #110 (line in Coconut source)
        lookupName((_coconut_op_U2e_U3e)("left", "a"), both) != nothing  #111 (line in Coconut source)
        and lookupName("a", localize(both)) == nothing)  #112 (line in Coconut source)
    marked = withName(  #114 (line in Coconut source)
        "b",  #115 (line in Coconut source)
        lambda sub, x: atop(  #116 (line in Coconut source)
            (moveTo)((lambda p: p2(p.unP.x, 5))(location(sub)), circle(0.1)), x),  #117 (line in Coconut source)
        d)  #119 (line in Coconut source)
    assert close(corners(marked)[3], 5.1)  #121 (line in Coconut source)
    assert withName("c", lambda _, x: mempty, d) == d  #122 (line in Coconut source)
    assert close(boundaryFrom(fromJust(lookupName("b", d)), unitX), [4, 0])  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names)  #102 (line in Coconut source)


def test_transformations() -> None:  #126 (line in Coconut source)
    assert close(papply((_coconut_op_U3c_U3e)(rotation(quarterTurn), translation(unitX)), origin), [0, 1])  #127 (line in Coconut source)
    assert close(papply(inv((_coconut_op_U3c_U3e)(scaling(2), translation(unitX))), p2(4, 0)), [1, 0])  #128 (line in Coconut source)
    assert close(reflectAbout(origin, angleDir((_coconut_op_U40_U40)(45, deg)), p2(1, 0)), [0, 1])  #129 (line in Coconut source)
    assert close(rotateAround(p2(1, 0), halfTurn, origin), [2, 0]) and close(  #130 (line in Coconut source)
        shearX(1, p2(0, 1)), [1, 1])  #131 (line in Coconut source)
    assert close(underT(_coconut_partial(translateX, 1), rotation(quarterTurn))(p2(1, 0)), [1, -1])  #133 (line in Coconut source)
    m = V2(V2(1, 2), V2(3, 4))  #134 (line in Coconut source)
    assert mkMat(fromMat22(m, unitX)) == m and view(mat22, (m, unitX)) == fromMat22(  #135 (line in Coconut source)
        m, unitX)  #136 (line in Coconut source)
    assert close(over(movedTo(p2(1, 0)), _coconut_partial(rotateBy, 1 / 4), p2(2, 0)), [1, 1])  #138 (line in Coconut source)
    assert (  #139 (line in Coconut source)
        isReflection(reflectionX)  #140 (line in Coconut source)
        and not isReflection(rotation(quarterTurn))  #141 (line in Coconut source)
        and avgScale(scaling(3)) == 3)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformations)  #126 (line in Coconut source)


def test_angles() -> None:  #146 (line in Coconut source)
    assert close([((_coconut_op_U40_U40)(180, deg)).radians, ((_coconut_op_U40_U40)(1 / 2, turn)).radians], [math.pi, math.pi])  #147 (line in Coconut source)
    assert close(angleRatio(quarterTurn, fullTurn), 1 / 4) and close(  #148 (line in Coconut source)
        cosA((_coconut_op_U40_U40)(60, deg)), 0.5)  #149 (line in Coconut source)
    assert close(normalizeAngle(-quarterTurn).radians, 1.5 * math.pi)  #151 (line in Coconut source)
    assert close(signedAngleBetween(unitY, unitX).radians, math.pi / 2) and leftTurn(  #152 (line in Coconut source)
        unitX, unitY)  #153 (line in Coconut source)
    assert close(fromDirection(dirBetween(origin, p2(0, 3))), [0, 1])  #155 (line in Coconut source)


# trails:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_angles)  #146 (line in Coconut source)


def test_trails() -> None:  #161 (line in Coconut source)
    line = trailFromOffsets([V2(1, 0), V2(0, 2)])  #162 (line in Coconut source)
    assert isLine(line) and isLoop(closeTrail(line)) and trailOffset(line) == V2(1, 2)  #163 (line in Coconut source)
    assert close(trailVertices(at(closeTrail(line), p2(1, 1))), [1, 1, 2, 1, 2, 3])  #164 (line in Coconut source)
    assert len(trailSegments(closeTrail(line))) == 3  #165 (line in Coconut source)
    assert close(atParam(line, 0.75), [1, 1]) and close(atEnd(line), [1, 2])  #166 (line in Coconut source)
    before, after = splitAtParam(line, 0.25)  #167 (line in Coconut source)
    assert close([trailOffset(before), trailOffset(after)], [0.5, 0, 0.5, 2])  #168 (line in Coconut source)
    assert close(stdArcLength(line), 3) and close(stdArcLengthToParam(line, 2), 0.75)  #169 (line in Coconut source)
    assert close(trailVertices(reverseLocTrail(at(line, origin))), [1, 2, 1, 0, 0, 0])  #170 (line in Coconut source)
    assert close(stdArcLength(circle(1)), 2 * math.pi, 1e-2)  #171 (line in Coconut source)
    assert close(tangentAtParam(line, 0.75), [0, 2]) and close(  #172 (line in Coconut source)
        normalAtParam(line, 0.75), [1, 0])  #173 (line in Coconut source)
    assert (  #175 (line in Coconut source)
        (len)(explodeTrail(square(1))) == 4  #176 (line in Coconut source)
        and (list)((map)(len, explodePath((_coconut_op_U3c_U3e)(square(1), square(2))))) == [4, 4])  #177 (line in Coconut source)
    assert close(  #179 (line in Coconut source)
        corners((_coconut_op_U3c_U3e)(fromVertices([origin, p2(1, 2)]), ((_coconut_op_U7e_U7e)(p2(0, 0), p2(-1, 0))))),  #180 (line in Coconut source)
        [-1, 0, 1, 2])  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_trails)  #161 (line in Coconut source)


def test_segments() -> None:  #185 (line in Coconut source)
    curve = bezier3(V2(0, 1), V2(1, 1), V2(1, 0))  #186 (line in Coconut source)
    assert close(atParam(curve, 0.5), [0.5, 0.75]) and close(  #187 (line in Coconut source)
        corners(at(curve, origin)), [0, 0, 1, 0.75])  #188 (line in Coconut source)
    line = mkFixedSeg(at(straight(V2(1, 1)), origin))  #190 (line in Coconut source)
    assert close(  #191 (line in Coconut source)
        intersectPointsS(line, mkFixedSeg(at(straight(V2(1, -1)), p2(0, 1)))), [0.5, 0.5])  #192 (line in Coconut source)
    assert close(closestPoint(line, p2(1, 0)), [0.5, 0.5]) and close(  #194 (line in Coconut source)
        closestParam(line, p2(-1, -1)), [0,])  #195 (line in Coconut source)
    assert len(intersectPoints(circle(1), (translateX)(1, circle(1)))) == 2  #197 (line in Coconut source)
    assert (  #198 (line in Coconut source)
        len(intersectPoints(circle(2), square(3))) == 8  #199 (line in Coconut source)
        and intersectPoints(circle(1), square(3)) == [])  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_segments)  #185 (line in Coconut source)


def test_shapes() -> None:  #204 (line in Coconut source)
    assert (  #205 (line in Coconut source)
        close(corners(regPoly(4, 1)), [-0.5, -0.5, 0.5, 0.5])  #206 (line in Coconut source)
        and len(trailVertices(regPoly(4, 1))) == 4)  #207 (line in Coconut source)
    assert all((close(stdArcLength(e), 2) for e in explodeTrail(pentagon(2))))  #209 (line in Coconut source)
    assert len(trailVertices(dodecagon(1))) == 12  #210 (line in Coconut source)
    assert close(corners(roundedRect(3, 2, 0.5)), [-1.5, -1, 1.5, 1]) and close(  #211 (line in Coconut source)
        corners(wedge(1, xDir, quarterTurn)), [0, 0, 1, 1])  #212 (line in Coconut source)
    assert close(corners(arc(xDir, halfTurn)), [-1, 0, 1, 1]) and close(  #214 (line in Coconut source)
        corners(arcBetween(origin, p2(2, 0), 1)), [0, -1, 2, 0], 1e-3)  #215 (line in Coconut source)
    assert close(corners(annularWedge(2, 1, xDir, quarterTurn)), [0, 0, 2, 2])  #217 (line in Coconut source)
    assert close(corners(ellipseXY(2, 1)), [-2, -1, 2, 1])  #218 (line in Coconut source)
    ngon = polygon(PolygonOpts(PolySides([(_coconut_op_U40_U40)(90, deg),] * 2, [1, 2, 1]), NoOrient()))  #219 (line in Coconut source)
    assert close(sorted((width(ngon), height(ngon))), [1, 2])  #220 (line in Coconut source)
    starred = star(StarSkip(2), regPoly(5, 1))  #221 (line in Coconut source)
    assert (  #222 (line in Coconut source)
        len(pathVertices(starred)) == 1  #223 (line in Coconut source)
        and len(pathVertices(star(StarSkip(2), regPoly(6, 1)))) == 2)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shapes)  #204 (line in Coconut source)


def test_combining() -> None:  #228 (line in Coconut source)
    boxes = [square(1), square(3), square(1)]  #229 (line in Coconut source)
    assert close(width(cat_(unitX, CatOpts(Distrib(), 2), boxes)), 5) and close(  #230 (line in Coconut source)
        width(hsep(1, boxes)), 7)  #231 (line in Coconut source)
    assert close(corners(vcat(boxes)), [-1.5, -4.5, 1.5, 0.5])  #233 (line in Coconut source)
    assert close(  #234 (line in Coconut source)
        corners(atPoints((trailVertices)(regPoly(4, 1)), [circle(1),] * 4)),  #235 (line in Coconut source)
        corners(atPoints(regPoly(4, 1), [circle(1),] * 4)))  #236 (line in Coconut source)
    assert close(corners(atDirection(yDir, square(2), square(2))), [-1, -1, 1, 3])  #238 (line in Coconut source)
    assert close(corners((withEnvelope)(square(4), square(2))), [-2, -2, 2, 2]) and close(  #239 (line in Coconut source)
        corners(phantom(square(2))), [-1, -1, 1, 1])  #240 (line in Coconut source)
    assert close(corners((extrudeRight)(1, square(2))), [-1, -1, 2, 1]) and close(  #242 (line in Coconut source)
        corners((padX)(2, square(2))), [-2, -1, 2, 1])  #243 (line in Coconut source)
    assert close(corners((snugL)(square(2))), [0, -1, 2, 1]) and close(  #245 (line in Coconut source)
        corners(clipTo(circle(1), square(4))), [-1, -1, 1, 1], 1e-3)  #246 (line in Coconut source)
    assert close(corners(boundingRect(circle(1))), [-1, -1, 1, 1])  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combining)  #228 (line in Coconut source)


def test_bounding_boxes() -> None:  #251 (line in Coconut source)
    box, other = fromCorners(origin, p2(2, 2)), fromCorners(p2(1, 1), p2(3, 3))  #252 (line in Coconut source)
    assert (  #253 (line in Coconut source)
        contains(box, p2(1, 2))  #254 (line in Coconut source)
        and not contains(box, p2(1, 3))  #255 (line in Coconut source)
        and not inside(box, other))  #256 (line in Coconut source)
    assert close(intersection(box, other), [1, 1, 2, 2]) and close(  #258 (line in Coconut source)
        union(box, other), [0, 0, 3, 3])  #259 (line in Coconut source)
    assert (  #261 (line in Coconut source)
        outside(box, fromCorners(p2(5, 5), p2(6, 6)))  #262 (line in Coconut source)
        and isEmptyBox(emptyBox)  #263 (line in Coconut source)
        and boxExtents(box) == V2(2, 2))  #264 (line in Coconut source)
    assert close(boxCenter(box), [1, 1]) and close(  #266 (line in Coconut source)
        corners(boxFit(box, circle(5))), [0, 0, 2, 2])  #267 (line in Coconut source)
    assert len(getAllCorners(box)) == 4  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bounding_boxes)  #251 (line in Coconut source)


def test_size_specs() -> None:  #272 (line in Coconut source)
    assert close(requiredScale(mkWidth(4), V2(2, 1)), 2) and close(  #273 (line in Coconut source)
        requiredScale(dims2D(4, 1), V2(2, 1)), 1)  #274 (line in Coconut source)
    assert (  #276 (line in Coconut source)
        getSpec(mkHeight(3)) == V2(nothing, Just(3))  #277 (line in Coconut source)
        and requiredScale(absolute, V2(2, 1)) == 1)  #278 (line in Coconut source)
    assert close(corners(sizedAs(square(4), square(1))), [-2, -2, 2, 2])  #280 (line in Coconut source)


# curves:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_size_specs)  #272 (line in Coconut source)


def test_splines() -> None:  #286 (line in Coconut source)
    ps = [origin, p2(1, 2), p2(3, 1), p2(4, 3)]  #287 (line in Coconut source)
    curve = toLocTrail(cubicSpline(False, ps))  #288 (line in Coconut source)
    assert close(trailPoints(curve), ps) and isLine(curve)  #289 (line in Coconut source)
    # its curvature doesn't jump where the segments meet
    second = [  #291 (line in Coconut source)
        (v - c2 * 2 + c1, c2 - c1 * 2)  #292 (line in Coconut source)
        for c1, c2, v in T.cast(T.Any, trailSegments(curve))]  #293 (line in Coconut source)
    assert all((close(end, start) for (end, _), (_, start) in windowsof(2, second)))  #295 (line in Coconut source)
    assert isLoop(cubicSpline(True, ps)) and close(  #296 (line in Coconut source)
        trailPoints(cubicSpline(True, ps)), ps)  #297 (line in Coconut source)
    spline = toLocTrail(bspline(ps))  #299 (line in Coconut source)
    assert (  #300 (line in Coconut source)
        close([atStart(spline), atEnd(spline)], [0, 0, 4, 3])  #301 (line in Coconut source)
        and len(trailSegments(spline)) == 5)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_splines)  #286 (line in Coconut source)


def test_equations() -> None:  #306 (line in Coconut source)
    assert close(sorted(quadForm(1, -3, 2)), [1, 2]) and list(quadForm(1, 0, 1)) == []  #307 (line in Coconut source)
    assert close(sorted(cubForm(1, -6, 11, -6)), [1, 2, 3])  #308 (line in Coconut source)
    assert close(solveTriDiagonal([1, 1], [4, 4, 4], [1, 1], [5, 6, 5]), [1, 1, 1])  #309 (line in Coconut source)
    assert close(  #310 (line in Coconut source)
        solveCyclicTriDiagonal([1, 1], [4, 4, 4], [1, 1], [6, 6, 6], 1, 1), [1, 1, 1])  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_equations)  #306 (line in Coconut source)


def test_curvature() -> None:  #315 (line in Coconut source)
    quarter = (  #316 (line in Coconut source)
        ((trailSegments)(  #318 (line in Coconut source)
        toLocTrail(arc_(2, xDir, quarterTurn))))[  #317 (line in Coconut source)
        0])  #319 (line in Coconut source)
    assert close(curvature(quarter, 0.5), 0.5, 1e-2) and close(  #321 (line in Coconut source)
        radiusOfCurvature(quarter, 0.5), 2, 1e-1)  #322 (line in Coconut source)
    assert close(squaredCurvature(quarter, 0.5), 0.25, 1e-2)  #324 (line in Coconut source)
    assert (  #325 (line in Coconut source)
        curvature(straight(unitX), 0.5) == PosFinite(0)  #326 (line in Coconut source)
        and radiusOfCurvature(straight(unitX), 0.5) == PosInfinity())  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_curvature)  #315 (line in Coconut source)


def test_offsets() -> None:  #331 (line in Coconut source)
    assert close(corners(offsetPath(1, square(2))), [-2, -2, 2, 2])  #332 (line in Coconut source)
    # (its sides only get closer, and are joined by lines)
    assert close(corners(offsetPath(-0.5, square(2))), [-1, -1, 1, 1])  #334 (line in Coconut source)
    assert close(corners(offsetTrail(1, circle(1))), [-2, -2, 2, 2], 1e-2) and close(  #335 (line in Coconut source)
        corners(offsetTrail(-0.5, circle(1))), [-0.5, -0.5, 0.5, 0.5], 1e-2)  #336 (line in Coconut source)
    bevelled = offsetTrail_(OffsetOpts(LineJoinBevel()), 1, square(2))  #338 (line in Coconut source)
    assert len(trailVertices(bevelled)) == 8  #339 (line in Coconut source)
    corner = fromVertices([origin, p2(2, 0), p2(2, 2)])  #340 (line in Coconut source)
    assert close(corners(expandTrail_(ExpandOpts(), 0.5, corner)), [0, -0.5, 2.5, 2])  #341 (line in Coconut source)
    assert close(  #342 (line in Coconut source)
        corners(  #343 (line in Coconut source)
            expandTrail_(  #344 (line in Coconut source)
                ExpandOpts(LineJoinRound(), expandCap=LineCapRound()), 0.5, corner)),  #345 (line in Coconut source)
        [-0.5, -0.5, 2.5, 2.5],  #348 (line in Coconut source)
        1e-3)  #349 (line in Coconut source)
    assert close(  #351 (line in Coconut source)
        corners(expandTrail_(ExpandOpts(expandCap=LineCapSquare()), 0.5, corner)),  #352 (line in Coconut source)
        [-0.5, -0.5, 2.5, 2.5])  #353 (line in Coconut source)
    outline = stroke(expandTrail_(ExpandOpts(), 0.1, circle(1)))  #355 (line in Coconut source)
    assert [inquire(outline, p2(x, 0)) for x in (0.5, 1.05, 1.2)] == [False, True, False]  #356 (line in Coconut source)
    assert close(offsetSegment(0.01, 1, straight(unitX)).loc, [0, -1])  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_offsets)  #331 (line in Coconut source)


def test_deforming() -> None:  #360 (line in Coconut source)
    assert close(deform(parallelX0, p2(3, 4)), [0, 4]) and close(  #361 (line in Coconut source)
        deform((_coconut_op_U3c_U3e)(perspectiveX1, parallelY0), p2(3, 4)), [1, 0])  #362 (line in Coconut source)
    square_ = deform(  #364 (line in Coconut source)
        Deformation(lambda p: p2(p.unP.x**2, p.unP.y)),  #365 (line in Coconut source)
        at(trailFromOffsets([V2(1, 1),]), origin))  #366 (line in Coconut source)
    assert all(  #368 (line in Coconut source)
        (close(p.unP.x, p.unP.y**2, 2e-2)  #369 (line in Coconut source)
        for p in [atParam(square_, t / 7) for t in range(8)]))  #370 (line in Coconut source)
    assert close(corners(deform(asDeformation(scaling(2)), square(1))), [-1, -1, 1, 1])  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deforming)  #360 (line in Coconut source)


def test_convex_hull() -> None:  #375 (line in Coconut source)
    assert close(  #376 (line in Coconut source)
        convexHull2D([p2(1, 1), origin, p2(2, 0), p2(2, 2), p2(0, 2), p2(1, 0)]),  #377 (line in Coconut source)
        [0, 0, 0, 2, 2, 2, 2, 0])  #378 (line in Coconut source)
    assert convexHull2D([origin,]) == [origin,] and len(convexHull2D(regPoly(7, 1))) == 7  #380 (line in Coconut source)


# arrows:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_convex_hull)  #375 (line in Coconut source)


def test_arrows() -> None:  #386 (line in Coconut source)
    d = hsep(2, [(named)(x, circle(1)) for x in ("a", "b")])  #387 (line in Coconut source)
    assert close(corners(arrowBetween(origin, p2(3, 4))), [0, 0, 3, 4])  #388 (line in Coconut source)
    assert corners((connect)("a", "b", d)) == corners(d) and connect("a", "c", d) == d  #389 (line in Coconut source)
    outside_ = (connectOutside)("a", "b", d)  #390 (line in Coconut source)
    assert outside_ != d, TYPE_CHECKING or _coconut_assert_msg('outside_ != d', 'outside_', outside_, 'd', d)  #391 (line in Coconut source)
    curved = arrowV_(ArrowOpts(arrowShaft=arc(xDir, halfTurn)), V2(2, 0))  #392 (line in Coconut source)
    assert close(corners(curved), [0, -1, 2, 0], 1e-3)  #393 (line in Coconut source)
    assert view(headLength, setL(lengths, large, ArrowOpts())) == large  #394 (line in Coconut source)


# animations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arrows)  #386 (line in Coconut source)


def test_animation() -> None:  #400 (line in Coconut source)
    growing: Animation = fmap(lambda t: circle(1 + t), ui)  #401 (line in Coconut source)
    assert (close)([width(d) for d in simulate(1, growing)], [2, 4])  #402 (line in Coconut source)
    assert (close)([width(d) for d in simulate(1, animEnvelope_(1, growing))]  #403 (line in Coconut source)
        , [4, 4])  #404 (line in Coconut source)
    beside_ = (_coconut_op_U7c_U7c_U7c)(growing, ui.__pure__(square(2)))  #406 (line in Coconut source)
    assert (close)([width(d) for d in simulate(1, beside_)], [4, 6]) and close(  #407 (line in Coconut source)
        corners(animRect(growing)), [-2, -2, 2, 2])  #408 (line in Coconut source)
    assert (close)([corners(d) for d in simulate(1, (scale)(2, (translateX)(1, growing)))]  #410 (line in Coconut source)
        , [0, -2, 4, 2, -2, -4, 6, 4])  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_animation)  #400 (line in Coconut source)


def test_helpers() -> None:  #415 (line in Coconut source)
    assert applyAll([_coconut_partial((_coconut.operator.add), 1), _coconut_partial((_coconut.operator.mul), 2)], 5) == 11 and iterateN(3, _coconut_partial((_coconut.operator.mul), 2), 1) == [1, 2, 4]  #416 (line in Coconut source)
    assert (  #417 (line in Coconut source)
        foldB(lambda x, y: f"({x}{y})", "", "abcde") == "(((ab)(cd))e)"  #418 (line in Coconut source)
        and foldB((_coconut.operator.add), 0, []) == 0)  #419 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_helpers)  #415 (line in Coconut source)
