#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfc6514e0

# Compiled with Coconut version 3.3.1-post_dev14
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
_coconut_header_info = ('3.3.1-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #39 (line in Coconut source)
class _coconut_union_SCC(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    data SCC vertex = AcyclicSCC vertex | CyclicSCC [vertex]
    -- a strongly connected component: a vertex with no edge to itself, or
    --  a list of mutually reachable vertices
    """  #29 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SCC[_coconut.typing.Any]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SCC[_coconut.typing.Any]]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('AcyclicSCC', 'CyclicSCC')  #24 (line in Coconut source)

    if TYPE_CHECKING:  #34 (line in Coconut source)
        def __toList__(self: SCC[_coconut_typevar_A_0]) -> T.List[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #34 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: SCC[_coconut_typevar_A_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC):  #34 (line in Coconut source)
                pass  #34 (line in Coconut source)
            elif _coconut.isinstance(self, CyclicSCC):  #34 (line in Coconut source)
                pass  #34 (line in Coconut source)
            else:  #34 (line in Coconut source)
                _coconut.match_must_be_total(self)  #34 (line in Coconut source)

    else:  #34 (line in Coconut source)
        @_coconut_mark_as_match  #34 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #34 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #34 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #34 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
                if TYPE_CHECKING:  #36 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_sentinel  #36 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_sentinel  #36 (line in Coconut source)
                    _coconut_match_temp_2 = False  # type: _coconut.bool  #36 (line in Coconut source)
                    v = _coconut_sentinel  #36 (line in Coconut source)
                if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #36 (line in Coconut source)
                    _coconut_match_temp_3 = AcyclicSCC  #36 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, _coconut_match_temp_3)):  #36 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_3, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_3)  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    _coconut_match_check_0 = False  #36 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #36 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_sentinel  #36 (line in Coconut source)
                        if _coconut_match_temp_1:  #36 (line in Coconut source)
                            if TYPE_CHECKING:  #36 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_temp_0  #36 (line in Coconut source)
                            else:  #36 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_tuple_getitem(_coconut_match_temp_0, _coconut_all_fields)  #36 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_4) >= 1:  #36 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_4[0]  #36 (line in Coconut source)
                                _coconut_match_temp_5 = (_coconut.len(_coconut_match_temp_4) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_4) <= _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {}) and _coconut_match_temp_4[i] == _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_0, "__match_args__") else _coconut.len(_coconut_match_temp_4) == 1  #36 (line in Coconut source)
                                if _coconut_match_temp_5:  #36 (line in Coconut source)
                                    _coconut_match_check_0 = True  #36 (line in Coconut source)
                        if _coconut_match_check_0:  #36 (line in Coconut source)
                            if _coconut_match_set_name_v is not _coconut_sentinel:  #36 (line in Coconut source)
                                v = _coconut_match_set_name_v  #36 (line in Coconut source)

                    if not _coconut_match_check_0:  #36 (line in Coconut source)
                        if not _coconut_match_temp_1:  #36 (line in Coconut source)
                            if TYPE_CHECKING:  #36 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_0, AcyclicSCC)  #36 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut_self_match(AcyclicSCC, _coconut_match_temp_0)  #36 (line in Coconut source)
                            else:  #36 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut_self_match(AcyclicSCC, _coconut_match_temp_0)  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
                        if _coconut_match_check_0:  #36 (line in Coconut source)
                            _coconut_match_check_0 = False  #36 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #36 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #36 (line in Coconut source)
                                if _coconut_match_temp_2:  #36 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_0  #36 (line in Coconut source)
                                    _coconut_match_check_0 = True  #36 (line in Coconut source)
                                if _coconut_match_check_0:  #36 (line in Coconut source)
                                    if _coconut_match_set_name_v is not _coconut_sentinel:  #36 (line in Coconut source)
                                        v = _coconut_match_set_name_v  #36 (line in Coconut source)

                            if not _coconut_match_check_0:  #36 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #36 (line in Coconut source)
                                if not _coconut_match_temp_2:  #36 (line in Coconut source)
                                    _coconut_match_temp_6 = _coconut.getattr(AcyclicSCC, '__match_args__', ())  # type: _coconut.typing.Any  #36 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_6) is not _coconut.tuple:  #36 (line in Coconut source)
                                        raise _coconut.TypeError("AcyclicSCC.__match_args__ must be a tuple")  #36 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_6) < 1:  #36 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'AcyclicSCC' only supports %s)" % (_coconut.len(_coconut_match_temp_6),))  #36 (line in Coconut source)
                                    _coconut_match_temp_7 = _coconut.getattr(_coconut_match_temp_0, _coconut_match_temp_6[0], _coconut_sentinel)  #36 (line in Coconut source)
                                    if _coconut_match_temp_7 is not _coconut_sentinel:  #36 (line in Coconut source)
                                        _coconut_match_set_name_v = _coconut_match_temp_7  #36 (line in Coconut source)
                                        _coconut_match_check_0 = True  #36 (line in Coconut source)
                                if _coconut_match_check_0:  #36 (line in Coconut source)
                                    if _coconut_match_set_name_v is not _coconut_sentinel:  #36 (line in Coconut source)
                                        v = _coconut_match_set_name_v  #36 (line in Coconut source)





                if _coconut_match_check_0:  #36 (line in Coconut source)

                        return [v,]  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], CyclicSCC)):  #37 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
                    if TYPE_CHECKING:  #37 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #37 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_sentinel  #37 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_sentinel  #37 (line in Coconut source)
                        _coconut_match_temp_10 = False  # type: _coconut.bool  #37 (line in Coconut source)
                        vs = _coconut_sentinel  #37 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[0]  #37 (line in Coconut source)
                        _coconut_match_temp_11 = CyclicSCC  #37 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, _coconut_match_temp_11)):  #37 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                    if _coconut_match_check_0:  #37 (line in Coconut source)
                        _coconut_match_check_0 = False  #37 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #37 (line in Coconut source)
                            _coconut_match_set_name_vs = _coconut_sentinel  #37 (line in Coconut source)
                            if _coconut_match_temp_9:  #37 (line in Coconut source)
                                if TYPE_CHECKING:  #37 (line in Coconut source)
                                    _coconut_match_temp_12 = _coconut_match_temp_8  #37 (line in Coconut source)
                                else:  #37 (line in Coconut source)
                                    _coconut_match_temp_12 = _coconut_tuple_getitem(_coconut_match_temp_8, _coconut_all_fields)  #37 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_12) >= 1:  #37 (line in Coconut source)
                                    _coconut_match_set_name_vs = _coconut_match_temp_12[0]  #37 (line in Coconut source)
                                    _coconut_match_temp_13 = (_coconut.len(_coconut_match_temp_12) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_12) <= _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_8, "_coconut_data_defaults", {}) and _coconut_match_temp_12[i] == _coconut.getattr(_coconut_match_temp_8, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_8, "__match_args__") else _coconut.len(_coconut_match_temp_12) == 1  #37 (line in Coconut source)
                                    if _coconut_match_temp_13:  #37 (line in Coconut source)
                                        _coconut_match_check_0 = True  #37 (line in Coconut source)
                            if _coconut_match_check_0:  #37 (line in Coconut source)
                                if _coconut_match_set_name_vs is not _coconut_sentinel:  #37 (line in Coconut source)
                                    vs = _coconut_match_set_name_vs  #37 (line in Coconut source)

                        if not _coconut_match_check_0:  #37 (line in Coconut source)
                            if not _coconut_match_temp_9:  #37 (line in Coconut source)
                                if TYPE_CHECKING:  #37 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_8, CyclicSCC)  #37 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut_self_match(CyclicSCC, _coconut_match_temp_8)  #37 (line in Coconut source)
                                else:  #37 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut_self_match(CyclicSCC, _coconut_match_temp_8)  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                            if _coconut_match_check_0:  #37 (line in Coconut source)
                                _coconut_match_check_0 = False  #37 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #37 (line in Coconut source)
                                    _coconut_match_set_name_vs = _coconut_sentinel  #37 (line in Coconut source)
                                    if _coconut_match_temp_10:  #37 (line in Coconut source)
                                        _coconut_match_set_name_vs = _coconut_match_temp_8  #37 (line in Coconut source)
                                        _coconut_match_check_0 = True  #37 (line in Coconut source)
                                    if _coconut_match_check_0:  #37 (line in Coconut source)
                                        if _coconut_match_set_name_vs is not _coconut_sentinel:  #37 (line in Coconut source)
                                            vs = _coconut_match_set_name_vs  #37 (line in Coconut source)

                                if not _coconut_match_check_0:  #37 (line in Coconut source)
                                    _coconut_match_set_name_vs = _coconut_sentinel  #37 (line in Coconut source)
                                    if not _coconut_match_temp_10:  #37 (line in Coconut source)
                                        _coconut_match_temp_14 = _coconut.getattr(CyclicSCC, '__match_args__', ())  # type: _coconut.typing.Any  #37 (line in Coconut source)
                                        if _coconut_type(_coconut_match_temp_14) is not _coconut.tuple:  #37 (line in Coconut source)
                                            raise _coconut.TypeError("CyclicSCC.__match_args__ must be a tuple")  #37 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_14) < 1:  #37 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'CyclicSCC' only supports %s)" % (_coconut.len(_coconut_match_temp_14),))  #37 (line in Coconut source)
                                        _coconut_match_temp_15 = _coconut.getattr(_coconut_match_temp_8, _coconut_match_temp_14[0], _coconut_sentinel)  #37 (line in Coconut source)
                                        if _coconut_match_temp_15 is not _coconut_sentinel:  #37 (line in Coconut source)
                                            _coconut_match_set_name_vs = _coconut_match_temp_15  #37 (line in Coconut source)
                                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                                    if _coconut_match_check_0:  #37 (line in Coconut source)
                                        if _coconut_match_set_name_vs is not _coconut_sentinel:  #37 (line in Coconut source)
                                            vs = _coconut_match_set_name_vs  #37 (line in Coconut source)





                if _coconut_match_check_0:  #37 (line in Coconut source)

                        return list(vs)  #37 (line in Coconut source)


            if _coconut_match_check_0 is False:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__:', _coconut_match_args)  #34 (line in Coconut source)




    if TYPE_CHECKING:  #39 (line in Coconut source)
        @_coconut_tco  #39 (line in Coconut source)
        def __fmap__(self: SCC[_coconut_typevar_A_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> SCC[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #39 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self: SCC[_coconut_typevar_A_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC):  #39 (line in Coconut source)
                pass  #39 (line in Coconut source)
            elif _coconut.isinstance(self, CyclicSCC):  #39 (line in Coconut source)
                pass  #39 (line in Coconut source)
            else:  #39 (line in Coconut source)
                _coconut.match_must_be_total(self)  #39 (line in Coconut source)

    else:  #39 (line in Coconut source)
        @_coconut_tco  #39 (line in Coconut source)
        @_coconut_mark_as_match  #40 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #39 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #39 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #39 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #39 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #39 (line in Coconut source)
            if not _coconut_match_check_1:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #41 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #41 (line in Coconut source)
                if TYPE_CHECKING:  #41 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_sentinel  #41 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_sentinel  #41 (line in Coconut source)
                    _coconut_match_temp_18 = False  # type: _coconut.bool  #41 (line in Coconut source)
                    func = _coconut_sentinel  #41 (line in Coconut source)
                    v = _coconut_sentinel  #41 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #41 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #41 (line in Coconut source)
                    _coconut_match_temp_20 = AcyclicSCC  #41 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_19  #41 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, _coconut_match_temp_20)):  #41 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut.getattr(_coconut_match_temp_20, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_20)  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_1 = True  #41 (line in Coconut source)
                if _coconut_match_check_1:  #41 (line in Coconut source)
                    _coconut_match_check_1 = False  #41 (line in Coconut source)
                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #41 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_sentinel  #41 (line in Coconut source)
                        if _coconut_match_temp_17:  #41 (line in Coconut source)
                            if TYPE_CHECKING:  #41 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_16  #41 (line in Coconut source)
                            else:  #41 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_tuple_getitem(_coconut_match_temp_16, _coconut_all_fields)  #41 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_21) >= 1:  #41 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_21[0]  #41 (line in Coconut source)
                                _coconut_match_temp_22 = (_coconut.len(_coconut_match_temp_21) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_21) <= _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_16, "_coconut_data_defaults", {}) and _coconut_match_temp_21[i] == _coconut.getattr(_coconut_match_temp_16, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_16, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_16, "__match_args__") else _coconut.len(_coconut_match_temp_21) == 1  #41 (line in Coconut source)
                                if _coconut_match_temp_22:  #41 (line in Coconut source)
                                    _coconut_match_check_1 = True  #41 (line in Coconut source)
                        if _coconut_match_check_1:  #41 (line in Coconut source)
                            if _coconut_match_set_name_v is not _coconut_sentinel:  #41 (line in Coconut source)
                                v = _coconut_match_set_name_v  #41 (line in Coconut source)

                    if not _coconut_match_check_1:  #41 (line in Coconut source)
                        if not _coconut_match_temp_17:  #41 (line in Coconut source)
                            if TYPE_CHECKING:  #41 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_16, AcyclicSCC)  #41 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_self_match(AcyclicSCC, _coconut_match_temp_16)  #41 (line in Coconut source)
                            else:  #41 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_self_match(AcyclicSCC, _coconut_match_temp_16)  #41 (line in Coconut source)
                            _coconut_match_check_1 = True  #41 (line in Coconut source)
                        if _coconut_match_check_1:  #41 (line in Coconut source)
                            _coconut_match_check_1 = False  #41 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #41 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #41 (line in Coconut source)
                                if _coconut_match_temp_18:  #41 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_16  #41 (line in Coconut source)
                                    _coconut_match_check_1 = True  #41 (line in Coconut source)
                                if _coconut_match_check_1:  #41 (line in Coconut source)
                                    if _coconut_match_set_name_v is not _coconut_sentinel:  #41 (line in Coconut source)
                                        v = _coconut_match_set_name_v  #41 (line in Coconut source)

                            if not _coconut_match_check_1:  #41 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #41 (line in Coconut source)
                                if not _coconut_match_temp_18:  #41 (line in Coconut source)
                                    _coconut_match_temp_23 = _coconut.getattr(AcyclicSCC, '__match_args__', ())  # type: _coconut.typing.Any  #41 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_23) is not _coconut.tuple:  #41 (line in Coconut source)
                                        raise _coconut.TypeError("AcyclicSCC.__match_args__ must be a tuple")  #41 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_23) < 1:  #41 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'AcyclicSCC' only supports %s)" % (_coconut.len(_coconut_match_temp_23),))  #41 (line in Coconut source)
                                    _coconut_match_temp_24 = _coconut.getattr(_coconut_match_temp_16, _coconut_match_temp_23[0], _coconut_sentinel)  #41 (line in Coconut source)
                                    if _coconut_match_temp_24 is not _coconut_sentinel:  #41 (line in Coconut source)
                                        _coconut_match_set_name_v = _coconut_match_temp_24  #41 (line in Coconut source)
                                        _coconut_match_check_1 = True  #41 (line in Coconut source)
                                if _coconut_match_check_1:  #41 (line in Coconut source)
                                    if _coconut_match_set_name_v is not _coconut_sentinel:  #41 (line in Coconut source)
                                        v = _coconut_match_set_name_v  #41 (line in Coconut source)




                if _coconut_match_check_1:  #41 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #41 (line in Coconut source)
                        func = _coconut_match_set_name_func  #41 (line in Coconut source)

                if _coconut_match_check_1:  #41 (line in Coconut source)

                        return _coconut_tail_call_of(AcyclicSCC)(func(v))  #41 (line in Coconut source)

            if not _coconut_match_check_1:  #42 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs_store))) and (_coconut.isinstance(_coconut_match_args[0], CyclicSCC)):  #42 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #42 (line in Coconut source)
                    if TYPE_CHECKING:  #42 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #42 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_sentinel  #42 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_sentinel  #42 (line in Coconut source)
                        _coconut_match_temp_27 = False  # type: _coconut.bool  #42 (line in Coconut source)
                        func = _coconut_sentinel  #42 (line in Coconut source)
                        vs = _coconut_sentinel  #42 (line in Coconut source)
                    if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[0]  #42 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #42 (line in Coconut source)
                        _coconut_match_temp_29 = CyclicSCC  #42 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_28  #42 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_25, _coconut_match_temp_29)):  #42 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut.getattr(_coconut_match_temp_29, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_29)  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_1 = True  #42 (line in Coconut source)
                    if _coconut_match_check_1:  #42 (line in Coconut source)
                        _coconut_match_check_1 = False  #42 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #42 (line in Coconut source)
                            _coconut_match_set_name_vs = _coconut_sentinel  #42 (line in Coconut source)
                            if _coconut_match_temp_26:  #42 (line in Coconut source)
                                if TYPE_CHECKING:  #42 (line in Coconut source)
                                    _coconut_match_temp_30 = _coconut_match_temp_25  #42 (line in Coconut source)
                                else:  #42 (line in Coconut source)
                                    _coconut_match_temp_30 = _coconut_tuple_getitem(_coconut_match_temp_25, _coconut_all_fields)  #42 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_30) >= 1:  #42 (line in Coconut source)
                                    _coconut_match_set_name_vs = _coconut_match_temp_30[0]  #42 (line in Coconut source)
                                    _coconut_match_temp_31 = (_coconut.len(_coconut_match_temp_30) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_25, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_30) <= _coconut.len(_coconut.getattr(_coconut_match_temp_25, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_25, "_coconut_data_defaults", {}) and _coconut_match_temp_30[i] == _coconut.getattr(_coconut_match_temp_25, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_25, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_25, "__match_args__") else _coconut.len(_coconut_match_temp_30) == 1  #42 (line in Coconut source)
                                    if _coconut_match_temp_31:  #42 (line in Coconut source)
                                        _coconut_match_check_1 = True  #42 (line in Coconut source)
                            if _coconut_match_check_1:  #42 (line in Coconut source)
                                if _coconut_match_set_name_vs is not _coconut_sentinel:  #42 (line in Coconut source)
                                    vs = _coconut_match_set_name_vs  #42 (line in Coconut source)

                        if not _coconut_match_check_1:  #42 (line in Coconut source)
                            if not _coconut_match_temp_26:  #42 (line in Coconut source)
                                if TYPE_CHECKING:  #42 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_25, CyclicSCC)  #42 (line in Coconut source)
                                    _coconut_match_temp_27 = _coconut_self_match(CyclicSCC, _coconut_match_temp_25)  #42 (line in Coconut source)
                                else:  #42 (line in Coconut source)
                                    _coconut_match_temp_27 = _coconut_self_match(CyclicSCC, _coconut_match_temp_25)  #42 (line in Coconut source)
                                _coconut_match_check_1 = True  #42 (line in Coconut source)
                            if _coconut_match_check_1:  #42 (line in Coconut source)
                                _coconut_match_check_1 = False  #42 (line in Coconut source)
                                if not _coconut_match_check_1 and not TYPE_CHECKING:  #42 (line in Coconut source)
                                    _coconut_match_set_name_vs = _coconut_sentinel  #42 (line in Coconut source)
                                    if _coconut_match_temp_27:  #42 (line in Coconut source)
                                        _coconut_match_set_name_vs = _coconut_match_temp_25  #42 (line in Coconut source)
                                        _coconut_match_check_1 = True  #42 (line in Coconut source)
                                    if _coconut_match_check_1:  #42 (line in Coconut source)
                                        if _coconut_match_set_name_vs is not _coconut_sentinel:  #42 (line in Coconut source)
                                            vs = _coconut_match_set_name_vs  #42 (line in Coconut source)

                                if not _coconut_match_check_1:  #42 (line in Coconut source)
                                    _coconut_match_set_name_vs = _coconut_sentinel  #42 (line in Coconut source)
                                    if not _coconut_match_temp_27:  #42 (line in Coconut source)
                                        _coconut_match_temp_32 = _coconut.getattr(CyclicSCC, '__match_args__', ())  # type: _coconut.typing.Any  #42 (line in Coconut source)
                                        if _coconut_type(_coconut_match_temp_32) is not _coconut.tuple:  #42 (line in Coconut source)
                                            raise _coconut.TypeError("CyclicSCC.__match_args__ must be a tuple")  #42 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_32) < 1:  #42 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'CyclicSCC' only supports %s)" % (_coconut.len(_coconut_match_temp_32),))  #42 (line in Coconut source)
                                        _coconut_match_temp_33 = _coconut.getattr(_coconut_match_temp_25, _coconut_match_temp_32[0], _coconut_sentinel)  #42 (line in Coconut source)
                                        if _coconut_match_temp_33 is not _coconut_sentinel:  #42 (line in Coconut source)
                                            _coconut_match_set_name_vs = _coconut_match_temp_33  #42 (line in Coconut source)
                                            _coconut_match_check_1 = True  #42 (line in Coconut source)
                                    if _coconut_match_check_1:  #42 (line in Coconut source)
                                        if _coconut_match_set_name_vs is not _coconut_sentinel:  #42 (line in Coconut source)
                                            vs = _coconut_match_set_name_vs  #42 (line in Coconut source)




                    if _coconut_match_check_1:  #42 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #42 (line in Coconut source)
                            func = _coconut_match_set_name_func  #42 (line in Coconut source)

                if _coconut_match_check_1:  #42 (line in Coconut source)

                        return _coconut_tail_call_of(CyclicSCC)([func(v) for v in vs])  #42 (line in Coconut source)


            if _coconut_match_check_1 is False:  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args)  #39 (line in Coconut source)




    if TYPE_CHECKING:  #44 (line in Coconut source)
        def __traverse__(self: SCC[_coconut_typevar_A_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #44 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_2(self: SCC[_coconut_typevar_A_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC):  #44 (line in Coconut source)
                pass  #44 (line in Coconut source)
            elif _coconut.isinstance(self, CyclicSCC):  #44 (line in Coconut source)
                pass  #44 (line in Coconut source)
            else:  #44 (line in Coconut source)
                _coconut.match_must_be_total(self)  #44 (line in Coconut source)

    else:  #44 (line in Coconut source)
        @_coconut_mark_as_match  #44 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #44 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #44 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #44 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #44 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #44 (line in Coconut source)
            if not _coconut_match_check_2:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #46 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #46 (line in Coconut source)
                if TYPE_CHECKING:  #46 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_sentinel  #46 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_sentinel  #46 (line in Coconut source)
                    _coconut_match_temp_36 = False  # type: _coconut.bool  #46 (line in Coconut source)
                    func = _coconut_sentinel  #46 (line in Coconut source)
                    v = _coconut_sentinel  #46 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #46 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #46 (line in Coconut source)
                    _coconut_match_temp_38 = AcyclicSCC  #46 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_37  #46 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_34, _coconut_match_temp_38)):  #46 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut.getattr(_coconut_match_temp_38, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_38)  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_2 = True  #46 (line in Coconut source)
                if _coconut_match_check_2:  #46 (line in Coconut source)
                    _coconut_match_check_2 = False  #46 (line in Coconut source)
                    if not _coconut_match_check_2 and not TYPE_CHECKING:  #46 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_sentinel  #46 (line in Coconut source)
                        if _coconut_match_temp_35:  #46 (line in Coconut source)
                            if TYPE_CHECKING:  #46 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_temp_34  #46 (line in Coconut source)
                            else:  #46 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_tuple_getitem(_coconut_match_temp_34, _coconut_all_fields)  #46 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_39) >= 1:  #46 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_39[0]  #46 (line in Coconut source)
                                _coconut_match_temp_40 = (_coconut.len(_coconut_match_temp_39) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_34, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_39) <= _coconut.len(_coconut.getattr(_coconut_match_temp_34, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_34, "_coconut_data_defaults", {}) and _coconut_match_temp_39[i] == _coconut.getattr(_coconut_match_temp_34, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_34, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_34, "__match_args__") else _coconut.len(_coconut_match_temp_39) == 1  #46 (line in Coconut source)
                                if _coconut_match_temp_40:  #46 (line in Coconut source)
                                    _coconut_match_check_2 = True  #46 (line in Coconut source)
                        if _coconut_match_check_2:  #46 (line in Coconut source)
                            if _coconut_match_set_name_v is not _coconut_sentinel:  #46 (line in Coconut source)
                                v = _coconut_match_set_name_v  #46 (line in Coconut source)

                    if not _coconut_match_check_2:  #46 (line in Coconut source)
                        if not _coconut_match_temp_35:  #46 (line in Coconut source)
                            if TYPE_CHECKING:  #46 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_34, AcyclicSCC)  #46 (line in Coconut source)
                                _coconut_match_temp_36 = _coconut_self_match(AcyclicSCC, _coconut_match_temp_34)  #46 (line in Coconut source)
                            else:  #46 (line in Coconut source)
                                _coconut_match_temp_36 = _coconut_self_match(AcyclicSCC, _coconut_match_temp_34)  #46 (line in Coconut source)
                            _coconut_match_check_2 = True  #46 (line in Coconut source)
                        if _coconut_match_check_2:  #46 (line in Coconut source)
                            _coconut_match_check_2 = False  #46 (line in Coconut source)
                            if not _coconut_match_check_2 and not TYPE_CHECKING:  #46 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #46 (line in Coconut source)
                                if _coconut_match_temp_36:  #46 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_34  #46 (line in Coconut source)
                                    _coconut_match_check_2 = True  #46 (line in Coconut source)
                                if _coconut_match_check_2:  #46 (line in Coconut source)
                                    if _coconut_match_set_name_v is not _coconut_sentinel:  #46 (line in Coconut source)
                                        v = _coconut_match_set_name_v  #46 (line in Coconut source)

                            if not _coconut_match_check_2:  #46 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_sentinel  #46 (line in Coconut source)
                                if not _coconut_match_temp_36:  #46 (line in Coconut source)
                                    _coconut_match_temp_41 = _coconut.getattr(AcyclicSCC, '__match_args__', ())  # type: _coconut.typing.Any  #46 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_41) is not _coconut.tuple:  #46 (line in Coconut source)
                                        raise _coconut.TypeError("AcyclicSCC.__match_args__ must be a tuple")  #46 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_41) < 1:  #46 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'AcyclicSCC' only supports %s)" % (_coconut.len(_coconut_match_temp_41),))  #46 (line in Coconut source)
                                    _coconut_match_temp_42 = _coconut.getattr(_coconut_match_temp_34, _coconut_match_temp_41[0], _coconut_sentinel)  #46 (line in Coconut source)
                                    if _coconut_match_temp_42 is not _coconut_sentinel:  #46 (line in Coconut source)
                                        _coconut_match_set_name_v = _coconut_match_temp_42  #46 (line in Coconut source)
                                        _coconut_match_check_2 = True  #46 (line in Coconut source)
                                if _coconut_match_check_2:  #46 (line in Coconut source)
                                    if _coconut_match_set_name_v is not _coconut_sentinel:  #46 (line in Coconut source)
                                        v = _coconut_match_set_name_v  #46 (line in Coconut source)




                if _coconut_match_check_2:  #46 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #46 (line in Coconut source)
                        func = _coconut_match_set_name_func  #46 (line in Coconut source)

                if _coconut_match_check_2:  #46 (line in Coconut source)

                        return fmap(AcyclicSCC, func(v))  #46 (line in Coconut source)

            if not _coconut_match_check_2:  #47 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs_store))) and (_coconut.isinstance(_coconut_match_args[0], CyclicSCC)):  #47 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #47 (line in Coconut source)
                    if TYPE_CHECKING:  #47 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_sentinel  #47 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_sentinel  #47 (line in Coconut source)
                        _coconut_match_temp_45 = False  # type: _coconut.bool  #47 (line in Coconut source)
                        func = _coconut_sentinel  #47 (line in Coconut source)
                        vs = _coconut_sentinel  #47 (line in Coconut source)
                    if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_args[0]  #47 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #47 (line in Coconut source)
                        _coconut_match_temp_47 = CyclicSCC  #47 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_46  #47 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_43, _coconut_match_temp_47)):  #47 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut.getattr(_coconut_match_temp_47, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_47)  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_2 = True  #47 (line in Coconut source)
                    if _coconut_match_check_2:  #47 (line in Coconut source)
                        _coconut_match_check_2 = False  #47 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #47 (line in Coconut source)
                            _coconut_match_set_name_vs = _coconut_sentinel  #47 (line in Coconut source)
                            if _coconut_match_temp_44:  #47 (line in Coconut source)
                                if TYPE_CHECKING:  #47 (line in Coconut source)
                                    _coconut_match_temp_48 = _coconut_match_temp_43  #47 (line in Coconut source)
                                else:  #47 (line in Coconut source)
                                    _coconut_match_temp_48 = _coconut_tuple_getitem(_coconut_match_temp_43, _coconut_all_fields)  #47 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_48) >= 1:  #47 (line in Coconut source)
                                    _coconut_match_set_name_vs = _coconut_match_temp_48[0]  #47 (line in Coconut source)
                                    _coconut_match_temp_49 = (_coconut.len(_coconut_match_temp_48) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_48) <= _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_43, "_coconut_data_defaults", {}) and _coconut_match_temp_48[i] == _coconut.getattr(_coconut_match_temp_43, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_43, "__match_args__") else _coconut.len(_coconut_match_temp_48) == 1  #47 (line in Coconut source)
                                    if _coconut_match_temp_49:  #47 (line in Coconut source)
                                        _coconut_match_check_2 = True  #47 (line in Coconut source)
                            if _coconut_match_check_2:  #47 (line in Coconut source)
                                if _coconut_match_set_name_vs is not _coconut_sentinel:  #47 (line in Coconut source)
                                    vs = _coconut_match_set_name_vs  #47 (line in Coconut source)

                        if not _coconut_match_check_2:  #47 (line in Coconut source)
                            if not _coconut_match_temp_44:  #47 (line in Coconut source)
                                if TYPE_CHECKING:  #47 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_43, CyclicSCC)  #47 (line in Coconut source)
                                    _coconut_match_temp_45 = _coconut_self_match(CyclicSCC, _coconut_match_temp_43)  #47 (line in Coconut source)
                                else:  #47 (line in Coconut source)
                                    _coconut_match_temp_45 = _coconut_self_match(CyclicSCC, _coconut_match_temp_43)  #47 (line in Coconut source)
                                _coconut_match_check_2 = True  #47 (line in Coconut source)
                            if _coconut_match_check_2:  #47 (line in Coconut source)
                                _coconut_match_check_2 = False  #47 (line in Coconut source)
                                if not _coconut_match_check_2 and not TYPE_CHECKING:  #47 (line in Coconut source)
                                    _coconut_match_set_name_vs = _coconut_sentinel  #47 (line in Coconut source)
                                    if _coconut_match_temp_45:  #47 (line in Coconut source)
                                        _coconut_match_set_name_vs = _coconut_match_temp_43  #47 (line in Coconut source)
                                        _coconut_match_check_2 = True  #47 (line in Coconut source)
                                    if _coconut_match_check_2:  #47 (line in Coconut source)
                                        if _coconut_match_set_name_vs is not _coconut_sentinel:  #47 (line in Coconut source)
                                            vs = _coconut_match_set_name_vs  #47 (line in Coconut source)

                                if not _coconut_match_check_2:  #47 (line in Coconut source)
                                    _coconut_match_set_name_vs = _coconut_sentinel  #47 (line in Coconut source)
                                    if not _coconut_match_temp_45:  #47 (line in Coconut source)
                                        _coconut_match_temp_50 = _coconut.getattr(CyclicSCC, '__match_args__', ())  # type: _coconut.typing.Any  #47 (line in Coconut source)
                                        if _coconut_type(_coconut_match_temp_50) is not _coconut.tuple:  #47 (line in Coconut source)
                                            raise _coconut.TypeError("CyclicSCC.__match_args__ must be a tuple")  #47 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_50) < 1:  #47 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'CyclicSCC' only supports %s)" % (_coconut.len(_coconut_match_temp_50),))  #47 (line in Coconut source)
                                        _coconut_match_temp_51 = _coconut.getattr(_coconut_match_temp_43, _coconut_match_temp_50[0], _coconut_sentinel)  #47 (line in Coconut source)
                                        if _coconut_match_temp_51 is not _coconut_sentinel:  #47 (line in Coconut source)
                                            _coconut_match_set_name_vs = _coconut_match_temp_51  #47 (line in Coconut source)
                                            _coconut_match_check_2 = True  #47 (line in Coconut source)
                                    if _coconut_match_check_2:  #47 (line in Coconut source)
                                        if _coconut_match_set_name_vs is not _coconut_sentinel:  #47 (line in Coconut source)
                                            vs = _coconut_match_set_name_vs  #47 (line in Coconut source)




                    if _coconut_match_check_2:  #47 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #47 (line in Coconut source)
                            func = _coconut_match_set_name_func  #47 (line in Coconut source)

                if _coconut_match_check_2:  #47 (line in Coconut source)

                        return fmap(CyclicSCC, traverse(func, list(vs)))  #47 (line in Coconut source)



            if _coconut_match_check_2 is False:  #44 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__:', _coconut_match_args)  #44 (line in Coconut source)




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
    _coconut_union_SCC.__union_variants__ = (AcyclicSCC, CyclicSCC)  #24 (line in Coconut source)
    _coconut_union_SCC.__union__ = _coconut_union_SCC  #24 (line in Coconut source)
    SCC = _coconut_union_SCC  #24 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #50 (line in Coconut source)

def flattenSCC(scc: SCC[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_A_1]:  #50 (line in Coconut source)
    """
    flattenSCC :: SCC vertex -> [vertex]
    """  #53 (line in Coconut source)
    _coconut_case_match_to_0 = scc  #54 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #55 (line in Coconut source)
        v = _coconut_sentinel  #55 (line in Coconut source)
    _coconut_match_temp_52 = AcyclicSCC  #55 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_52)):  #55 (line in Coconut source)
        _coconut_match_temp_53 = _coconut.getattr(_coconut_match_temp_52, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_52)  #55 (line in Coconut source)
        _coconut_case_match_check_0 = True  #55 (line in Coconut source)
    if _coconut_case_match_check_0:  #55 (line in Coconut source)
        _coconut_case_match_check_0 = False  #55 (line in Coconut source)
        if not _coconut_case_match_check_0:  #55 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #55 (line in Coconut source)
            if _coconut_match_temp_53:  #55 (line in Coconut source)
                if TYPE_CHECKING:  #55 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_0, AcyclicSCC)  #55 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_case_match_to_0  #55 (line in Coconut source)
                else:  #55 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #55 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_54) >= 1:  #55 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_54[0]  #55 (line in Coconut source)
                    _coconut_match_temp_55 = (_coconut.len(_coconut_match_temp_54) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_54) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_54[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_54) == 1  #55 (line in Coconut source)
                    if _coconut_match_temp_55:  #55 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_case_match_check_0:  #55 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #55 (line in Coconut source)
                    v = _coconut_match_set_name_v  #55 (line in Coconut source)

        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #55 (line in Coconut source)
            if not _coconut_match_temp_53:  #55 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_self_match(AcyclicSCC, _coconut_case_match_to_0)  #55 (line in Coconut source)
                _coconut_case_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_case_match_check_0:  #55 (line in Coconut source)
                _coconut_case_match_check_0 = False  #55 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #55 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #55 (line in Coconut source)
                    if _coconut_match_temp_56:  #55 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_case_match_to_0  #55 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #55 (line in Coconut source)
                    if _coconut_case_match_check_0:  #55 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #55 (line in Coconut source)
                            v = _coconut_match_set_name_v  #55 (line in Coconut source)

                if not _coconut_case_match_check_0:  #55 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #55 (line in Coconut source)
                    if not _coconut_match_temp_56:  #55 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut.getattr(AcyclicSCC, '__match_args__', ())  # type: _coconut.typing.Any  #55 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_57) is not _coconut.tuple:  #55 (line in Coconut source)
                            raise _coconut.TypeError("AcyclicSCC.__match_args__ must be a tuple")  #55 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_57) < 1:  #55 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'AcyclicSCC' only supports %s)" % (_coconut.len(_coconut_match_temp_57),))  #55 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_57[0], _coconut_sentinel)  #55 (line in Coconut source)
                        if _coconut_match_temp_58 is not _coconut_sentinel:  #55 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_58  #55 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #55 (line in Coconut source)
                    if _coconut_case_match_check_0:  #55 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #55 (line in Coconut source)
                            v = _coconut_match_set_name_v  #55 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #55 (line in Coconut source)
        return [v,]  #56 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #57 (line in Coconut source)
            vs = _coconut_sentinel  #57 (line in Coconut source)
        _coconut_match_temp_59 = CyclicSCC  #57 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_59)):  #57 (line in Coconut source)
            _coconut_match_temp_60 = _coconut.getattr(_coconut_match_temp_59, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_59)  #57 (line in Coconut source)
            _coconut_case_match_check_0 = True  #57 (line in Coconut source)
        if _coconut_case_match_check_0:  #57 (line in Coconut source)
            _coconut_case_match_check_0 = False  #57 (line in Coconut source)
            if not _coconut_case_match_check_0:  #57 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_sentinel  #57 (line in Coconut source)
                if _coconut_match_temp_60:  #57 (line in Coconut source)
                    if TYPE_CHECKING:  #57 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, CyclicSCC)  #57 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_case_match_to_0  #57 (line in Coconut source)
                    else:  #57 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #57 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_61) >= 1:  #57 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_61[0]  #57 (line in Coconut source)
                        _coconut_match_temp_62 = (_coconut.len(_coconut_match_temp_61) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_61) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_61[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_61) == 1  #57 (line in Coconut source)
                        if _coconut_match_temp_62:  #57 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_case_match_check_0:  #57 (line in Coconut source)
                    if _coconut_match_set_name_vs is not _coconut_sentinel:  #57 (line in Coconut source)
                        vs = _coconut_match_set_name_vs  #57 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #57 (line in Coconut source)
                if not _coconut_match_temp_60:  #57 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_self_match(CyclicSCC, _coconut_case_match_to_0)  #57 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_case_match_check_0:  #57 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #57 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #57 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_sentinel  #57 (line in Coconut source)
                        if _coconut_match_temp_63:  #57 (line in Coconut source)
                            _coconut_match_set_name_vs = _coconut_case_match_to_0  #57 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #57 (line in Coconut source)
                        if _coconut_case_match_check_0:  #57 (line in Coconut source)
                            if _coconut_match_set_name_vs is not _coconut_sentinel:  #57 (line in Coconut source)
                                vs = _coconut_match_set_name_vs  #57 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #57 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_sentinel  #57 (line in Coconut source)
                        if not _coconut_match_temp_63:  #57 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut.getattr(CyclicSCC, '__match_args__', ())  # type: _coconut.typing.Any  #57 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_64) is not _coconut.tuple:  #57 (line in Coconut source)
                                raise _coconut.TypeError("CyclicSCC.__match_args__ must be a tuple")  #57 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_64) < 1:  #57 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'CyclicSCC' only supports %s)" % (_coconut.len(_coconut_match_temp_64),))  #57 (line in Coconut source)
                            _coconut_match_temp_65 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_64[0], _coconut_sentinel)  #57 (line in Coconut source)
                            if _coconut_match_temp_65 is not _coconut_sentinel:  #57 (line in Coconut source)
                                _coconut_match_set_name_vs = _coconut_match_temp_65  #57 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #57 (line in Coconut source)
                        if _coconut_case_match_check_0:  #57 (line in Coconut source)
                            if _coconut_match_set_name_vs is not _coconut_sentinel:  #57 (line in Coconut source)
                                vs = _coconut_match_set_name_vs  #57 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
            return list(vs)  #58 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #54 (line in Coconut source)
        if TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #54 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, AcyclicSCC):  #54 (line in Coconut source)
                _coconut.match_already_handled()  #54 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, CyclicSCC):  #54 (line in Coconut source)
                _coconut.match_already_handled()  #54 (line in Coconut source)
            else:  #54 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #54 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #54 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenSCC)  #50 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #61 (line in Coconut source)

def flattenSCCs(sccs: _coconut.typing.Iterable[SCC[_coconut_typevar_A_2]]) -> T.List[_coconut_typevar_A_2]:  #61 (line in Coconut source)
    """
    flattenSCCs :: [SCC a] -> [a]
    """  #64 (line in Coconut source)
    return [v for scc in sccs for v in flattenSCC(scc)]  #65 (line in Coconut source)


# Building graphs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenSCCs)  #61 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def vertices(g: Array[T.List[int]]) -> T.List[int]:  #71 (line in Coconut source)
    """
    vertices :: Graph -> [Vertex]
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(indices)(g)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #71 (line in Coconut source)


def edges(g: Array[T.List[int]]) -> T.List[Edge]:  #78 (line in Coconut source)
    """
    edges :: Graph -> [Edge]
    """  #81 (line in Coconut source)
    return [(v, w) for v, ws in assocs(g) for w in ws]  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #78 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def buildG(bnds: Bounds, edges_: _coconut.typing.Iterable[Edge]) -> Array[T.List[int]]:  #85 (line in Coconut source)
    """
    buildG :: Bounds -> [Edge] -> Graph
    -- each vertex's successors are listed in the order of the edges
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(accumArray)(lambda ws, w: ws + [w,], [], bnds, edges_)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildG)  #85 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def transposeG(g: Array[T.List[int]]) -> Array[T.List[int]]:  #93 (line in Coconut source)
    """
    transposeG :: Graph -> Graph
    -- the graph with every edge reversed
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(buildG)(bounds(g), [(w, v) for v, w in edges(g)])  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transposeG)  #93 (line in Coconut source)


def outdegree(g: Array[T.List[int]]) -> Array[int]:  #101 (line in Coconut source)
    """
    outdegree :: Graph -> Array Vertex Int
    """  #104 (line in Coconut source)
    return fmap(len, g)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outdegree)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def indegree(g: Array[T.List[int]]) -> Array[int]:  #108 (line in Coconut source)
    """
    indegree :: Graph -> Array Vertex Int
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(outdegree)(transposeG(g))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indegree)  #108 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #115 (line in Coconut source)

def graphFromEdges(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut_typevar_K_0, T.List[_coconut_typevar_K_0]])],) -> (_coconut.typing.Tuple[Array[T.List[int]], _coconut.typing.Callable[[int], (_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut_typevar_K_0, T.List[_coconut_typevar_K_0]])], _coconut.typing.Callable[[_coconut_typevar_K_0], Maybe[int]]]):  #115 (line in Coconut source)
    """
    graphFromEdges :: Ord key => [(node, key, [key])] -> (Graph, Vertex -> (node, key, [key]), key -> Maybe Vertex)
    -- each entry is a node, its key, and the keys of its successors;
    --  vertices are numbered in key order, and successor keys that aren't
    --  in the list are dropped
    """  #123 (line in Coconut source)
    table = (tuple)(sorted(entries, key=(lambda entry: entry[1])))  # type: ignore  #124 (line in Coconut source)
    vertex_of = {key: v for v, (_, key, _) in enumerate(table)}  #125 (line in Coconut source)
    bnds = (0, len(table) - 1)  #126 (line in Coconut source)
    graph = listArray(bnds, [[vertex_of[k] for k in ks if k in vertex_of] for _, _, ks in table])  #127 (line in Coconut source)
    return graph, table.__getitem__, (lambda k: Just(vertex_of[k]) if k in vertex_of else nothing)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphFromEdges)  #115 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #131 (line in Coconut source)
_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #131 (line in Coconut source)

def graphFromEdges_(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_1, _coconut_typevar_K_1, T.List[_coconut_typevar_K_1]])]) -> (_coconut.typing.Tuple[Array[T.List[int]], _coconut.typing.Callable[[int], (_coconut.typing.Tuple[_coconut_typevar_N_1, _coconut_typevar_K_1, T.List[_coconut_typevar_K_1]])]]):  #131 (line in Coconut source)
    """
    graphFromEdges' :: Ord key => [(node, key, [key])] -> (Graph, Vertex -> (node, key, [key]))
    """  #134 (line in Coconut source)
    _coconut_where_g_0, _coconut_where_node_from_vertex_0, _coconut_where___0 = graphFromEdges(entries)  #136 (line in Coconut source)


# Depth-first search:


# dfs is two mutually tail-recursive functions over an explicit stack (so
#  deep graphs don't overflow Python's stack): the path being explored is
#  nested pairs (innermost first) of (vertex, successors still to visit,
#  children so far as nested pairs, newest first) frames, and the finished
#  trees are nested pairs too. Like the ST monad in Haskell's implementation,
#  the visited set is mutable: Python has no persistent set (frozenset
#  updates copy).


    return (_coconut_where_g_0, _coconut_where_node_from_vertex_0)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphFromEdges_)  #131 (line in Coconut source)


def _visit(visited: T.Set[int], v: int) -> T.Set[int]:  #151 (line in Coconut source)
    visited.add(v)  # NOQA (the local visited set)  #152 (line in Coconut source)
    return visited  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_visit)  #151 (line in Coconut source)


def _unpairs(pairs: T.Any) -> T.List[T.Any]:  #156 (line in Coconut source)
    """The items of nested pairs that hold them newest first, oldest first."""  #157 (line in Coconut source)
    return ((list)((reversed)((list)(unfold(lambda p: p or None, pairs)))))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unpairs)  #156 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def _dfs(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], path: T.Any, forest: T.Any) -> T.List[Node[int]]:  #166 (line in Coconut source)
        """Explores the next successor of the innermost vertex on the path, or finishes that vertex."""  #166 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_mark_as_match  #167 (line in Coconut source)
    def _dfs(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
        """Explores the next successor of the innermost vertex on the path, or finishes that vertex."""  #166 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #166 (line in Coconut source)
            if _coconut_match_first_arg is _coconut_sentinel: _coconut_match_first_arg = _coconut_recursive_func_0._coconut_tco_func.__defaults__[0]  # type: ignore  #166 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #166 (line in Coconut source)
        while True:  #166 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #166 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #166 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #166 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #166 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #166 (line in Coconut source)
            if not _coconut_match_check_3:  #172 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #172 (line in Coconut source)
                _coconut_match_temp_66 = False  #172 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_visited = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_roots = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #172 (line in Coconut source)
                if TYPE_CHECKING:  #172 (line in Coconut source)
                    g = _coconut_sentinel  #172 (line in Coconut source)
                    visited = _coconut_sentinel  #172 (line in Coconut source)
                    roots = _coconut_sentinel  #172 (line in Coconut source)
                    forest = _coconut_sentinel  #172 (line in Coconut source)
                if (4 <= _coconut_match_args_len <= 5) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("forest" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #172 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("visited")  #172 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("roots")  #172 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[3]  #172 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("forest")  #172 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_70, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_70, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_70) == 0):  #172 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_67  #172 (line in Coconut source)
                        _coconut_match_set_name_visited = _coconut_match_temp_68  #172 (line in Coconut source)
                        _coconut_match_set_name_roots = _coconut_match_temp_69  #172 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut.isinstance(_coconut_match_temp_70, _coconut.str_like_types)  #172 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_71  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_3 = True  #172 (line in Coconut source)
                if _coconut_match_check_3:  #172 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #172 (line in Coconut source)
                        g = _coconut_match_set_name_g  #172 (line in Coconut source)
                    if _coconut_match_set_name_visited is not _coconut_sentinel:  #172 (line in Coconut source)
                        visited = _coconut_match_set_name_visited  #172 (line in Coconut source)
                    if _coconut_match_set_name_roots is not _coconut_sentinel:  #172 (line in Coconut source)
                        roots = _coconut_match_set_name_roots  #172 (line in Coconut source)
                    if _coconut_match_set_name_forest is not _coconut_sentinel:  #172 (line in Coconut source)
                        forest = _coconut_match_set_name_forest  #172 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_66):  #172 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _dfs:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)

                if _coconut_match_check_3:  #172 (line in Coconut source)

                        root = next((r for r in roots if r not in visited), None)  #173 (line in Coconut source)
                        if root is None:  #174 (line in Coconut source)
                            return _coconut_tail_call_of(_unpairs)(forest)  #174 (line in Coconut source)
                        try:  #174 (line in Coconut source)
                            _coconut_tre_check_0 = _dfs is _coconut_recursive_func_0  #174 (line in Coconut source)
                        except _coconut.NameError:  #174 (line in Coconut source)
                            _coconut_tre_check_0 = False  #174 (line in Coconut source)
                        if _coconut_tre_check_0:  #174 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(g, _visit(visited, root), roots, ((root, iter(index(g, root)), ()), ()), forest)  #174 (line in Coconut source)
                            continue  #174 (line in Coconut source)
                        else:  #174 (line in Coconut source)
                            return _coconut_tail_call_of(_dfs)(g, _visit(visited, root), roots, ((root, iter(index(g, root)), ()), ()), forest)  #174 (line in Coconut source)


            if not _coconut_match_check_3:  #178 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #178 (line in Coconut source)
                _coconut_match_temp_72 = False  #178 (line in Coconut source)
                _coconut_match_temp_73 = False  #178 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_visited = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_roots = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_todo = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #178 (line in Coconut source)
                if TYPE_CHECKING:  #178 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #178 (line in Coconut source)
                    g = _coconut_sentinel  #178 (line in Coconut source)
                    visited = _coconut_sentinel  #178 (line in Coconut source)
                    roots = _coconut_sentinel  #178 (line in Coconut source)
                    path = _coconut_sentinel  #178 (line in Coconut source)
                    v = _coconut_sentinel  #178 (line in Coconut source)
                    todo = _coconut_sentinel  #178 (line in Coconut source)
                    children = _coconut_sentinel  #178 (line in Coconut source)
                    rest = _coconut_sentinel  #178 (line in Coconut source)
                    forest = _coconut_sentinel  #178 (line in Coconut source)
                if (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("visited" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("roots" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("forest" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #178 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("visited")  #178 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("roots")  #178 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #178 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("forest")  #178 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_77, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_77, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_77) == 2):  #178 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_74  #178 (line in Coconut source)
                        _coconut_match_set_name_visited = _coconut_match_temp_75  #178 (line in Coconut source)
                        _coconut_match_set_name_roots = _coconut_match_temp_76  #178 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_77  #178 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut.isinstance(_coconut_match_temp_77, _coconut.str_like_types)  #178 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_temp_77[0]  #178 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_77[1]  #178 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_78  #178 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_79, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_79, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_79) == 3):  #178 (line in Coconut source)
                            _coconut_match_temp_73 = _coconut.isinstance(_coconut_match_temp_79, _coconut.str_like_types)  #178 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_79[0]  #178 (line in Coconut source)
                            _coconut_match_set_name_todo = _coconut_match_temp_79[1]  #178 (line in Coconut source)
                            _coconut_match_set_name_children = _coconut_match_temp_79[2]  #178 (line in Coconut source)
                            if not _coconut_match_kwargs:  #178 (line in Coconut source)
                                _coconut_match_check_3 = True  #178 (line in Coconut source)
                if _coconut_match_check_3:  #178 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #178 (line in Coconut source)
                        g = _coconut_match_set_name_g  #178 (line in Coconut source)
                    if _coconut_match_set_name_visited is not _coconut_sentinel:  #178 (line in Coconut source)
                        visited = _coconut_match_set_name_visited  #178 (line in Coconut source)
                    if _coconut_match_set_name_roots is not _coconut_sentinel:  #178 (line in Coconut source)
                        roots = _coconut_match_set_name_roots  #178 (line in Coconut source)
                    if _coconut_match_set_name_path is not _coconut_sentinel:  #178 (line in Coconut source)
                        path = _coconut_match_set_name_path  #178 (line in Coconut source)
                    if _coconut_match_set_name_v is not _coconut_sentinel:  #178 (line in Coconut source)
                        v = _coconut_match_set_name_v  #178 (line in Coconut source)
                    if _coconut_match_set_name_todo is not _coconut_sentinel:  #178 (line in Coconut source)
                        todo = _coconut_match_set_name_todo  #178 (line in Coconut source)
                    if _coconut_match_set_name_children is not _coconut_sentinel:  #178 (line in Coconut source)
                        children = _coconut_match_set_name_children  #178 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #178 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #178 (line in Coconut source)
                    if _coconut_match_set_name_forest is not _coconut_sentinel:  #178 (line in Coconut source)
                        forest = _coconut_match_set_name_forest  #178 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_72 or _coconut_match_temp_73):  #178 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _dfs:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)

                if _coconut_match_check_3:  #178 (line in Coconut source)

                        w = next((u for u in todo if u not in visited), None)  #179 (line in Coconut source)
                        if w is not None:  #180 (line in Coconut source)
                            try:  #180 (line in Coconut source)
                                _coconut_tre_check_0 = _dfs is _coconut_recursive_func_0  #180 (line in Coconut source)
                            except _coconut.NameError:  #180 (line in Coconut source)
                                _coconut_tre_check_0 = False  #180 (line in Coconut source)
                            if _coconut_tre_check_0:  #180 (line in Coconut source)
                                (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(g, _visit(visited, w), roots, ((w, iter(index(g, w)), ()), path), forest)  #180 (line in Coconut source)
                                continue  #180 (line in Coconut source)
                            else:  #180 (line in Coconut source)
                                return _coconut_tail_call_of(_dfs)(g, _visit(visited, w), roots, ((w, iter(index(g, w)), ()), path), forest)  #180 (line in Coconut source)

                        return _coconut_tail_call_of(_finished)(g, visited, roots, Node(v, _unpairs(children)), rest, forest)  #180 (line in Coconut source)



            if _coconut_match_check_3 is False:  #166 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _dfs:', _coconut_match_args)  #166 (line in Coconut source)
            return None  #166 (line in Coconut source)

    _coconut_recursive_func_0 = _dfs  #166 (line in Coconut source)



if TYPE_CHECKING:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def _finished(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], tree: Node[int], path: T.Any, forest: T.Any) -> T.List[Node[int]]:  #186 (line in Coconut source)
        """Adds a finished tree to its parent's children, or to the forest if it's a root's."""  #186 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #186 (line in Coconut source)
else:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    @_coconut_mark_as_match  #187 (line in Coconut source)
    def _finished(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)
        """Adds a finished tree to its parent's children, or to the forest if it's a root's."""  #186 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #186 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #186 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #186 (line in Coconut source)
        if TYPE_CHECKING:  #186 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #186 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #186 (line in Coconut source)
        if not _coconut_match_check_4:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #191 (line in Coconut source)
            _coconut_match_temp_80 = False  #191 (line in Coconut source)
            _coconut_match_temp_81 = False  #191 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #191 (line in Coconut source)
            _coconut_match_set_name_visited = _coconut_sentinel  #191 (line in Coconut source)
            _coconut_match_set_name_roots = _coconut_sentinel  #191 (line in Coconut source)
            _coconut_match_set_name_tree = _coconut_sentinel  #191 (line in Coconut source)
            _coconut_match_set_name_u = _coconut_sentinel  #191 (line in Coconut source)
            _coconut_match_set_name_todo = _coconut_sentinel  #191 (line in Coconut source)
            _coconut_match_set_name_siblings = _coconut_sentinel  #191 (line in Coconut source)
            _coconut_match_set_name_outer = _coconut_sentinel  #191 (line in Coconut source)
            _coconut_match_set_name_forest = _coconut_sentinel  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                g = _coconut_sentinel  #191 (line in Coconut source)
                visited = _coconut_sentinel  #191 (line in Coconut source)
                roots = _coconut_sentinel  #191 (line in Coconut source)
                tree = _coconut_sentinel  #191 (line in Coconut source)
                u = _coconut_sentinel  #191 (line in Coconut source)
                todo = _coconut_sentinel  #191 (line in Coconut source)
                siblings = _coconut_sentinel  #191 (line in Coconut source)
                outer = _coconut_sentinel  #191 (line in Coconut source)
                forest = _coconut_sentinel  #191 (line in Coconut source)
            if (5 <= _coconut_match_args_len <= 6) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("forest" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #191 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("visited")  #191 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("roots")  #191 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tree")  #191 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[4]  #191 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("forest")  #191 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_86, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_86, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_86) == 2):  #191 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_82  #191 (line in Coconut source)
                    _coconut_match_set_name_visited = _coconut_match_temp_83  #191 (line in Coconut source)
                    _coconut_match_set_name_roots = _coconut_match_temp_84  #191 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_temp_85  #191 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut.isinstance(_coconut_match_temp_86, _coconut.str_like_types)  #191 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_temp_86[0]  #191 (line in Coconut source)
                    _coconut_match_set_name_outer = _coconut_match_temp_86[1]  #191 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_match_temp_87  #191 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_88, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_88, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_88) == 3):  #191 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut.isinstance(_coconut_match_temp_88, _coconut.str_like_types)  #191 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_88[0]  #191 (line in Coconut source)
                        _coconut_match_set_name_todo = _coconut_match_temp_88[1]  #191 (line in Coconut source)
                        _coconut_match_set_name_siblings = _coconut_match_temp_88[2]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_4 = True  #191 (line in Coconut source)
            if _coconut_match_check_4:  #191 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #191 (line in Coconut source)
                    g = _coconut_match_set_name_g  #191 (line in Coconut source)
                if _coconut_match_set_name_visited is not _coconut_sentinel:  #191 (line in Coconut source)
                    visited = _coconut_match_set_name_visited  #191 (line in Coconut source)
                if _coconut_match_set_name_roots is not _coconut_sentinel:  #191 (line in Coconut source)
                    roots = _coconut_match_set_name_roots  #191 (line in Coconut source)
                if _coconut_match_set_name_tree is not _coconut_sentinel:  #191 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #191 (line in Coconut source)
                if _coconut_match_set_name_u is not _coconut_sentinel:  #191 (line in Coconut source)
                    u = _coconut_match_set_name_u  #191 (line in Coconut source)
                if _coconut_match_set_name_todo is not _coconut_sentinel:  #191 (line in Coconut source)
                    todo = _coconut_match_set_name_todo  #191 (line in Coconut source)
                if _coconut_match_set_name_siblings is not _coconut_sentinel:  #191 (line in Coconut source)
                    siblings = _coconut_match_set_name_siblings  #191 (line in Coconut source)
                if _coconut_match_set_name_outer is not _coconut_sentinel:  #191 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #191 (line in Coconut source)
                if _coconut_match_set_name_forest is not _coconut_sentinel:  #191 (line in Coconut source)
                    forest = _coconut_match_set_name_forest  #191 (line in Coconut source)
            if _coconut_match_check_4 and (_coconut_match_temp_80 or _coconut_match_temp_81):  #191 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _finished:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #191 (line in Coconut source)

            if _coconut_match_check_4:  #191 (line in Coconut source)

                    return _coconut_tail_call_of(_dfs)(g, visited, roots, ((u, todo, (tree, siblings)), outer), forest)  #192 (line in Coconut source)

        if not _coconut_match_check_4:  #193 (line in Coconut source)
            if TYPE_CHECKING or ((5 <= _coconut_match_args_len <= 6) and ("g" not in _coconut_match_kwargs_store) and ("visited" not in _coconut_match_kwargs_store) and ("roots" not in _coconut_match_kwargs_store) and ("tree" not in _coconut_match_kwargs_store) and ((_coconut_match_args_len > 5) != ("forest" in _coconut_match_kwargs_store))) and ((_coconut.isinstance(_coconut_match_args[4], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[4], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[4]) == 0):  #193 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #193 (line in Coconut source)
                _coconut_match_temp_89 = False  #193 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #193 (line in Coconut source)
                _coconut_match_set_name_visited = _coconut_sentinel  #193 (line in Coconut source)
                _coconut_match_set_name_roots = _coconut_sentinel  #193 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #193 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #193 (line in Coconut source)
                if TYPE_CHECKING:  #193 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #193 (line in Coconut source)
                    g = _coconut_sentinel  #193 (line in Coconut source)
                    visited = _coconut_sentinel  #193 (line in Coconut source)
                    roots = _coconut_sentinel  #193 (line in Coconut source)
                    tree = _coconut_sentinel  #193 (line in Coconut source)
                    forest = _coconut_sentinel  #193 (line in Coconut source)
                if (5 <= _coconut_match_args_len <= 6) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("forest" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #193 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("visited")  #193 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("roots")  #193 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tree")  #193 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[4]  #193 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("forest")  #193 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_94, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_94, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_94) == 0):  #193 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_90  #193 (line in Coconut source)
                        _coconut_match_set_name_visited = _coconut_match_temp_91  #193 (line in Coconut source)
                        _coconut_match_set_name_roots = _coconut_match_temp_92  #193 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_93  #193 (line in Coconut source)
                        _coconut_match_temp_89 = _coconut.isinstance(_coconut_match_temp_94, _coconut.str_like_types)  #193 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_95  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_4 = True  #193 (line in Coconut source)
                if _coconut_match_check_4:  #193 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #193 (line in Coconut source)
                        g = _coconut_match_set_name_g  #193 (line in Coconut source)
                    if _coconut_match_set_name_visited is not _coconut_sentinel:  #193 (line in Coconut source)
                        visited = _coconut_match_set_name_visited  #193 (line in Coconut source)
                    if _coconut_match_set_name_roots is not _coconut_sentinel:  #193 (line in Coconut source)
                        roots = _coconut_match_set_name_roots  #193 (line in Coconut source)
                    if _coconut_match_set_name_tree is not _coconut_sentinel:  #193 (line in Coconut source)
                        tree = _coconut_match_set_name_tree  #193 (line in Coconut source)
                    if _coconut_match_set_name_forest is not _coconut_sentinel:  #193 (line in Coconut source)
                        forest = _coconut_match_set_name_forest  #193 (line in Coconut source)
                if _coconut_match_check_4 and (_coconut_match_temp_89):  #193 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _finished:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #193 (line in Coconut source)

            if _coconut_match_check_4:  #193 (line in Coconut source)

                    return _coconut_tail_call_of(_dfs)(g, visited, roots, (), (tree, forest))  #193 (line in Coconut source)



        if _coconut_match_check_4 is False:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished:', _coconut_match_args)  #186 (line in Coconut source)




@_coconut_tco  #196 (line in Coconut source)
def dfs(g: Array[T.List[int]], roots: _coconut.typing.Iterable[int]) -> T.List[Node[int]]:  #196 (line in Coconut source)
    """
    dfs :: Graph -> [Vertex] -> [Tree Vertex]
    -- the spanning forest of the vertices reachable from roots, visiting
    --  roots and successors in order
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(_dfs)(g, set(), iter(roots), (), ())  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfs)  #196 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def dff(g: Array[T.List[int]]) -> T.List[Node[int]]:  #205 (line in Coconut source)
    """
    dff :: Graph -> [Tree Vertex]
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(dfs)(g, vertices(g))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dff)  #205 (line in Coconut source)


def postOrd(g: Array[T.List[int]]) -> T.List[int]:  #212 (line in Coconut source)
    """
    postOrd :: Graph -> [Vertex]
    """  #215 (line in Coconut source)
    return [t.rootLabel for tree in dff(g) for t in postorder(tree)]  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postOrd)  #212 (line in Coconut source)


def topSort(g: Array[T.List[int]]) -> T.List[int]:  #219 (line in Coconut source)
    """
    topSort :: Graph -> [Vertex]
    -- every vertex comes before its successors (if the graph is acyclic)
    """  #223 (line in Coconut source)
    return postOrd(g)[::-1]  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topSort)  #219 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def reverseTopSort(g: Array[T.List[int]]) -> T.List[int]:  #227 (line in Coconut source)
    """
    reverseTopSort :: Graph -> [Vertex]
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(postOrd)(g)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseTopSort)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def components(g: Array[T.List[int]]) -> T.List[Node[int]]:  #234 (line in Coconut source)
    """
    components :: Graph -> [Tree Vertex]
    -- the connected components, ignoring edge directions
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(dff)(buildG(bounds(g), edges(g) + [(w, v) for v, w in edges(g)]))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(components)  #234 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def scc(g: Array[T.List[int]]) -> T.List[Node[int]]:  #242 (line in Coconut source)
    """
    scc :: Graph -> [Tree Vertex]
    -- the strongly connected components, in reverse topological order
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(dfs)(g, (reversed)(reverseTopSort(transposeG(g))))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scc)  #242 (line in Coconut source)


def reachable(g: Array[T.List[int]], v: int) -> T.List[int]:  #250 (line in Coconut source)
    """
    reachable :: Graph -> Vertex -> [Vertex]
    """  #253 (line in Coconut source)
    return [x for t in dfs(g, [v,]) for x in flatten(t)]  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachable)  #250 (line in Coconut source)


def path(g: Array[T.List[int]], v: int, w: int) -> bool:  #257 (line in Coconut source)
    """
    path :: Graph -> Vertex -> Vertex -> Bool
    """  #260 (line in Coconut source)
    return w in reachable(g, v)  #261 (line in Coconut source)


# Strongly connected components of keyed nodes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #257 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #267 (line in Coconut source)
_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #267 (line in Coconut source)

def stronglyConnCompR(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]) -> T.List[SCC[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]]:  #267 (line in Coconut source)
    """
    stronglyConnCompR :: Ord key => [(node, key, [key])] -> [SCC (node, key, [key])]
    -- the strongly connected components, in reverse topological order
    --  (each component comes after every component it depends on)
    """  #272 (line in Coconut source)
    items = list(entries)  #273 (line in Coconut source)
    if not items:  #274 (line in Coconut source)
        return []  #275 (line in Coconut source)
    g, node_from_vertex, _ = graphFromEdges(items)  #276 (line in Coconut source)

    @_coconut_tco  #278 (line in Coconut source)
    def decode(t: Node[int]) -> SCC[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]:  #278 (line in Coconut source)
        v = t.rootLabel  #279 (line in Coconut source)
        if t.subForest or v in index(g, v):  #280 (line in Coconut source)
            return _coconut_tail_call_of(CyclicSCC)([node_from_vertex(x) for x in flatten(t)])  #281 (line in Coconut source)
        return _coconut_tail_call_of(AcyclicSCC)(node_from_vertex(v))  #282 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode, None, {"Node": lambda: Node, "int": lambda: int, "SCC": lambda: SCC, "_coconut": lambda: _coconut, "_coconut_typevar_N_2": lambda: _coconut_typevar_N_2, "_coconut_typevar_K_2": lambda: _coconut_typevar_K_2, "T": lambda: T})  #278 (line in Coconut source)


    return [decode(t) for t in scc(g)]  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stronglyConnCompR)  #267 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #287 (line in Coconut source)

def stronglyConnComp(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_3, _coconut_typevar_K_3, T.List[_coconut_typevar_K_3]])]) -> T.List[SCC[_coconut_typevar_N_3]]:  #287 (line in Coconut source)
    """
    stronglyConnComp :: Ord key => [(node, key, [key])] -> [SCC node]
    """  #290 (line in Coconut source)
    return [T.cast(SCC[_coconut_typevar_N_3], fmap(_coconut.operator.itemgetter((0)), c)) for c in stronglyConnCompR(entries)]  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stronglyConnComp)  #287 (line in Coconut source)


__all__ = ["Vertex", "Edge", "Bounds", "Graph", "Table", "SCC", "AcyclicSCC", "CyclicSCC", "flattenSCC", "flattenSCCs", "vertices", "edges", "buildG", "transposeG", "outdegree", "indegree", "graphFromEdges", "graphFromEdges_", "dfs", "dff", "postOrd", "topSort", "reverseTopSort", "components", "scc", "reachable", "path", "stronglyConnCompR", "stronglyConnComp"]  #294 (line in Coconut source)
