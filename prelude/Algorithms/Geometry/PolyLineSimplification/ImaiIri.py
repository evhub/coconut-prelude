#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc83364ff

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Algorithms/Geometry/PolyLineSimplification/ImaiIri.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.PolyLineSimplification.ImaiIri: lines with as few of their points as
possible, by looking at every shortcut between two of them.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Data.Geometry.Internal import ClosedLineSegment  #8 (line in Coconut source)
from prelude.Data.Geometry.Internal import LineSegment  #8 (line in Coconut source)
from prelude.Data.Geometry.Internal import sqDistanceToSeg  #8 (line in Coconut source)
from prelude.Data.Geometry.PolyLine import PolyLine  #13 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #16 (line in Coconut source)

@_coconut_tco  #20 (line in Coconut source)
def simplify(eps: T.Any, line: PolyLine[_coconut_typevar_P_0]) -> PolyLine[_coconut_typevar_P_0]:  #16 (line in Coconut source)
    """
    simplify :: (Ord r, Fractional r, Arity d) => r -> PolyLine d p r -> PolyLine d p r
    -- where no point that's left out is farther away from its shortcut than that
    """  #20 (line in Coconut source)
    return _coconut_tail_call_of(simplifyWith)(  #21 (line in Coconut source)
        lambda shortcut, part: all(  #22 (line in Coconut source)
            (sqDistanceToSeg(p, shortcut) <= eps * eps for p in part.points)),  #23 (line in Coconut source)
        line)  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplify)  #16 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #29 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def simplifyWith(  #29 (line in Coconut source)
    isValid: _coconut.typing.Callable[[LineSegment, PolyLine[_coconut_typevar_P_1]], bool],  #30 (line in Coconut source)
    line: PolyLine[_coconut_typevar_P_1]  #31 (line in Coconut source)
    ) -> PolyLine[_coconut_typevar_P_1]:  #32 (line in Coconut source)
    """
    simplifyWith :: (LineSegment d p r -> PolyLine d p r -> Bool) -> PolyLine d p r -> PolyLine d p r
    -- where a shortcut is taken only if it's valid instead of a part of the line
    """  #36 (line in Coconut source)
    _coconut_where_ps_0 = line.points  #38 (line in Coconut source)
    _coconut_where_hasShortcut_0 = lambda i, j: j == i + 1 or isValid(  #39 (line in Coconut source)
        ClosedLineSegment(_coconut_where_ps_0[i], _coconut_where_ps_0[j]), PolyLine(_coconut_where_ps_0[i:j + 1]))  #40 (line in Coconut source)


    return _coconut_tail_call_of(PolyLine)((_coconut_where_ps_0[i] for i in _shortest(_coconut_where_hasShortcut_0, [[0,],], range(1, len(_coconut_where_ps_0)))))  #37 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplifyWith)  #29 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def _shortest(  #44 (line in Coconut source)
    hasEdge: _coconut.typing.Callable[[int, int], bool],  #45 (line in Coconut source)
    paths: T.List[T.List[int]],  #46 (line in Coconut source)
    left: _coconut.typing.Sequence[int]  #47 (line in Coconut source)
    ) -> T.List[int]:  #48 (line in Coconut source)
    """A shortest path to the last point, from those to all that are so many steps away."""  #49 (line in Coconut source)
    while True:  #44 (line in Coconut source)
        if not left:  #50 (line in Coconut source)
            return paths[0]  #51 (line in Coconut source)
        found = {  #52 (line in Coconut source)
            j: path  #53 (line in Coconut source)
            for j in left  #54 (line in Coconut source)
            for path in paths[::-1]  #55 (line in Coconut source)
            if path[-1] < j and hasEdge(path[-1], j)}  #56 (line in Coconut source)
        following = [[*path, j] for j, path in found.items()]  #58 (line in Coconut source)
        if left[-1] in found:  #61 (line in Coconut source)
            return following[-1]  #60 (line in Coconut source)
        try:  #62 (line in Coconut source)
            _coconut_tre_check_0 = _shortest is _coconut_recursive_func_0  #62 (line in Coconut source)
        except _coconut.NameError:  #62 (line in Coconut source)
            _coconut_tre_check_0 = False  #62 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #62 (line in Coconut source)
            (hasEdge, paths, left,) = (hasEdge, following, [j for j in left if j not in found],)  #62 (line in Coconut source)
            continue  #62 (line in Coconut source)
        else:  #62 (line in Coconut source)
            return _coconut_tail_call_of(_shortest)(hasEdge, following, [j for j in left if j not in found])  #62 (line in Coconut source)
        return None  #44 (line in Coconut source)


_coconut_recursive_func_0 = _shortest  #44 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shortest)  #44 (line in Coconut source)


__all__ = [  #66 (line in Coconut source)
    "simplify",  #67 (line in Coconut source)
    "simplifyWith"]  #68 (line in Coconut source)
