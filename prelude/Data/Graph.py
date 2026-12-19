#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2fa6e48

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/Data/Graph.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph: graphs as adjacency arrays, depth-first search, topological
sorting, and strongly connected components, from Haskell's containers.

A Graph is an Array from vertices (ints) to lists of their successors.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.foldable import traverse  #11 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Data.Array import Array  #13 (line in Coconut source)
from prelude.Data.Array import accumArray  #13 (line in Coconut source)
from prelude.Data.Array import bounds  #13 (line in Coconut source)
from prelude.Data.Array import indices  #13 (line in Coconut source)
from prelude.Data.Array import assocs  #13 (line in Coconut source)
from prelude.Data.Array import index  #13 (line in Coconut source)
from prelude.Data.Array import listArray  #13 (line in Coconut source)
from prelude.Data.Tree import Node  #14 (line in Coconut source)
from prelude.Data.Tree import flatten  #14 (line in Coconut source)
from prelude.Data.Tree import postorder  #14 (line in Coconut source)


Vertex = int  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    Edge: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[int, int])'  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    Edge = _coconut_type_alias('Edge', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #18 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    Bounds: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[int, int])'  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    Bounds = _coconut_type_alias('Bounds', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #19 (line in Coconut source)

Graph = Array  #20 (line in Coconut source)
Table = Array  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #38 (line in Coconut source)
class _coconut_union_SCC(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    data SCC vertex = AcyclicSCC vertex | CyclicSCC [vertex]
    -- a strongly connected component: a vertex with no edge to itself, or
    --  a list of mutually reachable vertices
    """  #29 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _coconut_union_variants = ('AcyclicSCC', 'CyclicSCC')  #24 (line in Coconut source)

    def __toList__(self: SCC[_coconut_typevar_A_0]) -> T.List[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)
        _coconut_case_match_to_0 = self  #34 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
        if TYPE_CHECKING:  #35 (line in Coconut source)
            v = _coconut_sentinel  #35 (line in Coconut source)
        _coconut_match_temp_0 = AcyclicSCC  #35 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_0, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_0)  #35 (line in Coconut source)
        _coconut_case_match_check_0 = True  #35 (line in Coconut source)
        if _coconut_case_match_check_0:  #35 (line in Coconut source)
            _coconut_case_match_check_0 = False  #35 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #35 (line in Coconut source)
                if (_coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_0, AcyclicSCC)):  #35 (line in Coconut source)
                    if TYPE_CHECKING:  #35 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_case_match_to_0  #35 (line in Coconut source)
                    else:  #35 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #35 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_2) >= 1:  #35 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_2[0]  #35 (line in Coconut source)
                        _coconut_match_temp_3 = (_coconut.len(_coconut_match_temp_2) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_2[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_2) == 1  #35 (line in Coconut source)
                        if _coconut_match_temp_3:  #35 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_case_match_check_0:  #35 (line in Coconut source)
                    if _coconut_match_set_name_v is not _coconut_sentinel:  #35 (line in Coconut source)
                        v = _coconut_match_set_name_v  #35 (line in Coconut source)

            if not _coconut_case_match_check_0:  #35 (line in Coconut source)
                if (not _coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_0, AcyclicSCC)):  #35 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_self_match(AcyclicSCC, _coconut_case_match_to_0)  # type: _coconut.bool  #35 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_case_match_check_0:  #35 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #35 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #35 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_sentinel  #35 (line in Coconut source)
                        if _coconut_match_temp_4:  #35 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_case_match_to_0  #35 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #35 (line in Coconut source)
                        if _coconut_case_match_check_0:  #35 (line in Coconut source)
                            if _coconut_match_set_name_v is not _coconut_sentinel:  #35 (line in Coconut source)
                                v = _coconut_match_set_name_v  #35 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #35 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_sentinel  #35 (line in Coconut source)
                        if not _coconut_match_temp_4:  #35 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.getattr(AcyclicSCC, '__match_args__', ())  # type: _coconut.typing.Any  #35 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #35 (line in Coconut source)
                                raise _coconut.TypeError("AcyclicSCC.__match_args__ must be a tuple")  #35 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_5) < 1:  #35 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'AcyclicSCC' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #35 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #35 (line in Coconut source)
                            if _coconut_match_temp_6 is not _coconut_sentinel:  #35 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_6  #35 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #35 (line in Coconut source)
                        if _coconut_case_match_check_0:  #35 (line in Coconut source)
                            if _coconut_match_set_name_v is not _coconut_sentinel:  #35 (line in Coconut source)
                                v = _coconut_match_set_name_v  #35 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #35 (line in Coconut source)
            return [v,]  #35 (line in Coconut source)
        return list(self.vertices)  # type: ignore  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __fmap__(self: SCC[_coconut_typevar_A_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> SCC[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #38 (line in Coconut source)
        _coconut_case_match_to_1 = self  #38 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #39 (line in Coconut source)
        if TYPE_CHECKING:  #39 (line in Coconut source)
            v = _coconut_sentinel  #39 (line in Coconut source)
        _coconut_match_temp_7 = AcyclicSCC  #39 (line in Coconut source)
        _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_7, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_7)  #39 (line in Coconut source)
        _coconut_case_match_check_1 = True  #39 (line in Coconut source)
        if _coconut_case_match_check_1:  #39 (line in Coconut source)
            _coconut_case_match_check_1 = False  #39 (line in Coconut source)
            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #39 (line in Coconut source)
                if (_coconut_match_temp_8) and (_coconut.isinstance(_coconut_case_match_to_1, AcyclicSCC)):  #39 (line in Coconut source)
                    if TYPE_CHECKING:  #39 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_case_match_to_1  #39 (line in Coconut source)
                    else:  #39 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #39 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_9) >= 1:  #39 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_9[0]  #39 (line in Coconut source)
                        _coconut_match_temp_10 = (_coconut.len(_coconut_match_temp_9) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_9) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #39 (line in Coconut source)
                        if _coconut_match_temp_10:  #39 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #39 (line in Coconut source)
                if _coconut_case_match_check_1:  #39 (line in Coconut source)
                    if _coconut_match_set_name_v is not _coconut_sentinel:  #39 (line in Coconut source)
                        v = _coconut_match_set_name_v  #39 (line in Coconut source)

            if not _coconut_case_match_check_1:  #39 (line in Coconut source)
                if (not _coconut_match_temp_8) and (_coconut.isinstance(_coconut_case_match_to_1, AcyclicSCC)):  #39 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_self_match(AcyclicSCC, _coconut_case_match_to_1)  # type: _coconut.bool  #39 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #39 (line in Coconut source)
                if _coconut_case_match_check_1:  #39 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #39 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #39 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_sentinel  #39 (line in Coconut source)
                        if _coconut_match_temp_11:  #39 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_case_match_to_1  #39 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #39 (line in Coconut source)
                        if _coconut_case_match_check_1:  #39 (line in Coconut source)
                            if _coconut_match_set_name_v is not _coconut_sentinel:  #39 (line in Coconut source)
                                v = _coconut_match_set_name_v  #39 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #39 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_sentinel  #39 (line in Coconut source)
                        if not _coconut_match_temp_11:  #39 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.getattr(AcyclicSCC, '__match_args__', ())  # type: _coconut.typing.Any  #39 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_12, _coconut.tuple):  #39 (line in Coconut source)
                                raise _coconut.TypeError("AcyclicSCC.__match_args__ must be a tuple")  #39 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_12) < 1:  #39 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'AcyclicSCC' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #39 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_12[0], _coconut_sentinel)  #39 (line in Coconut source)
                            if _coconut_match_temp_13 is not _coconut_sentinel:  #39 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_13  #39 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #39 (line in Coconut source)
                        if _coconut_case_match_check_1:  #39 (line in Coconut source)
                            if _coconut_match_set_name_v is not _coconut_sentinel:  #39 (line in Coconut source)
                                v = _coconut_match_set_name_v  #39 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #39 (line in Coconut source)
            return _coconut_tail_call(AcyclicSCC, func(v))  #39 (line in Coconut source)
        return _coconut_tail_call(CyclicSCC, [func(v) for v in self.vertices])  # type: ignore  #40 (line in Coconut source)


    def __traverse__(self: SCC[_coconut_typevar_A_0], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)
        _coconut_case_match_to_2 = self  #42 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            v = _coconut_sentinel  #43 (line in Coconut source)
        _coconut_match_temp_14 = AcyclicSCC  #43 (line in Coconut source)
        _coconut_match_temp_15 = _coconut.getattr(_coconut_match_temp_14, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_14)  #43 (line in Coconut source)
        _coconut_case_match_check_2 = True  #43 (line in Coconut source)
        if _coconut_case_match_check_2:  #43 (line in Coconut source)
            _coconut_case_match_check_2 = False  #43 (line in Coconut source)
            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #43 (line in Coconut source)
                if (_coconut_match_temp_15) and (_coconut.isinstance(_coconut_case_match_to_2, AcyclicSCC)):  #43 (line in Coconut source)
                    if TYPE_CHECKING:  #43 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_case_match_to_2  #43 (line in Coconut source)
                    else:  #43 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #43 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_16) >= 1:  #43 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_16[0]  #43 (line in Coconut source)
                        _coconut_match_temp_17 = (_coconut.len(_coconut_match_temp_16) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_16) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_16[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_16) == 1  #43 (line in Coconut source)
                        if _coconut_match_temp_17:  #43 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #43 (line in Coconut source)
                if _coconut_case_match_check_2:  #43 (line in Coconut source)
                    if _coconut_match_set_name_v is not _coconut_sentinel:  #43 (line in Coconut source)
                        v = _coconut_match_set_name_v  #43 (line in Coconut source)

            if not _coconut_case_match_check_2:  #43 (line in Coconut source)
                if (not _coconut_match_temp_15) and (_coconut.isinstance(_coconut_case_match_to_2, AcyclicSCC)):  #43 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_self_match(AcyclicSCC, _coconut_case_match_to_2)  # type: _coconut.bool  #43 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #43 (line in Coconut source)
                if _coconut_case_match_check_2:  #43 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #43 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #43 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_sentinel  #43 (line in Coconut source)
                        if _coconut_match_temp_18:  #43 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_case_match_to_2  #43 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #43 (line in Coconut source)
                        if _coconut_case_match_check_2:  #43 (line in Coconut source)
                            if _coconut_match_set_name_v is not _coconut_sentinel:  #43 (line in Coconut source)
                                v = _coconut_match_set_name_v  #43 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #43 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_sentinel  #43 (line in Coconut source)
                        if not _coconut_match_temp_18:  #43 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut.getattr(AcyclicSCC, '__match_args__', ())  # type: _coconut.typing.Any  #43 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple):  #43 (line in Coconut source)
                                raise _coconut.TypeError("AcyclicSCC.__match_args__ must be a tuple")  #43 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_19) < 1:  #43 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'AcyclicSCC' only supports %s)" % (_coconut.len(_coconut_match_temp_19),))  #43 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_19[0], _coconut_sentinel)  #43 (line in Coconut source)
                            if _coconut_match_temp_20 is not _coconut_sentinel:  #43 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_20  #43 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #43 (line in Coconut source)
                        if _coconut_case_match_check_2:  #43 (line in Coconut source)
                            if _coconut_match_set_name_v is not _coconut_sentinel:  #43 (line in Coconut source)
                                v = _coconut_match_set_name_v  #43 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #43 (line in Coconut source)
            return fmap(AcyclicSCC, func(v))  #43 (line in Coconut source)
        return fmap(CyclicSCC, traverse(func, list(self.vertices)))  # type: ignore  #44 (line in Coconut source)



_coconut_union_SCC.__name__ = _coconut_union_SCC.__qualname__ = _coconut_py_str('SCC')  #24 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_AcyclicSCC(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __match_args__ = ('vertex',)  #30 (line in Coconut source)
        def __new__(cls, vertex: '_coconut_typevar_A_0'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def vertex(self) -> '_coconut_typevar_A_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_AcyclicSCC(_coconut.typing.NamedTuple("AcyclicSCC", [("vertex", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class AcyclicSCC(_coconut_union_SCC[_coconut_typevar_A_0], _coconut_data_fields_AcyclicSCC[_coconut_typevar_A_0], _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('vertex',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vertex,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_CyclicSCC(_coconut.typing.Tuple['T.List[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ('vertices',)  #31 (line in Coconut source)
        def __new__(cls, vertices: 'T.List[_coconut_typevar_A_0]'):  #31 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def vertices(self) -> 'T.List[_coconut_typevar_A_0]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_CyclicSCC(_coconut.typing.NamedTuple("CyclicSCC", [("vertices", 'T.List[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class CyclicSCC(_coconut_union_SCC[_coconut_typevar_A_0], _coconut_data_fields_CyclicSCC[_coconut_typevar_A_0], _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('vertices',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vertices,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)


if TYPE_CHECKING:  #24 (line in Coconut source)
    SCC = _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]]  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    SCC = _coconut_union_SCC  #24 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #47 (line in Coconut source)

def flattenSCC(scc: SCC[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_A_1]:  #47 (line in Coconut source)
    """
    flattenSCC :: SCC vertex -> [vertex]
    """  #50 (line in Coconut source)
    _coconut_case_match_to_3 = scc  #51 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        v = _coconut_sentinel  #52 (line in Coconut source)
    _coconut_match_temp_21 = AcyclicSCC  #52 (line in Coconut source)
    _coconut_match_temp_22 = _coconut.getattr(_coconut_match_temp_21, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_21)  #52 (line in Coconut source)
    _coconut_case_match_check_3 = True  #52 (line in Coconut source)
    if _coconut_case_match_check_3:  #52 (line in Coconut source)
        _coconut_case_match_check_3 = False  #52 (line in Coconut source)
        if not _coconut_case_match_check_3:  #52 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #52 (line in Coconut source)
            if (_coconut_match_temp_22) and (_coconut.isinstance(_coconut_case_match_to_3, AcyclicSCC)):  #52 (line in Coconut source)
                if TYPE_CHECKING:  #52 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_case_match_to_3  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #52 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_23) >= 1:  #52 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_23[0]  #52 (line in Coconut source)
                    _coconut_match_temp_24 = (_coconut.len(_coconut_match_temp_23) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_23) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_23[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_23) == 1  #52 (line in Coconut source)
                    if _coconut_match_temp_24:  #52 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #52 (line in Coconut source)
            if _coconut_case_match_check_3:  #52 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #52 (line in Coconut source)
                    v = _coconut_match_set_name_v  #52 (line in Coconut source)

        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #52 (line in Coconut source)
            if (not _coconut_match_temp_22) and (_coconut.isinstance(_coconut_case_match_to_3, AcyclicSCC)):  #52 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_self_match(AcyclicSCC, _coconut_case_match_to_3)  # type: _coconut.bool  #52 (line in Coconut source)
                _coconut_case_match_check_3 = True  #52 (line in Coconut source)
            if _coconut_case_match_check_3:  #52 (line in Coconut source)
                _coconut_case_match_check_3 = False  #52 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #52 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #52 (line in Coconut source)
                    if _coconut_match_temp_25:  #52 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_case_match_to_3  #52 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #52 (line in Coconut source)
                    if _coconut_case_match_check_3:  #52 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #52 (line in Coconut source)
                            v = _coconut_match_set_name_v  #52 (line in Coconut source)

                if not _coconut_case_match_check_3:  #52 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #52 (line in Coconut source)
                    if not _coconut_match_temp_25:  #52 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.getattr(AcyclicSCC, '__match_args__', ())  # type: _coconut.typing.Any  #52 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_26, _coconut.tuple):  #52 (line in Coconut source)
                            raise _coconut.TypeError("AcyclicSCC.__match_args__ must be a tuple")  #52 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_26) < 1:  #52 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'AcyclicSCC' only supports %s)" % (_coconut.len(_coconut_match_temp_26),))  #52 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_26[0], _coconut_sentinel)  #52 (line in Coconut source)
                        if _coconut_match_temp_27 is not _coconut_sentinel:  #52 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_27  #52 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #52 (line in Coconut source)
                    if _coconut_case_match_check_3:  #52 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #52 (line in Coconut source)
                            v = _coconut_match_set_name_v  #52 (line in Coconut source)




    if _coconut_case_match_check_3 is True:  #52 (line in Coconut source)
        return [v,]  #53 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #54 (line in Coconut source)
        if TYPE_CHECKING:  #54 (line in Coconut source)
            vs = _coconut_sentinel  #54 (line in Coconut source)
        _coconut_match_temp_28 = CyclicSCC  #54 (line in Coconut source)
        _coconut_match_temp_29 = _coconut.getattr(_coconut_match_temp_28, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_28)  #54 (line in Coconut source)
        _coconut_case_match_check_3 = True  #54 (line in Coconut source)
        if _coconut_case_match_check_3:  #54 (line in Coconut source)
            _coconut_case_match_check_3 = False  #54 (line in Coconut source)
            if not _coconut_case_match_check_3:  #54 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_sentinel  #54 (line in Coconut source)
                if (_coconut_match_temp_29) and (_coconut.isinstance(_coconut_case_match_to_3, CyclicSCC)):  #54 (line in Coconut source)
                    if TYPE_CHECKING:  #54 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_case_match_to_3  #54 (line in Coconut source)
                    else:  #54 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #54 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_30) >= 1:  #54 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_30[0]  #54 (line in Coconut source)
                        _coconut_match_temp_31 = (_coconut.len(_coconut_match_temp_30) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_30) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_30[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_30) == 1  #54 (line in Coconut source)
                        if _coconut_match_temp_31:  #54 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #54 (line in Coconut source)
                if _coconut_case_match_check_3:  #54 (line in Coconut source)
                    if _coconut_match_set_name_vs is not _coconut_sentinel:  #54 (line in Coconut source)
                        vs = _coconut_match_set_name_vs  #54 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #54 (line in Coconut source)
                if (not _coconut_match_temp_29) and (_coconut.isinstance(_coconut_case_match_to_3, CyclicSCC)):  #54 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_self_match(CyclicSCC, _coconut_case_match_to_3)  # type: _coconut.bool  #54 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #54 (line in Coconut source)
                if _coconut_case_match_check_3:  #54 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #54 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #54 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_sentinel  #54 (line in Coconut source)
                        if _coconut_match_temp_32:  #54 (line in Coconut source)
                            _coconut_match_set_name_vs = _coconut_case_match_to_3  #54 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #54 (line in Coconut source)
                        if _coconut_case_match_check_3:  #54 (line in Coconut source)
                            if _coconut_match_set_name_vs is not _coconut_sentinel:  #54 (line in Coconut source)
                                vs = _coconut_match_set_name_vs  #54 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #54 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_sentinel  #54 (line in Coconut source)
                        if not _coconut_match_temp_32:  #54 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut.getattr(CyclicSCC, '__match_args__', ())  # type: _coconut.typing.Any  #54 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_33, _coconut.tuple):  #54 (line in Coconut source)
                                raise _coconut.TypeError("CyclicSCC.__match_args__ must be a tuple")  #54 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_33) < 1:  #54 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'CyclicSCC' only supports %s)" % (_coconut.len(_coconut_match_temp_33),))  #54 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_33[0], _coconut_sentinel)  #54 (line in Coconut source)
                            if _coconut_match_temp_34 is not _coconut_sentinel:  #54 (line in Coconut source)
                                _coconut_match_set_name_vs = _coconut_match_temp_34  #54 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #54 (line in Coconut source)
                        if _coconut_case_match_check_3:  #54 (line in Coconut source)
                            if _coconut_match_set_name_vs is not _coconut_sentinel:  #54 (line in Coconut source)
                                vs = _coconut_match_set_name_vs  #54 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #54 (line in Coconut source)
            return list(vs)  #55 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #51 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, AcyclicSCC):  #51 (line in Coconut source)
                _coconut.match_already_handled()  #51 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_3, CyclicSCC):  #51 (line in Coconut source)
                _coconut.match_already_handled()  #51 (line in Coconut source)
            else:  #51 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #51 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenSCC)  #47 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #58 (line in Coconut source)

def flattenSCCs(sccs: _coconut.typing.Iterable[SCC[_coconut_typevar_A_2]]) -> T.List[_coconut_typevar_A_2]:  #58 (line in Coconut source)
    """
    flattenSCCs :: [SCC a] -> [a]
    """  #61 (line in Coconut source)
    return [v for scc in sccs for v in flattenSCC(scc)]  #62 (line in Coconut source)


# Building graphs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenSCCs)  #58 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def vertices(g: Array[T.List[int]]) -> T.List[int]:  #68 (line in Coconut source)
    """
    vertices :: Graph -> [Vertex]
    """  #71 (line in Coconut source)
    return _coconut_tail_call(indices, g)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #68 (line in Coconut source)


def edges(g: Array[T.List[int]]) -> T.List[Edge]:  #75 (line in Coconut source)
    """
    edges :: Graph -> [Edge]
    """  #78 (line in Coconut source)
    return [(v, w) for v, ws in assocs(g) for w in ws]  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def buildG(bnds: Bounds, edges_: _coconut.typing.Iterable[Edge]) -> Array[T.List[int]]:  #82 (line in Coconut source)
    """
    buildG :: Bounds -> [Edge] -> Graph
    -- each vertex's successors are listed in the order of the edges
    """  #86 (line in Coconut source)
    return _coconut_tail_call(accumArray, lambda ws, w: ws + [w,], [], bnds, edges_)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildG)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def transposeG(g: Array[T.List[int]]) -> Array[T.List[int]]:  #90 (line in Coconut source)
    """
    transposeG :: Graph -> Graph
    -- the graph with every edge reversed
    """  #94 (line in Coconut source)
    return _coconut_tail_call(buildG, bounds(g), [(w, v) for v, w in edges(g)])  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transposeG)  #90 (line in Coconut source)


def outdegree(g: Array[T.List[int]]) -> Array[int]:  #98 (line in Coconut source)
    """
    outdegree :: Graph -> Array Vertex Int
    """  #101 (line in Coconut source)
    return fmap(len, g)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outdegree)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def indegree(g: Array[T.List[int]]) -> Array[int]:  #105 (line in Coconut source)
    """
    indegree :: Graph -> Array Vertex Int
    """  #108 (line in Coconut source)
    return _coconut_tail_call(outdegree, transposeG(g))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indegree)  #105 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #112 (line in Coconut source)

def graphFromEdges(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut_typevar_K_0, T.List[_coconut_typevar_K_0]])],) -> (_coconut.typing.Tuple[Array[T.List[int]], _coconut.typing.Callable[[int], (_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut_typevar_K_0, T.List[_coconut_typevar_K_0]])], _coconut.typing.Callable[[_coconut_typevar_K_0], Maybe[int]]]):  #112 (line in Coconut source)
    """
    graphFromEdges :: Ord key => [(node, key, [key])] -> (Graph, Vertex -> (node, key, [key]), key -> Maybe Vertex)
    -- each entry is a node, its key, and the keys of its successors;
    --  vertices are numbered in key order, and successor keys that aren't
    --  in the list are dropped
    """  #120 (line in Coconut source)
    table = (tuple)(sorted(entries, key=(lambda entry: entry[1])))  # type: ignore  #121 (line in Coconut source)
    vertex_of = {key: v for v, (_, key, _) in enumerate(table)}  #122 (line in Coconut source)
    bnds = (0, len(table) - 1)  #123 (line in Coconut source)
    graph = listArray(bnds, [[vertex_of[k] for k in ks if k in vertex_of] for _, _, ks in table])  #124 (line in Coconut source)
    return graph, table.__getitem__, (lambda k: Just(vertex_of[k]) if k in vertex_of else nothing)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphFromEdges)  #112 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #128 (line in Coconut source)

def graphFromEdges_(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_1, _coconut_typevar_K_1, T.List[_coconut_typevar_K_1]])]) -> (_coconut.typing.Tuple[Array[T.List[int]], _coconut.typing.Callable[[int], (_coconut.typing.Tuple[_coconut_typevar_N_1, _coconut_typevar_K_1, T.List[_coconut_typevar_K_1]])]]):  #128 (line in Coconut source)
    """
    graphFromEdges' :: Ord key => [(node, key, [key])] -> (Graph, Vertex -> (node, key, [key]))
    """  #131 (line in Coconut source)
    _coconut_where_g_0, _coconut_where_node_from_vertex_0, _coconut_where___0 = graphFromEdges(entries)  #133 (line in Coconut source)


# Depth-first search:


    return (_coconut_where_g_0, _coconut_where_node_from_vertex_0)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphFromEdges_)  #128 (line in Coconut source)


def dfs(g: Array[T.List[int]], roots: _coconut.typing.Iterable[int]) -> T.List[Node[int]]:  #139 (line in Coconut source)
    """
    dfs :: Graph -> [Vertex] -> [Tree Vertex]
    -- the spanning forest of the vertices reachable from roots, visiting
    --  roots and successors in order
    """  #144 (line in Coconut source)
# an explicit stack (so deep graphs don't overflow Python's stack) and
#  a visited set, like the ST monad in Haskell's implementation: Python
#  has no persistent set (frozenset updates copy), so this is mutable
    visited: T.Set[int] = set()  #148 (line in Coconut source)
    forest: T.List[Node[int]] = []  #149 (line in Coconut source)
    for root in roots:  #150 (line in Coconut source)
        if root in visited:  #151 (line in Coconut source)
            continue  #152 (line in Coconut source)
        visited.add(root)  # NOQA (local visited set)  #153 (line in Coconut source)
# each frame is (vertex, its successors still to visit, its children so far)
        stack = [(root, iter(index(g, root)), []),]  #155 (line in Coconut source)
        while stack:  #156 (line in Coconut source)
            v, todo, children = stack[-1]  #157 (line in Coconut source)
            w = next((w for w in todo if w not in visited), None)  #158 (line in Coconut source)
            if w is not None:  #159 (line in Coconut source)
                visited.add(w)  # NOQA (local visited set)  #160 (line in Coconut source)
                stack.append((w, iter(index(g, w)), []))  # NOQA (local stack)  #161 (line in Coconut source)
            else:  #162 (line in Coconut source)
                stack.pop()  # NOQA (local stack)  #163 (line in Coconut source)
                (stack[-1][2] if stack else forest).append(Node(v, children))  # NOQA (local stack)  #164 (line in Coconut source)
    return forest  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfs)  #139 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def dff(g: Array[T.List[int]]) -> T.List[Node[int]]:  #168 (line in Coconut source)
    """
    dff :: Graph -> [Tree Vertex]
    """  #171 (line in Coconut source)
    return _coconut_tail_call(dfs, g, vertices(g))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dff)  #168 (line in Coconut source)


def postOrd(g: Array[T.List[int]]) -> T.List[int]:  #175 (line in Coconut source)
    """
    postOrd :: Graph -> [Vertex]
    """  #178 (line in Coconut source)
    return [t.rootLabel for tree in dff(g) for t in postorder(tree)]  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postOrd)  #175 (line in Coconut source)


def topSort(g: Array[T.List[int]]) -> T.List[int]:  #182 (line in Coconut source)
    """
    topSort :: Graph -> [Vertex]
    -- every vertex comes before its successors (if the graph is acyclic)
    """  #186 (line in Coconut source)
    return postOrd(g)[::-1]  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topSort)  #182 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def reverseTopSort(g: Array[T.List[int]]) -> T.List[int]:  #190 (line in Coconut source)
    """
    reverseTopSort :: Graph -> [Vertex]
    """  #193 (line in Coconut source)
    return _coconut_tail_call(postOrd, g)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseTopSort)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def components(g: Array[T.List[int]]) -> T.List[Node[int]]:  #197 (line in Coconut source)
    """
    components :: Graph -> [Tree Vertex]
    -- the connected components, ignoring edge directions
    """  #201 (line in Coconut source)
    return _coconut_tail_call(dff, buildG(bounds(g), edges(g) + [(w, v) for v, w in edges(g)]))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(components)  #197 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def scc(g: Array[T.List[int]]) -> T.List[Node[int]]:  #205 (line in Coconut source)
    """
    scc :: Graph -> [Tree Vertex]
    -- the strongly connected components, in reverse topological order
    """  #209 (line in Coconut source)
    return _coconut_tail_call(dfs, g, (reversed)(reverseTopSort(transposeG(g))))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scc)  #205 (line in Coconut source)


def reachable(g: Array[T.List[int]], v: int) -> T.List[int]:  #213 (line in Coconut source)
    """
    reachable :: Graph -> Vertex -> [Vertex]
    """  #216 (line in Coconut source)
    return [x for t in dfs(g, [v,]) for x in flatten(t)]  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachable)  #213 (line in Coconut source)


def path(g: Array[T.List[int]], v: int, w: int) -> bool:  #220 (line in Coconut source)
    """
    path :: Graph -> Vertex -> Vertex -> Bool
    """  #223 (line in Coconut source)
    return w in reachable(g, v)  #224 (line in Coconut source)


# Strongly connected components of keyed nodes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #220 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #230 (line in Coconut source)
_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #230 (line in Coconut source)

def stronglyConnCompR(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]) -> T.List[SCC[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]]:  #230 (line in Coconut source)
    """
    stronglyConnCompR :: Ord key => [(node, key, [key])] -> [SCC (node, key, [key])]
    -- the strongly connected components, in reverse topological order
    --  (each component comes after every component it depends on)
    """  #235 (line in Coconut source)
    items = list(entries)  #236 (line in Coconut source)
    if not items:  #237 (line in Coconut source)
        return []  #238 (line in Coconut source)
    g, node_from_vertex, _ = graphFromEdges(items)  #239 (line in Coconut source)

    @_coconut_tco  #241 (line in Coconut source)
    def decode(t: Node[int]) -> SCC[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]:  #241 (line in Coconut source)
        v = t.rootLabel  #242 (line in Coconut source)
        if t.subForest or v in index(g, v):  #243 (line in Coconut source)
            return _coconut_tail_call(CyclicSCC, [node_from_vertex(x) for x in flatten(t)])  #244 (line in Coconut source)
        return _coconut_tail_call(AcyclicSCC, node_from_vertex(v))  #245 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode, None, {"Node": lambda: Node, "int": lambda: int, "SCC": lambda: SCC, "_coconut": lambda: _coconut, "_coconut_typevar_N_2": lambda: _coconut_typevar_N_2, "_coconut_typevar_K_2": lambda: _coconut_typevar_K_2, "T": lambda: T})  #241 (line in Coconut source)


    return [decode(t) for t in scc(g)]  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stronglyConnCompR)  #230 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #250 (line in Coconut source)
_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #250 (line in Coconut source)

def stronglyConnComp(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_3, _coconut_typevar_K_3, T.List[_coconut_typevar_K_3]])]) -> T.List[SCC[_coconut_typevar_N_3]]:  #250 (line in Coconut source)
    """
    stronglyConnComp :: Ord key => [(node, key, [key])] -> [SCC node]
    """  #253 (line in Coconut source)
    return [T.cast(SCC[_coconut_typevar_N_3], fmap(_coconut.operator.itemgetter((0)), c)) for c in stronglyConnCompR(entries)]  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stronglyConnComp)  #250 (line in Coconut source)


__all__ = ["Vertex", "Edge", "Bounds", "Graph", "Table", "SCC", "AcyclicSCC", "CyclicSCC", "flattenSCC", "flattenSCCs", "vertices", "edges", "buildG", "transposeG", "outdegree", "indegree", "graphFromEdges", "graphFromEdges_", "dfs", "dff", "postOrd", "topSort", "reverseTopSort", "components", "scc", "reachable", "path", "stronglyConnCompR", "stronglyConnComp"]  #257 (line in Coconut source)
