#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7f5e0910

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Algorithms/Geometry/ConvexHull/GrahamScan.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.ConvexHull.GrahamScan: convex hulls by going over the points from left to
right and back.

    convexHull([Point2(0, 0), Point2(4, 0), Point2(1, 1), Point2(4, 4), Point2(0, 4)])
    # ConvexPolygon(SimplePolygon((Point2(4, 0), Point2(4, 4), Point2(0, 4), Point2(0, 0))))
    upperHull([Point2(0, 0), Point2(2, 3), Point2(3, 1), Point2(4, 0)])
    # [Point2(0, 0), Point2(2, 3), Point2(4, 0)]
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.Data.Ext import coreOf  #13 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #14 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Convex import ConvexPolygon  #15 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import SimplePolygon  #16 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #19 (line in Coconut source)

def sortedPoints(points: _coconut.typing.Iterable[_coconut_typevar_P_0]) -> T.List[_coconut_typevar_P_0]:  #19 (line in Coconut source)
    """
    Points from left to right, those above each other from top to bottom, and only one of
    those in the same place.
    """  #23 (line in Coconut source)
    return sorted(  #24 (line in Coconut source)
        {coreOf(p): p for p in reversed(tuple(points))}.values(),  #25 (line in Coconut source)
        key=(lambda p: (coreOf(p).x, -coreOf(p).y)))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortedPoints)  #19 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #30 (line in Coconut source)

def scanned(points: _coconut.typing.Iterable[_coconut_typevar_P_1]) -> T.List[_coconut_typevar_P_1]:  #30 (line in Coconut source)
    """
    Those points that are left if only right turns are allowed.
    """  #33 (line in Coconut source)
    _coconut_where_linked_0 = _unlinked(reduce(_added, points, None))  #35 (line in Coconut source)


    # A list from its last element back, so that removing some of them doesn't copy the others.
    return [*reversed(_coconut_where_linked_0),]  #34 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanned)  #30 (line in Coconut source)


if TYPE_CHECKING:  #39 (line in Coconut source)
    _Linked = _coconut.TypeAliasType("_Linked", '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _Linked = _coconut_type_alias('_Linked', '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]', _coconut.globals())  #39 (line in Coconut source)



if TYPE_CHECKING:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def _added(hull: T.Any, p: T.Any) -> _Linked:  #42 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #42 (line in Coconut source)
            if hull is None:  #42 (line in Coconut source)
                pass  #42 (line in Coconut source)
            elif _coconut.isinstance(hull, _coconut.tuple) and _coconut.len(hull) == 2:  #42 (line in Coconut source)
                _coconut.match_unhandled(hull)  #42 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = hull[1]  #42 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 is None or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #42 (line in Coconut source)
                    pass  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #42 (line in Coconut source)
            else:  #42 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(hull, hull if not _coconut.isinstance(hull, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #42 (line in Coconut source)
        if hull is None:  #44 (line in Coconut source)
            return (p, None)  #44 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((hull,)))  #45 (line in Coconut source)
        if _coconut.isinstance(hull, _coconut.abc.Sequence) and not _coconut.isinstance(hull, (_coconut.str, _coconut.bytes)) and _coconut.len(hull) == 2 and _coconut.bool():  #45 (line in Coconut source)
            _coconut_case_item_0 = hull[1]  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
            assert _coconut_case_item_0 is None  #45 (line in Coconut source)
            _coconut_case_hull_0 = hull  #45 (line in Coconut source)
            return (p, _coconut_case_hull_0)  #45 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((hull,)))  #46 (line in Coconut source)
        if _coconut.isinstance(hull, _coconut.abc.Sequence) and not _coconut.isinstance(hull, (_coconut.str, _coconut.bytes)) and _coconut.len(hull) == 2 and _coconut.bool():  #46 (line in Coconut source)
            rest = _coconut_sentinel  #46 (line in Coconut source)
            _coconut_case_item_1 = hull[1]  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #46 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #46 (line in Coconut source)
            q = hull[0]  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
            o = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
            _coconut_case_hull_1 = hull  #47 (line in Coconut source)
            return ((p, _coconut_case_hull_1) if turn(o, q, p) < 0 else _added(rest, p))  #47 (line in Coconut source)


        raise _coconut.NotImplementedError  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    @_coconut_match_params('0 hull, p', {"hull": 'T.Any', "p": 'T.Any', "return": '_Linked'})  #42 (line in Coconut source)
    def _added(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

        while True:  #42 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #42 (line in Coconut source)
            if not _coconut_match_check_0:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #44 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #44 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_0  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    p = _coconut_match_set_name_p  #44 (line in Coconut source)

                    return (p, None)  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("hull" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("hull")  #45 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #45 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2) and (_coconut_match_temp_1[1] is None):  #45 (line in Coconut source)
                        _coconut_match_set_name_hull = _coconut_match_temp_1  #45 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_2  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    hull = _coconut_match_set_name_hull  #45 (line in Coconut source)
                    p = _coconut_match_set_name_p  #45 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #45 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, None) as hull, p)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)

                    return (p, hull)  #45 (line in Coconut source)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #46 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("hull" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("hull")  #46 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #46 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2):  #46 (line in Coconut source)
                        _coconut_match_set_name_hull = _coconut_match_temp_3  #46 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_3[0]  #46 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_3[1]  #46 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3[1]  #46 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_4  #46 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #46 (line in Coconut source)
                            _coconut_match_set_name_o = _coconut_match_temp_5[0]  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    hull = _coconut_match_set_name_hull  #46 (line in Coconut source)
                    q = _coconut_match_set_name_q  #46 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #46 (line in Coconut source)
                    o = _coconut_match_set_name_o  #46 (line in Coconut source)
                    p = _coconut_match_set_name_p  #46 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #46 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((q, (o, _) as rest) as hull, p)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #46 (line in Coconut source)

                    if turn(o, q, p) < 0:  #47 (line in Coconut source)
                        return (p, hull)  #47 (line in Coconut source)
                    try:  #47 (line in Coconut source)
                        _coconut_tre_check_0 = _added is _coconut_recursive_func_0  #47 (line in Coconut source)
                    except _coconut.NameError:  #47 (line in Coconut source)
                        _coconut_tre_check_0 = False  #47 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #47 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (rest, p,), {}  #46 (line in Coconut source)
                        continue  #46 (line in Coconut source)
                    else:  #47 (line in Coconut source)
                        return _coconut_tail_call_of(_added)(rest, p)  #47 (line in Coconut source)




            if _coconut_match_check_0 is False:  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _added', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)
            return None  #42 (line in Coconut source)

    _coconut_recursive_func_0 = _added  #42 (line in Coconut source)



def _unlinked(hull: _Linked) -> T.List[T.Any]:  #51 (line in Coconut source)
    return [*unfold(ident, hull),]  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlinked)  #51 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def convexHull(points: _coconut.typing.Iterable[_coconut_typevar_P_2]) -> ConvexPolygon[_coconut_typevar_P_2]:  #56 (line in Coconut source)
    """
    convexHull :: (Ord r, Num r) => NonEmpty (Point 2 r :+ p) -> ConvexPolygon p r
    -- the smallest convex polygon with all of the points in it. Those that are on a line
    -- between two others aren't among its points
    """  #61 (line in Coconut source)
    _coconut_where_given_0 = sortedPoints(points)  #63 (line in Coconut source)


    return _coconut_tail_call_of(hullOf)(scanned(_coconut_where_given_0), scanned(reversed(_coconut_where_given_0)))  #62 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(convexHull)  #56 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def hullOf(upper: _coconut.typing.Sequence[_coconut_typevar_P_3], lower: _coconut.typing.Sequence[_coconut_typevar_P_3]) -> ConvexPolygon[_coconut_typevar_P_3]:  #66 (line in Coconut source)
    """
    A polygon from both of its halves, clockwise, each with its first and last point.
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(ConvexPolygon)(  #70 (line in Coconut source)
        SimplePolygon(reversed([*lower[1:], *upper[1:]] if len(upper) > 1 else upper)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hullOf)  #66 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def upperHull(points: _coconut.typing.Iterable[_coconut_typevar_P_4]) -> T.List[_coconut_typevar_P_4]:  #75 (line in Coconut source)
    """
    upperHull :: (Ord r, Num r) => NonEmpty (Point 2 r :+ p) -> NonEmpty (Point 2 r :+ p)
    -- the part of the hull that's above, from left to right, with an edge that goes straight
    -- down, if there's one on the right
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(upperHullFromSorted)(sortedPoints(points))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperHull)  #75 (line in Coconut source)


_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def upperHull_(points: _coconut.typing.Iterable[_coconut_typevar_P_5]) -> T.List[_coconut_typevar_P_5]:  #84 (line in Coconut source)
    """
    upperHull' :: (Ord r, Num r) => NonEmpty (Point 2 r :+ p) -> NonEmpty (Point 2 r :+ p)
    -- without vertical edges
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(upperHullFromSorted_)(sortedPoints(points))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperHull_)  #84 (line in Coconut source)


_coconut_typevar_P_6 = _coconut.typing.TypeVar("_coconut_typevar_P_6", infer_variance=True)  #92 (line in Coconut source)

def lowerHull(points: _coconut.typing.Iterable[_coconut_typevar_P_6]) -> T.List[_coconut_typevar_P_6]:  #92 (line in Coconut source)
    """
    lowerHull :: (Ord r, Num r) => NonEmpty (Point 2 r :+ p) -> NonEmpty (Point 2 r :+ p)
    -- the part that's below, from left to right, with an edge that goes straight down, if
    -- there's one on the left
    """  #97 (line in Coconut source)
    return scanned(reversed(sortedPoints(points)))[::-1]  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerHull)  #92 (line in Coconut source)


_coconut_typevar_P_7 = _coconut.typing.TypeVar("_coconut_typevar_P_7", infer_variance=True)  #101 (line in Coconut source)

def lowerHull_(points: _coconut.typing.Iterable[_coconut_typevar_P_7]) -> T.List[_coconut_typevar_P_7]:  #101 (line in Coconut source)
    """
    lowerHull' :: (Ord r, Num r) => NonEmpty (Point 2 r :+ p) -> NonEmpty (Point 2 r :+ p)
    -- without vertical edges
    """  #105 (line in Coconut source)
    _coconut_where_hull_0 = lowerHull(points)  #107 (line in Coconut source)


    return (_coconut_where_hull_0[1:] if _isVertical(_coconut_where_hull_0[:2]) else _coconut_where_hull_0)  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerHull_)  #101 (line in Coconut source)


_coconut_typevar_P_8 = _coconut.typing.TypeVar("_coconut_typevar_P_8", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def upperHullFromSorted(points: _coconut.typing.Iterable[_coconut_typevar_P_8]) -> T.List[_coconut_typevar_P_8]:  #110 (line in Coconut source)
    """
    upperHullFromSorted :: (Ord r, Num r) => NonEmpty (Point 2 r :+ p) -> NonEmpty (Point 2 r :+ p)
    -- of points that are already from left to right, and from top to bottom
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(scanned)(points)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperHullFromSorted)  #110 (line in Coconut source)


_coconut_typevar_P_9 = _coconut.typing.TypeVar("_coconut_typevar_P_9", infer_variance=True)  #118 (line in Coconut source)

def upperHullFromSorted_(points: _coconut.typing.Iterable[_coconut_typevar_P_9]) -> T.List[_coconut_typevar_P_9]:  #118 (line in Coconut source)
    """
    upperHullFromSorted' :: (Ord r, Num r) => NonEmpty (Point 2 r :+ p) -> NonEmpty (Point 2 r :+ p)
    """  #121 (line in Coconut source)
    _coconut_where_hull_1 = scanned(points)  #123 (line in Coconut source)


    return (_coconut_where_hull_1[:-1] if _isVertical(_coconut_where_hull_1[-2:]) else _coconut_where_hull_1)  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperHullFromSorted_)  #118 (line in Coconut source)


def _isVertical(edge: _coconut.typing.Sequence[T.Any]) -> bool:  #126 (line in Coconut source)
    return (len(edge) == 2 and coreOf(edge[0]).x == coreOf(edge[1]).x)  #127 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isVertical)  #126 (line in Coconut source)
