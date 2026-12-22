#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe2e5fd2d

# Compiled with Coconut version 3.4.0-post_dev11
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
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.types import Unit  #12 (line in Coconut source)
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
        def __toList__(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]]) -> T.List[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #34 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC) or _coconut.isinstance(self, CyclicSCC):  #34 (line in Coconut source)
                pass  #34 (line in Coconut source)
            else:  #34 (line in Coconut source)
                _coconut.match_must_be_total(self)  #34 (line in Coconut source)

    else:  #34 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'T.List[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #34 (line in Coconut source)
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
                if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], AcyclicSCC)):  #36 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #36 (line in Coconut source)
                    if TYPE_CHECKING:  #36 (line in Coconut source)
                        v = _coconut_sentinel  #36 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #36 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_0, AcyclicSCC):  #36 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, AcyclicSCC, 'AcyclicSCC', 1)  #36 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #36 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_1[0]  #36 (line in Coconut source)
                                if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                    _coconut_match_check_0 = True  #36 (line in Coconut source)
                    if _coconut_match_check_0:  #36 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #36 (line in Coconut source)
                            v = _coconut_match_set_name_v  #36 (line in Coconut source)

                if _coconut_match_check_0:  #36 (line in Coconut source)

                        return [v,]  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], CyclicSCC)):  #37 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
                    _coconut_match_set_name_vs = _coconut_sentinel  #37 (line in Coconut source)
                    if TYPE_CHECKING:  #37 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #37 (line in Coconut source)
                        vs = _coconut_sentinel  #37 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #37 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, CyclicSCC):  #37 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, CyclicSCC, 'CyclicSCC', 1)  #37 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #37 (line in Coconut source)
                                _coconut_match_set_name_vs = _coconut_match_temp_3[0]  #37 (line in Coconut source)
                                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                    _coconut_match_check_0 = True  #37 (line in Coconut source)
                    if _coconut_match_check_0:  #37 (line in Coconut source)
                        if _coconut_match_set_name_vs is not _coconut_sentinel:  #37 (line in Coconut source)
                            vs = _coconut_match_set_name_vs  #37 (line in Coconut source)

                if _coconut_match_check_0:  #37 (line in Coconut source)

                        return list(vs)  #37 (line in Coconut source)


            if _coconut_match_check_0 is False:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__:', _coconut_match_args)  #34 (line in Coconut source)




    if TYPE_CHECKING:  #39 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> SCC[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #39 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC) or _coconut.isinstance(self, CyclicSCC):  #39 (line in Coconut source)
                pass  #39 (line in Coconut source)
            else:  #39 (line in Coconut source)
                _coconut.match_must_be_total(self)  #39 (line in Coconut source)

    else:  #39 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #39 (line in Coconut source)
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
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], AcyclicSCC)):  #41 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #41 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #41 (line in Coconut source)
                    if TYPE_CHECKING:  #41 (line in Coconut source)
                        v = _coconut_sentinel  #41 (line in Coconut source)
                        func = _coconut_sentinel  #41 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #41 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #41 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, AcyclicSCC):  #41 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, AcyclicSCC, 'AcyclicSCC', 1)  #41 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_5  #41 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #41 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_6[0]  #41 (line in Coconut source)
                                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                    _coconut_match_check_1 = True  #41 (line in Coconut source)
                    if _coconut_match_check_1:  #41 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #41 (line in Coconut source)
                            v = _coconut_match_set_name_v  #41 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #41 (line in Coconut source)
                            func = _coconut_match_set_name_func  #41 (line in Coconut source)

                if _coconut_match_check_1:  #41 (line in Coconut source)

                        return AcyclicSCC(func(v))  #41 (line in Coconut source)

            if not _coconut_match_check_1:  #42 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], CyclicSCC)):  #42 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
                    _coconut_match_set_name_vs = _coconut_sentinel  #42 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #42 (line in Coconut source)
                    if TYPE_CHECKING:  #42 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #42 (line in Coconut source)
                        vs = _coconut_sentinel  #42 (line in Coconut source)
                        func = _coconut_sentinel  #42 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[0]  #42 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #42 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, CyclicSCC):  #42 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, CyclicSCC, 'CyclicSCC', 1)  #42 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_8  #42 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #42 (line in Coconut source)
                                _coconut_match_set_name_vs = _coconut_match_temp_9[0]  #42 (line in Coconut source)
                                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                    _coconut_match_check_1 = True  #42 (line in Coconut source)
                    if _coconut_match_check_1:  #42 (line in Coconut source)
                        if _coconut_match_set_name_vs is not _coconut_sentinel:  #42 (line in Coconut source)
                            vs = _coconut_match_set_name_vs  #42 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #42 (line in Coconut source)
                            func = _coconut_match_set_name_func  #42 (line in Coconut source)

                if _coconut_match_check_1:  #42 (line in Coconut source)

                        return CyclicSCC([func(v) for v in vs])  #42 (line in Coconut source)


            if _coconut_match_check_1 is False:  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args)  #39 (line in Coconut source)




    if TYPE_CHECKING:  #44 (line in Coconut source)
        @_coconut_tco  #44 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #44 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_2(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC) or _coconut.isinstance(self, CyclicSCC):  #44 (line in Coconut source)
                pass  #44 (line in Coconut source)
            else:  #44 (line in Coconut source)
                _coconut.match_must_be_total(self)  #44 (line in Coconut source)

    else:  #44 (line in Coconut source)
        @_coconut_tco  #44 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #45 (line in Coconut source)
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
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], AcyclicSCC)):  #46 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #46 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #46 (line in Coconut source)
                    if TYPE_CHECKING:  #46 (line in Coconut source)
                        v = _coconut_sentinel  #46 (line in Coconut source)
                        func = _coconut_sentinel  #46 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[0]  #46 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #46 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, AcyclicSCC):  #46 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, AcyclicSCC, 'AcyclicSCC', 1)  #46 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_11  #46 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #46 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_12[0]  #46 (line in Coconut source)
                                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                    _coconut_match_check_2 = True  #46 (line in Coconut source)
                    if _coconut_match_check_2:  #46 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #46 (line in Coconut source)
                            v = _coconut_match_set_name_v  #46 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #46 (line in Coconut source)
                            func = _coconut_match_set_name_func  #46 (line in Coconut source)

                if _coconut_match_check_2:  #46 (line in Coconut source)

                        return _coconut_tail_call_of(fmap)(AcyclicSCC, func(v))  #46 (line in Coconut source)

            if not _coconut_match_check_2:  #47 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], CyclicSCC)):  #47 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
                    _coconut_match_set_name_vs = _coconut_sentinel  #47 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #47 (line in Coconut source)
                    if TYPE_CHECKING:  #47 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                        vs = _coconut_sentinel  #47 (line in Coconut source)
                        func = _coconut_sentinel  #47 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[0]  #47 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #47 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_13, CyclicSCC):  #47 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, CyclicSCC, 'CyclicSCC', 1)  #47 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_14  #47 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #47 (line in Coconut source)
                                _coconut_match_set_name_vs = _coconut_match_temp_15[0]  #47 (line in Coconut source)
                                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                    _coconut_match_check_2 = True  #47 (line in Coconut source)
                    if _coconut_match_check_2:  #47 (line in Coconut source)
                        if _coconut_match_set_name_vs is not _coconut_sentinel:  #47 (line in Coconut source)
                            vs = _coconut_match_set_name_vs  #47 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #47 (line in Coconut source)
                            func = _coconut_match_set_name_func  #47 (line in Coconut source)

                if _coconut_match_check_2:  #47 (line in Coconut source)

                        return _coconut_tail_call_of(fmap)(CyclicSCC, traverse(func, list(vs)))  #47 (line in Coconut source)



            if _coconut_match_check_2 is False:  #44 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__:', _coconut_match_args)  #44 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #24 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SCC'))(_coconut_union_SCC)  #24 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        vertex: _coconut_typevar_A_0  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vertex,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vertex',))  #30 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        vertices: T.List[_coconut_typevar_A_0]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vertices,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vertices',))  #31 (line in Coconut source)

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
    _coconut_match_set_name_v = _coconut_sentinel  #55 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #55 (line in Coconut source)
        v = _coconut_sentinel  #55 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, AcyclicSCC):  #55 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_case_match_to_0, AcyclicSCC, 'AcyclicSCC', 1)  #55 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #55 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_match_temp_16[0]  #55 (line in Coconut source)
            _coconut_case_match_check_0 = True  #55 (line in Coconut source)
    if _coconut_case_match_check_0:  #55 (line in Coconut source)
        if _coconut_match_set_name_v is not _coconut_sentinel:  #55 (line in Coconut source)
            v = _coconut_match_set_name_v  #55 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #55 (line in Coconut source)
        return [v,]  #56 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #57 (line in Coconut source)
        _coconut_match_set_name_vs = _coconut_sentinel  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #57 (line in Coconut source)
            vs = _coconut_sentinel  #57 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, CyclicSCC):  #57 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_case_match_to_0, CyclicSCC, 'CyclicSCC', 1)  #57 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #57 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_match_temp_17[0]  #57 (line in Coconut source)
                _coconut_case_match_check_0 = True  #57 (line in Coconut source)
        if _coconut_case_match_check_0:  #57 (line in Coconut source)
            if _coconut_match_set_name_vs is not _coconut_sentinel:  #57 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #57 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
            return list(vs)  #58 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #54 (line in Coconut source)
        if TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #54 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, AcyclicSCC) or _coconut.isinstance(_coconut_case_match_to_0, CyclicSCC):  #54 (line in Coconut source)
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


@_coconut_tco  #101 (line in Coconut source)
def outdegree(g: Array[T.List[int]]) -> Array[int]:  #101 (line in Coconut source)
    """
    outdegree :: Graph -> Array Vertex Int
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(len, g)  #105 (line in Coconut source)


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


#: nested pairs, newest first: () or (newest, the rest)
    return (_coconut_where_g_0, _coconut_where_node_from_vertex_0)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphFromEdges_)  #131 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    _Trees: _coconut.typing.TypeAlias = '_coconut.typing.Union[(_coconut.typing.Tuple[Node[int], _Trees]), Unit]'  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    _Trees = _coconut_type_alias('_Trees', '_coconut.typing.Union[(_coconut.typing.Tuple[Node[int], _Trees]), Unit]', _coconut.globals())  #135 (line in Coconut source)

if TYPE_CHECKING:  #153 (line in Coconut source)
    _Path: _coconut.typing.TypeAlias = '_coconut.typing.Union[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, T.Iterator[int], _Trees]), _Path]), Unit]'  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    _Path = _coconut_type_alias('_Path', '_coconut.typing.Union[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, T.Iterator[int], _Trees]), _Path]), Unit]', _coconut.globals())  #153 (line in Coconut source)



def _visit(visited: T.Set[int], v: int) -> T.Set[int]:  #156 (line in Coconut source)
    visited.add(v)  # NOQA (the local visited set)  #157 (line in Coconut source)
    return visited  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_visit)  #156 (line in Coconut source)


def _unpairs(pairs: _Trees) -> T.List[Node[int]]:  #161 (line in Coconut source)
    """The items of nested pairs that hold them newest first, oldest first."""  #162 (line in Coconut source)
    return ((list)((reversed)((list)(unfold(lambda p: p or None, pairs)))))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unpairs)  #161 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _dfs(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], path: _Path, forest: _Trees) -> T.List[Node[int]]:  #171 (line in Coconut source)
        """Explores the next successor of the innermost vertex on the path, or finishes that vertex."""  #171 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #171 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], path: _Path, forest: _Trees) -> None:  #171 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 0:  #171 (line in Coconut source)
            pass  #171 (line in Coconut source)
        elif _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 2:  #171 (line in Coconut source)
            _coconut.match_unhandled(path)  #171 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = path[0]  #171 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #171 (line in Coconut source)
                pass  #171 (line in Coconut source)
            else:  #171 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #171 (line in Coconut source)
        else:  #171 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(path, path if not _coconut.isinstance(path, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #171 (line in Coconut source)

else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('0 g, visited, roots, path, forest', {"g": 'Array[T.List[int]]', "visited": 'T.Set[int]', "roots": 'T.Iterator[int]', "path": '_Path', "forest": '_Trees', "return": 'T.List[Node[int]]'})  #172 (line in Coconut source)
    def _dfs(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """Explores the next successor of the innermost vertex on the path, or finishes that vertex."""  #171 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #171 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #171 (line in Coconut source)
        while True:  #171 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #171 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #171 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #171 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #171 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
            if not _coconut_match_check_3:  #177 (line in Coconut source)
                if TYPE_CHECKING or ((4 <= _coconut_match_args_len <= 5)) and ((_coconut.isinstance(_coconut_match_args[3], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[3]) == 0):  #177 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
                    _coconut_match_temp_18 = False  #177 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #177 (line in Coconut source)
                    _coconut_match_set_name_visited = _coconut_sentinel  #177 (line in Coconut source)
                    _coconut_match_set_name_roots = _coconut_sentinel  #177 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_sentinel  #177 (line in Coconut source)
                    if TYPE_CHECKING:  #177 (line in Coconut source)
                        g = _coconut_sentinel  #177 (line in Coconut source)
                        visited = _coconut_sentinel  #177 (line in Coconut source)
                        roots = _coconut_sentinel  #177 (line in Coconut source)
                        forest = _coconut_sentinel  #177 (line in Coconut source)
                    if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("forest" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_args[0]  #177 (line in Coconut source)
                        _coconut_match_set_name_visited = _coconut_match_args[1]  #177 (line in Coconut source)
                        _coconut_match_set_name_roots = _coconut_match_args[2]  #177 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_args[3]  #177 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("forest")  #177 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_19, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 0):  #177 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)  #177 (line in Coconut source)
                            _coconut_match_set_name_forest = _coconut_match_temp_20  #177 (line in Coconut source)
                            if not _coconut_match_kwargs:  #177 (line in Coconut source)
                                _coconut_match_check_3 = True  #177 (line in Coconut source)
                    if _coconut_match_check_3:  #177 (line in Coconut source)
                        if _coconut_match_set_name_g is not _coconut_sentinel:  #177 (line in Coconut source)
                            g = _coconut_match_set_name_g  #177 (line in Coconut source)
                        if _coconut_match_set_name_visited is not _coconut_sentinel:  #177 (line in Coconut source)
                            visited = _coconut_match_set_name_visited  #177 (line in Coconut source)
                        if _coconut_match_set_name_roots is not _coconut_sentinel:  #177 (line in Coconut source)
                            roots = _coconut_match_set_name_roots  #177 (line in Coconut source)
                        if _coconut_match_set_name_forest is not _coconut_sentinel:  #177 (line in Coconut source)
                            forest = _coconut_match_set_name_forest  #177 (line in Coconut source)
                    if _coconut_match_check_3 and (_coconut_match_temp_18):  #177 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _dfs:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)

                if _coconut_match_check_3:  #177 (line in Coconut source)

                        root = next((r for r in roots if r not in visited), None)  #178 (line in Coconut source)
                        if root is None:  #179 (line in Coconut source)
                            return _coconut_tail_call_of(_unpairs)(forest)  #179 (line in Coconut source)
                        try:  #179 (line in Coconut source)
                            _coconut_tre_check_0 = _dfs is _coconut_recursive_func_0  #179 (line in Coconut source)
                        except _coconut.NameError:  #179 (line in Coconut source)
                            _coconut_tre_check_0 = False  #179 (line in Coconut source)
                        if _coconut_tre_check_0:  #179 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(g, _visit(visited, root), roots, ((root, iter(index(g, root)), ()), ()), forest)  #179 (line in Coconut source)
                            continue  #179 (line in Coconut source)
                        else:  #179 (line in Coconut source)
                            return _coconut_tail_call_of(_dfs)(g, _visit(visited, root), roots, ((root, iter(index(g, root)), ()), ()), forest)  #179 (line in Coconut source)


            if not _coconut_match_check_3:  #183 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
                _coconut_match_temp_21 = False  #183 (line in Coconut source)
                _coconut_match_temp_22 = False  #183 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_visited = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_roots = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_todo = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #183 (line in Coconut source)
                if TYPE_CHECKING:  #183 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #183 (line in Coconut source)
                    g = _coconut_sentinel  #183 (line in Coconut source)
                    visited = _coconut_sentinel  #183 (line in Coconut source)
                    roots = _coconut_sentinel  #183 (line in Coconut source)
                    path = _coconut_sentinel  #183 (line in Coconut source)
                    v = _coconut_sentinel  #183 (line in Coconut source)
                    todo = _coconut_sentinel  #183 (line in Coconut source)
                    children = _coconut_sentinel  #183 (line in Coconut source)
                    rest = _coconut_sentinel  #183 (line in Coconut source)
                    forest = _coconut_sentinel  #183 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("visited" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("roots" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("forest" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #183 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("visited")  #183 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("roots")  #183 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #183 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("forest")  #183 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_26, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2):  #183 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_23  #183 (line in Coconut source)
                        _coconut_match_set_name_visited = _coconut_match_temp_24  #183 (line in Coconut source)
                        _coconut_match_set_name_roots = _coconut_match_temp_25  #183 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_26  #183 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)  #183 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_26[0]  #183 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_26[1]  #183 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_27  #183 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_28, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 3):  #183 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)  #183 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_28[0]  #183 (line in Coconut source)
                            _coconut_match_set_name_todo = _coconut_match_temp_28[1]  #183 (line in Coconut source)
                            _coconut_match_set_name_children = _coconut_match_temp_28[2]  #183 (line in Coconut source)
                            if not _coconut_match_kwargs:  #183 (line in Coconut source)
                                _coconut_match_check_3 = True  #183 (line in Coconut source)
                if _coconut_match_check_3:  #183 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #183 (line in Coconut source)
                        g = _coconut_match_set_name_g  #183 (line in Coconut source)
                    if _coconut_match_set_name_visited is not _coconut_sentinel:  #183 (line in Coconut source)
                        visited = _coconut_match_set_name_visited  #183 (line in Coconut source)
                    if _coconut_match_set_name_roots is not _coconut_sentinel:  #183 (line in Coconut source)
                        roots = _coconut_match_set_name_roots  #183 (line in Coconut source)
                    if _coconut_match_set_name_path is not _coconut_sentinel:  #183 (line in Coconut source)
                        path = _coconut_match_set_name_path  #183 (line in Coconut source)
                    if _coconut_match_set_name_v is not _coconut_sentinel:  #183 (line in Coconut source)
                        v = _coconut_match_set_name_v  #183 (line in Coconut source)
                    if _coconut_match_set_name_todo is not _coconut_sentinel:  #183 (line in Coconut source)
                        todo = _coconut_match_set_name_todo  #183 (line in Coconut source)
                    if _coconut_match_set_name_children is not _coconut_sentinel:  #183 (line in Coconut source)
                        children = _coconut_match_set_name_children  #183 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #183 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #183 (line in Coconut source)
                    if _coconut_match_set_name_forest is not _coconut_sentinel:  #183 (line in Coconut source)
                        forest = _coconut_match_set_name_forest  #183 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_21 or _coconut_match_temp_22):  #183 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _dfs:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #183 (line in Coconut source)

                if _coconut_match_check_3:  #183 (line in Coconut source)

                        w = next((u for u in todo if u not in visited), None)  #184 (line in Coconut source)
                        if w is not None:  #185 (line in Coconut source)
                            try:  #185 (line in Coconut source)
                                _coconut_tre_check_0 = _dfs is _coconut_recursive_func_0  #185 (line in Coconut source)
                            except _coconut.NameError:  #185 (line in Coconut source)
                                _coconut_tre_check_0 = False  #185 (line in Coconut source)
                            if _coconut_tre_check_0:  #185 (line in Coconut source)
                                (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(g, _visit(visited, w), roots, ((w, iter(index(g, w)), ()), path), forest)  #185 (line in Coconut source)
                                continue  #185 (line in Coconut source)
                            else:  #185 (line in Coconut source)
                                return _coconut_tail_call_of(_dfs)(g, _visit(visited, w), roots, ((w, iter(index(g, w)), ()), path), forest)  #185 (line in Coconut source)

                        return _coconut_tail_call_of(_finished)(g, visited, roots, Node(v, _unpairs(children)), rest, forest)  #185 (line in Coconut source)



            if _coconut_match_check_3 is False:  #171 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _dfs:', _coconut_match_args)  #171 (line in Coconut source)
            return None  #171 (line in Coconut source)

    _coconut_recursive_func_0 = _dfs  #171 (line in Coconut source)



if TYPE_CHECKING:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def _finished(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], tree: Node[int], path: _Path, forest: _Trees) -> T.List[Node[int]]:  #191 (line in Coconut source)
        """Adds a finished tree to its parent's children, or to the forest if it's a root's."""  #191 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #191 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], tree: Node[int], path: _Path, forest: _Trees) -> None:  #191 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 0:  #191 (line in Coconut source)
            pass  #191 (line in Coconut source)
        elif _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 2:  #191 (line in Coconut source)
            _coconut.match_unhandled(path)  #191 (line in Coconut source)
            _coconut_exhaustiveness_field_1 = path[0]  #191 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3:  #191 (line in Coconut source)
                pass  #191 (line in Coconut source)
            else:  #191 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #191 (line in Coconut source)
        else:  #191 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(path, path if not _coconut.isinstance(path, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #191 (line in Coconut source)

else:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    @_coconut_match_params('5 g, visited, roots, tree, path, forest', {"g": 'Array[T.List[int]]', "visited": 'T.Set[int]', "roots": 'T.Iterator[int]', "tree": 'Node[int]', "path": '_Path', "forest": '_Trees', "return": 'T.List[Node[int]]'})  #192 (line in Coconut source)
    def _finished(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)
        """Adds a finished tree to its parent's children, or to the forest if it's a root's."""  #191 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #191 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #191 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #191 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #191 (line in Coconut source)
        if not _coconut_match_check_4:  #196 (line in Coconut source)
            if TYPE_CHECKING or ((5 <= _coconut_match_args_len <= 6)) and ((_coconut.isinstance(_coconut_match_args[4], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[4], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[4]) == 2):  #196 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
                _coconut_match_temp_29 = False  #196 (line in Coconut source)
                _coconut_match_temp_30 = False  #196 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_visited = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_roots = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_todo = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_siblings = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #196 (line in Coconut source)
                if TYPE_CHECKING:  #196 (line in Coconut source)
                    g = _coconut_sentinel  #196 (line in Coconut source)
                    visited = _coconut_sentinel  #196 (line in Coconut source)
                    roots = _coconut_sentinel  #196 (line in Coconut source)
                    tree = _coconut_sentinel  #196 (line in Coconut source)
                    u = _coconut_sentinel  #196 (line in Coconut source)
                    todo = _coconut_sentinel  #196 (line in Coconut source)
                    siblings = _coconut_sentinel  #196 (line in Coconut source)
                    outer = _coconut_sentinel  #196 (line in Coconut source)
                    forest = _coconut_sentinel  #196 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("forest" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #196 (line in Coconut source)
                    _coconut_match_set_name_visited = _coconut_match_args[1]  #196 (line in Coconut source)
                    _coconut_match_set_name_roots = _coconut_match_args[2]  #196 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_args[3]  #196 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[4]  #196 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("forest")  #196 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_31, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #196 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)  #196 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_31[0]  #196 (line in Coconut source)
                        _coconut_match_set_name_outer = _coconut_match_temp_31[1]  #196 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_32  #196 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_33, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 3):  #196 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)  #196 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_33[0]  #196 (line in Coconut source)
                            _coconut_match_set_name_todo = _coconut_match_temp_33[1]  #196 (line in Coconut source)
                            _coconut_match_set_name_siblings = _coconut_match_temp_33[2]  #196 (line in Coconut source)
                            if not _coconut_match_kwargs:  #196 (line in Coconut source)
                                _coconut_match_check_4 = True  #196 (line in Coconut source)
                if _coconut_match_check_4:  #196 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #196 (line in Coconut source)
                        g = _coconut_match_set_name_g  #196 (line in Coconut source)
                    if _coconut_match_set_name_visited is not _coconut_sentinel:  #196 (line in Coconut source)
                        visited = _coconut_match_set_name_visited  #196 (line in Coconut source)
                    if _coconut_match_set_name_roots is not _coconut_sentinel:  #196 (line in Coconut source)
                        roots = _coconut_match_set_name_roots  #196 (line in Coconut source)
                    if _coconut_match_set_name_tree is not _coconut_sentinel:  #196 (line in Coconut source)
                        tree = _coconut_match_set_name_tree  #196 (line in Coconut source)
                    if _coconut_match_set_name_u is not _coconut_sentinel:  #196 (line in Coconut source)
                        u = _coconut_match_set_name_u  #196 (line in Coconut source)
                    if _coconut_match_set_name_todo is not _coconut_sentinel:  #196 (line in Coconut source)
                        todo = _coconut_match_set_name_todo  #196 (line in Coconut source)
                    if _coconut_match_set_name_siblings is not _coconut_sentinel:  #196 (line in Coconut source)
                        siblings = _coconut_match_set_name_siblings  #196 (line in Coconut source)
                    if _coconut_match_set_name_outer is not _coconut_sentinel:  #196 (line in Coconut source)
                        outer = _coconut_match_set_name_outer  #196 (line in Coconut source)
                    if _coconut_match_set_name_forest is not _coconut_sentinel:  #196 (line in Coconut source)
                        forest = _coconut_match_set_name_forest  #196 (line in Coconut source)
                if _coconut_match_check_4 and (_coconut_match_temp_29 or _coconut_match_temp_30):  #196 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _finished:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #196 (line in Coconut source)

            if _coconut_match_check_4:  #196 (line in Coconut source)

                    return _coconut_tail_call_of(_dfs)(g, visited, roots, ((u, todo, (tree, siblings)), outer), forest)  #197 (line in Coconut source)

        if not _coconut_match_check_4:  #198 (line in Coconut source)
            if TYPE_CHECKING or ((5 <= _coconut_match_args_len <= 6)) and ((_coconut.isinstance(_coconut_match_args[4], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[4], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[4]) == 0):  #198 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
                _coconut_match_temp_34 = False  #198 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_visited = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_roots = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #198 (line in Coconut source)
                if TYPE_CHECKING:  #198 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #198 (line in Coconut source)
                    g = _coconut_sentinel  #198 (line in Coconut source)
                    visited = _coconut_sentinel  #198 (line in Coconut source)
                    roots = _coconut_sentinel  #198 (line in Coconut source)
                    tree = _coconut_sentinel  #198 (line in Coconut source)
                    forest = _coconut_sentinel  #198 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("forest" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #198 (line in Coconut source)
                    _coconut_match_set_name_visited = _coconut_match_args[1]  #198 (line in Coconut source)
                    _coconut_match_set_name_roots = _coconut_match_args[2]  #198 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_args[3]  #198 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[4]  #198 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("forest")  #198 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_35, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 0):  #198 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)  #198 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_36  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_4 = True  #198 (line in Coconut source)
                if _coconut_match_check_4:  #198 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #198 (line in Coconut source)
                        g = _coconut_match_set_name_g  #198 (line in Coconut source)
                    if _coconut_match_set_name_visited is not _coconut_sentinel:  #198 (line in Coconut source)
                        visited = _coconut_match_set_name_visited  #198 (line in Coconut source)
                    if _coconut_match_set_name_roots is not _coconut_sentinel:  #198 (line in Coconut source)
                        roots = _coconut_match_set_name_roots  #198 (line in Coconut source)
                    if _coconut_match_set_name_tree is not _coconut_sentinel:  #198 (line in Coconut source)
                        tree = _coconut_match_set_name_tree  #198 (line in Coconut source)
                    if _coconut_match_set_name_forest is not _coconut_sentinel:  #198 (line in Coconut source)
                        forest = _coconut_match_set_name_forest  #198 (line in Coconut source)
                if _coconut_match_check_4 and (_coconut_match_temp_34):  #198 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _finished:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)

            if _coconut_match_check_4:  #198 (line in Coconut source)

                    return _coconut_tail_call_of(_dfs)(g, visited, roots, (), (tree, forest))  #198 (line in Coconut source)



        if _coconut_match_check_4 is False:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished:', _coconut_match_args)  #191 (line in Coconut source)




@_coconut_tco  #201 (line in Coconut source)
def dfs(g: Array[T.List[int]], roots: _coconut.typing.Iterable[int]) -> T.List[Node[int]]:  #201 (line in Coconut source)
    """
    dfs :: Graph -> [Vertex] -> [Tree Vertex]
    -- the spanning forest of the vertices reachable from roots, visiting
    --  roots and successors in order
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(_dfs)(g, set(), iter(roots), (), ())  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfs)  #201 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def dff(g: Array[T.List[int]]) -> T.List[Node[int]]:  #210 (line in Coconut source)
    """
    dff :: Graph -> [Tree Vertex]
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(dfs)(g, vertices(g))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dff)  #210 (line in Coconut source)


def postOrd(g: Array[T.List[int]]) -> T.List[int]:  #217 (line in Coconut source)
    """
    postOrd :: Graph -> [Vertex]
    """  #220 (line in Coconut source)
    return [t.rootLabel for tree in dff(g) for t in postorder(tree)]  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postOrd)  #217 (line in Coconut source)


def topSort(g: Array[T.List[int]]) -> T.List[int]:  #224 (line in Coconut source)
    """
    topSort :: Graph -> [Vertex]
    -- every vertex comes before its successors (if the graph is acyclic)
    """  #228 (line in Coconut source)
    return postOrd(g)[::-1]  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topSort)  #224 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def reverseTopSort(g: Array[T.List[int]]) -> T.List[int]:  #232 (line in Coconut source)
    """
    reverseTopSort :: Graph -> [Vertex]
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(postOrd)(g)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseTopSort)  #232 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def components(g: Array[T.List[int]]) -> T.List[Node[int]]:  #239 (line in Coconut source)
    """
    components :: Graph -> [Tree Vertex]
    -- the connected components, ignoring edge directions
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(dff)(buildG(bounds(g), edges(g) + [(w, v) for v, w in edges(g)]))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(components)  #239 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def scc(g: Array[T.List[int]]) -> T.List[Node[int]]:  #247 (line in Coconut source)
    """
    scc :: Graph -> [Tree Vertex]
    -- the strongly connected components, in reverse topological order
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(dfs)(g, (reversed)(reverseTopSort(transposeG(g))))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scc)  #247 (line in Coconut source)


def reachable(g: Array[T.List[int]], v: int) -> T.List[int]:  #255 (line in Coconut source)
    """
    reachable :: Graph -> Vertex -> [Vertex]
    """  #258 (line in Coconut source)
    return [x for t in dfs(g, [v,]) for x in flatten(t)]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachable)  #255 (line in Coconut source)


def path(g: Array[T.List[int]], v: int, w: int) -> bool:  #262 (line in Coconut source)
    """
    path :: Graph -> Vertex -> Vertex -> Bool
    """  #265 (line in Coconut source)
    return w in reachable(g, v)  #266 (line in Coconut source)


# Strongly connected components of keyed nodes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #262 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #272 (line in Coconut source)
_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #272 (line in Coconut source)

def stronglyConnCompR(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]) -> T.List[SCC[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]]:  #272 (line in Coconut source)
    """
    stronglyConnCompR :: Ord key => [(node, key, [key])] -> [SCC (node, key, [key])]
    -- the strongly connected components, in reverse topological order
    --  (each component comes after every component it depends on)
    """  #277 (line in Coconut source)
    items = list(entries)  #278 (line in Coconut source)
    if not items:  #279 (line in Coconut source)
        return []  #280 (line in Coconut source)
    g, node_from_vertex, _ = graphFromEdges(items)  #281 (line in Coconut source)

    def decode(t: Node[int]) -> SCC[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]:  #283 (line in Coconut source)
        v = t.rootLabel  #284 (line in Coconut source)
        if t.subForest or v in index(g, v):  #285 (line in Coconut source)
            return CyclicSCC([node_from_vertex(x) for x in flatten(t)])  #286 (line in Coconut source)
        return AcyclicSCC(node_from_vertex(v))  #287 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode, None, {"Node": lambda: Node, "int": lambda: int, "SCC": lambda: SCC, "_coconut": lambda: _coconut, "_coconut_typevar_N_2": lambda: _coconut_typevar_N_2, "_coconut_typevar_K_2": lambda: _coconut_typevar_K_2, "T": lambda: T})  #283 (line in Coconut source)


    return [decode(t) for t in scc(g)]  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stronglyConnCompR)  #272 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #292 (line in Coconut source)
_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #292 (line in Coconut source)

def stronglyConnComp(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_3, _coconut_typevar_K_3, T.List[_coconut_typevar_K_3]])]) -> T.List[SCC[_coconut_typevar_N_3]]:  #292 (line in Coconut source)
    """
    stronglyConnComp :: Ord key => [(node, key, [key])] -> [SCC node]
    """  #295 (line in Coconut source)
    return [T.cast(SCC[_coconut_typevar_N_3], fmap(_coconut.operator.itemgetter((0)), c)) for c in stronglyConnCompR(entries)]  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stronglyConnComp)  #292 (line in Coconut source)


__all__ = ["Vertex", "Edge", "Bounds", "Graph", "Table", "SCC", "AcyclicSCC", "CyclicSCC", "flattenSCC", "flattenSCCs", "vertices", "edges", "buildG", "transposeG", "outdegree", "indegree", "graphFromEdges", "graphFromEdges_", "dfs", "dff", "postOrd", "topSort", "reverseTopSort", "components", "scc", "reachable", "path", "stronglyConnCompR", "stronglyConnComp"]  #299 (line in Coconut source)
