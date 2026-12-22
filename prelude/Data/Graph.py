#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3a117146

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
from prelude.Data.List.NonEmpty import NonEmpty  #14 (line in Coconut source)
from prelude.Data.Tree import Node  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Data.Tree import Tree  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Data.Tree import Forest  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Data.Tree import rootLabel  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Data.Tree import subForest  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Data.Tree import foldTree  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Data.Tree import flatten  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Data.Tree import preorder  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Data.Tree import postorder  # NOQA (re-exported)  #15 (line in Coconut source)


Vertex = int  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    Edge: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[int, int])'  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    Edge = _coconut_type_alias('Edge', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #19 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    Bounds: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[int, int])'  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    Bounds = _coconut_type_alias('Bounds', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #20 (line in Coconut source)

Graph = Array  #21 (line in Coconut source)
Table = Array  #22 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #40 (line in Coconut source)
class _coconut_union_SCC(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    data SCC vertex = AcyclicSCC vertex | CyclicSCC [vertex]
    -- a strongly connected component: a vertex with no edge to itself, or
    --  a list of mutually reachable vertices
    """  #30 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SCC[_coconut.typing.Any]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SCC[_coconut.typing.Any]]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('AcyclicSCC', 'CyclicSCC')  #25 (line in Coconut source)

    if TYPE_CHECKING:  #35 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]]) -> T.List[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #35 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #35 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #35 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC) or _coconut.isinstance(self, CyclicSCC):  #35 (line in Coconut source)
                pass  #35 (line in Coconut source)
            else:  #35 (line in Coconut source)
                _coconut.match_must_be_total(self)  #35 (line in Coconut source)

    else:  #35 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'T.List[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #35 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #35 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #35 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #35 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #35 (line in Coconut source)
            if not _coconut_match_check_0:  #37 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], AcyclicSCC)):  #37 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #37 (line in Coconut source)
                    if TYPE_CHECKING:  #37 (line in Coconut source)
                        v = _coconut_sentinel  #37 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #37 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_0, AcyclicSCC):  #37 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, AcyclicSCC, 'AcyclicSCC', 1)  #37 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #37 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_1[0]  #37 (line in Coconut source)
                                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                    _coconut_match_check_0 = True  #37 (line in Coconut source)
                    if _coconut_match_check_0:  #37 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #37 (line in Coconut source)
                            v = _coconut_match_set_name_v  #37 (line in Coconut source)

                if _coconut_match_check_0:  #37 (line in Coconut source)

                        return [v,]  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], CyclicSCC)):  #38 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
                    _coconut_match_set_name_vs = _coconut_sentinel  #38 (line in Coconut source)
                    if TYPE_CHECKING:  #38 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
                        vs = _coconut_sentinel  #38 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #38 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, CyclicSCC):  #38 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, CyclicSCC, 'CyclicSCC', 1)  #38 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #38 (line in Coconut source)
                                _coconut_match_set_name_vs = _coconut_match_temp_3[0]  #38 (line in Coconut source)
                                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                    _coconut_match_check_0 = True  #38 (line in Coconut source)
                    if _coconut_match_check_0:  #38 (line in Coconut source)
                        if _coconut_match_set_name_vs is not _coconut_sentinel:  #38 (line in Coconut source)
                            vs = _coconut_match_set_name_vs  #38 (line in Coconut source)

                if _coconut_match_check_0:  #38 (line in Coconut source)

                        return list(vs)  #38 (line in Coconut source)


            if _coconut_match_check_0 is False:  #35 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__:', _coconut_match_args)  #35 (line in Coconut source)




    if TYPE_CHECKING:  #40 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> SCC[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #40 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #40 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #40 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC) or _coconut.isinstance(self, CyclicSCC):  #40 (line in Coconut source)
                pass  #40 (line in Coconut source)
            else:  #40 (line in Coconut source)
                _coconut.match_must_be_total(self)  #40 (line in Coconut source)

    else:  #40 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #40 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #40 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #40 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #40 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #40 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #40 (line in Coconut source)
            if not _coconut_match_check_1:  #42 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], AcyclicSCC)):  #42 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #42 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #42 (line in Coconut source)
                    if TYPE_CHECKING:  #42 (line in Coconut source)
                        v = _coconut_sentinel  #42 (line in Coconut source)
                        func = _coconut_sentinel  #42 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #42 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #42 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, AcyclicSCC):  #42 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, AcyclicSCC, 'AcyclicSCC', 1)  #42 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_5  #42 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #42 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_6[0]  #42 (line in Coconut source)
                                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                    _coconut_match_check_1 = True  #42 (line in Coconut source)
                    if _coconut_match_check_1:  #42 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #42 (line in Coconut source)
                            v = _coconut_match_set_name_v  #42 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #42 (line in Coconut source)
                            func = _coconut_match_set_name_func  #42 (line in Coconut source)

                if _coconut_match_check_1:  #42 (line in Coconut source)

                        return AcyclicSCC(func(v))  #42 (line in Coconut source)

            if not _coconut_match_check_1:  #43 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], CyclicSCC)):  #43 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
                    _coconut_match_set_name_vs = _coconut_sentinel  #43 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #43 (line in Coconut source)
                    if TYPE_CHECKING:  #43 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #43 (line in Coconut source)
                        vs = _coconut_sentinel  #43 (line in Coconut source)
                        func = _coconut_sentinel  #43 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[0]  #43 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #43 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, CyclicSCC):  #43 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, CyclicSCC, 'CyclicSCC', 1)  #43 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_8  #43 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #43 (line in Coconut source)
                                _coconut_match_set_name_vs = _coconut_match_temp_9[0]  #43 (line in Coconut source)
                                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                    _coconut_match_check_1 = True  #43 (line in Coconut source)
                    if _coconut_match_check_1:  #43 (line in Coconut source)
                        if _coconut_match_set_name_vs is not _coconut_sentinel:  #43 (line in Coconut source)
                            vs = _coconut_match_set_name_vs  #43 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #43 (line in Coconut source)
                            func = _coconut_match_set_name_func  #43 (line in Coconut source)

                if _coconut_match_check_1:  #43 (line in Coconut source)

                        return CyclicSCC([func(v) for v in vs])  #43 (line in Coconut source)


            if _coconut_match_check_1 is False:  #40 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args)  #40 (line in Coconut source)




    if TYPE_CHECKING:  #45 (line in Coconut source)
        @_coconut_tco  #45 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #45 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_2(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC) or _coconut.isinstance(self, CyclicSCC):  #45 (line in Coconut source)
                pass  #45 (line in Coconut source)
            else:  #45 (line in Coconut source)
                _coconut.match_must_be_total(self)  #45 (line in Coconut source)

    else:  #45 (line in Coconut source)
        @_coconut_tco  #45 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #46 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #45 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #45 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #45 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #45 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #45 (line in Coconut source)
            if not _coconut_match_check_2:  #47 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], AcyclicSCC)):  #47 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #47 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #47 (line in Coconut source)
                    if TYPE_CHECKING:  #47 (line in Coconut source)
                        v = _coconut_sentinel  #47 (line in Coconut source)
                        func = _coconut_sentinel  #47 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[0]  #47 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #47 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, AcyclicSCC):  #47 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, AcyclicSCC, 'AcyclicSCC', 1)  #47 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_11  #47 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #47 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_12[0]  #47 (line in Coconut source)
                                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                    _coconut_match_check_2 = True  #47 (line in Coconut source)
                    if _coconut_match_check_2:  #47 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #47 (line in Coconut source)
                            v = _coconut_match_set_name_v  #47 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #47 (line in Coconut source)
                            func = _coconut_match_set_name_func  #47 (line in Coconut source)

                if _coconut_match_check_2:  #47 (line in Coconut source)

                        return _coconut_tail_call_of(fmap)(AcyclicSCC, func(v))  #47 (line in Coconut source)

            if not _coconut_match_check_2:  #48 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], CyclicSCC)):  #48 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
                    _coconut_match_set_name_vs = _coconut_sentinel  #48 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #48 (line in Coconut source)
                    if TYPE_CHECKING:  #48 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                        vs = _coconut_sentinel  #48 (line in Coconut source)
                        func = _coconut_sentinel  #48 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[0]  #48 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #48 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_13, CyclicSCC):  #48 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, CyclicSCC, 'CyclicSCC', 1)  #48 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_14  #48 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #48 (line in Coconut source)
                                _coconut_match_set_name_vs = _coconut_match_temp_15[0]  #48 (line in Coconut source)
                                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                    _coconut_match_check_2 = True  #48 (line in Coconut source)
                    if _coconut_match_check_2:  #48 (line in Coconut source)
                        if _coconut_match_set_name_vs is not _coconut_sentinel:  #48 (line in Coconut source)
                            vs = _coconut_match_set_name_vs  #48 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #48 (line in Coconut source)
                            func = _coconut_match_set_name_func  #48 (line in Coconut source)

                if _coconut_match_check_2:  #48 (line in Coconut source)

                        return _coconut_tail_call_of(fmap)(CyclicSCC, traverse(func, list(vs)))  #48 (line in Coconut source)



            if _coconut_match_check_2 is False:  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__:', _coconut_match_args)  #45 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SCC'))(_coconut_union_SCC)  #25 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_AcyclicSCC(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ('vertex',)  #31 (line in Coconut source)
        def __new__(cls, vertex: '_coconut_typevar_A_0'):  #31 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def vertex(self) -> '_coconut_typevar_A_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_AcyclicSCC(_coconut.typing.NamedTuple("AcyclicSCC", [("vertex", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class AcyclicSCC(_coconut_union_SCC[_coconut_typevar_A_0], _coconut_data_fields_AcyclicSCC[_coconut_typevar_A_0], _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('vertex',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        vertex: _coconut_typevar_A_0  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vertex,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vertex',))  #31 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields_CyclicSCC(_coconut.typing.Tuple['T.List[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __match_args__ = ('vertices',)  #32 (line in Coconut source)
        def __new__(cls, vertices: 'T.List[_coconut_typevar_A_0]'):  #32 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def vertices(self) -> 'T.List[_coconut_typevar_A_0]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_CyclicSCC(_coconut.typing.NamedTuple("CyclicSCC", [("vertices", 'T.List[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class CyclicSCC(_coconut_union_SCC[_coconut_typevar_A_0], _coconut_data_fields_CyclicSCC[_coconut_typevar_A_0], _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('vertices',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        vertices: T.List[_coconut_typevar_A_0]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vertices,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vertices',))  #32 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    SCC = _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]]  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_SCC.__union_variants__ = (AcyclicSCC, CyclicSCC)  #25 (line in Coconut source)
    _coconut_union_SCC.__union__ = _coconut_union_SCC  #25 (line in Coconut source)
    SCC = _coconut_union_SCC  #25 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #51 (line in Coconut source)

def flattenSCC(scc: SCC[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_A_1]:  #51 (line in Coconut source)
    """
    flattenSCC :: SCC vertex -> [vertex]
    """  #54 (line in Coconut source)
    _coconut_case_match_to_0 = scc  #55 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #56 (line in Coconut source)
    _coconut_match_set_name_v = _coconut_sentinel  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #56 (line in Coconut source)
        v = _coconut_sentinel  #56 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, AcyclicSCC):  #56 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_case_match_to_0, AcyclicSCC, 'AcyclicSCC', 1)  #56 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #56 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_match_temp_16[0]  #56 (line in Coconut source)
            _coconut_case_match_check_0 = True  #56 (line in Coconut source)
    if _coconut_case_match_check_0:  #56 (line in Coconut source)
        if _coconut_match_set_name_v is not _coconut_sentinel:  #56 (line in Coconut source)
            v = _coconut_match_set_name_v  #56 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #56 (line in Coconut source)
        return [v,]  #57 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #58 (line in Coconut source)
        _coconut_match_set_name_vs = _coconut_sentinel  #58 (line in Coconut source)
        if TYPE_CHECKING:  #58 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #58 (line in Coconut source)
            vs = _coconut_sentinel  #58 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, CyclicSCC):  #58 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_case_match_to_0, CyclicSCC, 'CyclicSCC', 1)  #58 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #58 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_match_temp_17[0]  #58 (line in Coconut source)
                _coconut_case_match_check_0 = True  #58 (line in Coconut source)
        if _coconut_case_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_set_name_vs is not _coconut_sentinel:  #58 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #58 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #58 (line in Coconut source)
            return list(vs)  #59 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #55 (line in Coconut source)
        if TYPE_CHECKING:  #55 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #55 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, AcyclicSCC) or _coconut.isinstance(_coconut_case_match_to_0, CyclicSCC):  #55 (line in Coconut source)
                _coconut.match_already_handled()  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #55 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #55 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenSCC)  #51 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #62 (line in Coconut source)

def flattenSCC1(scc: SCC[_coconut_typevar_A_2]) -> NonEmpty[_coconut_typevar_A_2]:  #62 (line in Coconut source)
    """
    flattenSCC1 :: SCC vertex -> NonEmpty vertex
    """  #65 (line in Coconut source)
    _coconut_where_vs_0 = flattenSCC(scc)  #67 (line in Coconut source)


    return NonEmpty(_coconut_where_vs_0[0], _coconut_where_vs_0[1:])  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenSCC1)  #62 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #66 (line in Coconut source)

def NECyclicSCC(vs: NonEmpty[_coconut_typevar_A_3]) -> SCC[_coconut_typevar_A_3]:  #70 (line in Coconut source)
    """
    NECyclicSCC :: NonEmpty vertex -> SCC vertex
    -- CyclicSCC, from a NonEmpty (which newer versions of containers use)
    """  #74 (line in Coconut source)
    return CyclicSCC([vs.head, *vs.tail])  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(NECyclicSCC)  #70 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #78 (line in Coconut source)

def flattenSCCs(sccs: _coconut.typing.Iterable[SCC[_coconut_typevar_A_4]]) -> T.List[_coconut_typevar_A_4]:  #78 (line in Coconut source)
    """
    flattenSCCs :: [SCC a] -> [a]
    """  #81 (line in Coconut source)
    return [v for scc in sccs for v in flattenSCC(scc)]  #82 (line in Coconut source)


# Building graphs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenSCCs)  #78 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def vertices(g: Array[T.List[int]]) -> T.List[int]:  #88 (line in Coconut source)
    """
    vertices :: Graph -> [Vertex]
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(indices)(g)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #88 (line in Coconut source)


def edges(g: Array[T.List[int]]) -> T.List[Edge]:  #95 (line in Coconut source)
    """
    edges :: Graph -> [Edge]
    """  #98 (line in Coconut source)
    return [(v, w) for v, ws in assocs(g) for w in ws]  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def buildG(bnds: Bounds, edges_: _coconut.typing.Iterable[Edge]) -> Array[T.List[int]]:  #102 (line in Coconut source)
    """
    buildG :: Bounds -> [Edge] -> Graph
    -- each vertex's successors are listed in the order of the edges
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(accumArray)(lambda ws, w: ws + [w,], [], bnds, edges_)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildG)  #102 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def transposeG(g: Array[T.List[int]]) -> Array[T.List[int]]:  #110 (line in Coconut source)
    """
    transposeG :: Graph -> Graph
    -- the graph with every edge reversed
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(buildG)(bounds(g), [(w, v) for v, w in edges(g)])  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transposeG)  #110 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def outdegree(g: Array[T.List[int]]) -> Array[int]:  #118 (line in Coconut source)
    """
    outdegree :: Graph -> Array Vertex Int
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(len, g)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outdegree)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def indegree(g: Array[T.List[int]]) -> Array[int]:  #125 (line in Coconut source)
    """
    indegree :: Graph -> Array Vertex Int
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(outdegree)(transposeG(g))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indegree)  #125 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #132 (line in Coconut source)

def graphFromEdges(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut_typevar_K_0, T.List[_coconut_typevar_K_0]])],) -> (_coconut.typing.Tuple[Array[T.List[int]], _coconut.typing.Callable[[int], (_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut_typevar_K_0, T.List[_coconut_typevar_K_0]])], _coconut.typing.Callable[[_coconut_typevar_K_0], Maybe[int]]]):  #132 (line in Coconut source)
    """
    graphFromEdges :: Ord key => [(node, key, [key])] -> (Graph, Vertex -> (node, key, [key]), key -> Maybe Vertex)
    -- each entry is a node, its key, and the keys of its successors;
    --  vertices are numbered in key order, and successor keys that aren't
    --  in the list are dropped
    """  #140 (line in Coconut source)
    table = (tuple)(sorted(entries, key=(lambda entry: entry[1])))  # type: ignore  #141 (line in Coconut source)
    vertex_of = {key: v for v, (_, key, _) in enumerate(table)}  #142 (line in Coconut source)
    bnds = (0, len(table) - 1)  #143 (line in Coconut source)
    graph = listArray(bnds, [[vertex_of[k] for k in ks if k in vertex_of] for _, _, ks in table])  #144 (line in Coconut source)
    return graph, table.__getitem__, (lambda k: Just(vertex_of[k]) if k in vertex_of else nothing)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphFromEdges)  #132 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #148 (line in Coconut source)

def graphFromEdges_(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_1, _coconut_typevar_K_1, T.List[_coconut_typevar_K_1]])]) -> (_coconut.typing.Tuple[Array[T.List[int]], _coconut.typing.Callable[[int], (_coconut.typing.Tuple[_coconut_typevar_N_1, _coconut_typevar_K_1, T.List[_coconut_typevar_K_1]])]]):  #148 (line in Coconut source)
    """
    graphFromEdges' :: Ord key => [(node, key, [key])] -> (Graph, Vertex -> (node, key, [key]))
    """  #151 (line in Coconut source)
    _coconut_where_g_0, _coconut_where_node_from_vertex_0, _coconut_where___0 = graphFromEdges(entries)  #153 (line in Coconut source)


# Depth-first search:


# dfs is two mutually tail-recursive functions over an explicit stack (so
#  deep graphs don't overflow Python's stack): the path being explored is
#  nested pairs (innermost first) of (vertex, successors still to visit,
#  children so far as nested pairs, newest first) frames, and the finished
#  trees are nested pairs too. Like the ST monad in Haskell's implementation,
#  the visited set is mutable: Python has no persistent set (frozenset
#  updates copy).


#: nested pairs, newest first: () or (newest, the rest)
    return (_coconut_where_g_0, _coconut_where_node_from_vertex_0)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphFromEdges_)  #148 (line in Coconut source)


if TYPE_CHECKING:  #152 (line in Coconut source)
    _Trees: _coconut.typing.TypeAlias = '_coconut.typing.Union[(_coconut.typing.Tuple[Node[int], _Trees]), Unit]'  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    _Trees = _coconut_type_alias('_Trees', '_coconut.typing.Union[(_coconut.typing.Tuple[Node[int], _Trees]), Unit]', _coconut.globals())  #152 (line in Coconut source)

if TYPE_CHECKING:  #170 (line in Coconut source)
    _Path: _coconut.typing.TypeAlias = '_coconut.typing.Union[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, T.Iterator[int], _Trees]), _Path]), Unit]'  #170 (line in Coconut source)
else:  #170 (line in Coconut source)
    _Path = _coconut_type_alias('_Path', '_coconut.typing.Union[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, T.Iterator[int], _Trees]), _Path]), Unit]', _coconut.globals())  #170 (line in Coconut source)



def _visit(visited: T.Set[int], v: int) -> T.Set[int]:  #173 (line in Coconut source)
    visited.add(v)  # NOQA (the local visited set)  #174 (line in Coconut source)
    return visited  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_visit)  #173 (line in Coconut source)


def _unpairs(pairs: _Trees) -> T.List[Node[int]]:  #178 (line in Coconut source)
    """The items of nested pairs that hold them newest first, oldest first."""  #179 (line in Coconut source)
    return ((list)((reversed)((list)(unfold(lambda p: p or None, pairs)))))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unpairs)  #178 (line in Coconut source)


if TYPE_CHECKING:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def _dfs(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], path: _Path, forest: _Trees) -> T.List[Node[int]]:  #188 (line in Coconut source)
        """Explores the next successor of the innermost vertex on the path, or finishes that vertex."""  #188 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #188 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], path: _Path, forest: _Trees) -> None:  #188 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 0:  #188 (line in Coconut source)
            pass  #188 (line in Coconut source)
        elif _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 2:  #188 (line in Coconut source)
            _coconut.match_unhandled(path)  #188 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = path[0]  #188 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #188 (line in Coconut source)
                pass  #188 (line in Coconut source)
            else:  #188 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #188 (line in Coconut source)
        else:  #188 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(path, path if not _coconut.isinstance(path, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #188 (line in Coconut source)

else:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    @_coconut_match_params('0 g, visited, roots, path, forest', {"g": 'Array[T.List[int]]', "visited": 'T.Set[int]', "roots": 'T.Iterator[int]', "path": '_Path', "forest": '_Trees', "return": 'T.List[Node[int]]'})  #189 (line in Coconut source)
    def _dfs(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)
        """Explores the next successor of the innermost vertex on the path, or finishes that vertex."""  #188 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #188 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #188 (line in Coconut source)
        while True:  #188 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #188 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #188 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #188 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #188 (line in Coconut source)
            if TYPE_CHECKING:  #188 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #188 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #188 (line in Coconut source)
            if not _coconut_match_check_3:  #194 (line in Coconut source)
                if TYPE_CHECKING or ((4 <= _coconut_match_args_len <= 5)) and ((_coconut.isinstance(_coconut_match_args[3], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[3]) == 0):  #194 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
                    _coconut_match_temp_18 = False  #194 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #194 (line in Coconut source)
                    _coconut_match_set_name_visited = _coconut_sentinel  #194 (line in Coconut source)
                    _coconut_match_set_name_roots = _coconut_sentinel  #194 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_sentinel  #194 (line in Coconut source)
                    if TYPE_CHECKING:  #194 (line in Coconut source)
                        g = _coconut_sentinel  #194 (line in Coconut source)
                        visited = _coconut_sentinel  #194 (line in Coconut source)
                        roots = _coconut_sentinel  #194 (line in Coconut source)
                        forest = _coconut_sentinel  #194 (line in Coconut source)
                    if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("forest" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_args[0]  #194 (line in Coconut source)
                        _coconut_match_set_name_visited = _coconut_match_args[1]  #194 (line in Coconut source)
                        _coconut_match_set_name_roots = _coconut_match_args[2]  #194 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_args[3]  #194 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("forest")  #194 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_19, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 0):  #194 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)  #194 (line in Coconut source)
                            _coconut_match_set_name_forest = _coconut_match_temp_20  #194 (line in Coconut source)
                            if not _coconut_match_kwargs:  #194 (line in Coconut source)
                                _coconut_match_check_3 = True  #194 (line in Coconut source)
                    if _coconut_match_check_3:  #194 (line in Coconut source)
                        if _coconut_match_set_name_g is not _coconut_sentinel:  #194 (line in Coconut source)
                            g = _coconut_match_set_name_g  #194 (line in Coconut source)
                        if _coconut_match_set_name_visited is not _coconut_sentinel:  #194 (line in Coconut source)
                            visited = _coconut_match_set_name_visited  #194 (line in Coconut source)
                        if _coconut_match_set_name_roots is not _coconut_sentinel:  #194 (line in Coconut source)
                            roots = _coconut_match_set_name_roots  #194 (line in Coconut source)
                        if _coconut_match_set_name_forest is not _coconut_sentinel:  #194 (line in Coconut source)
                            forest = _coconut_match_set_name_forest  #194 (line in Coconut source)
                    if _coconut_match_check_3 and (_coconut_match_temp_18):  #194 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _dfs:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #194 (line in Coconut source)

                if _coconut_match_check_3:  #194 (line in Coconut source)

                        root = next((r for r in roots if r not in visited), None)  #195 (line in Coconut source)
                        if root is None:  #196 (line in Coconut source)
                            return _coconut_tail_call_of(_unpairs)(forest)  #196 (line in Coconut source)
                        try:  #196 (line in Coconut source)
                            _coconut_tre_check_0 = _dfs is _coconut_recursive_func_0  #196 (line in Coconut source)
                        except _coconut.NameError:  #196 (line in Coconut source)
                            _coconut_tre_check_0 = False  #196 (line in Coconut source)
                        if _coconut_tre_check_0:  #196 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(g, _visit(visited, root), roots, ((root, iter(index(g, root)), ()), ()), forest)  #196 (line in Coconut source)
                            continue  #196 (line in Coconut source)
                        else:  #196 (line in Coconut source)
                            return _coconut_tail_call_of(_dfs)(g, _visit(visited, root), roots, ((root, iter(index(g, root)), ()), ()), forest)  #196 (line in Coconut source)


            if not _coconut_match_check_3:  #200 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
                _coconut_match_temp_21 = False  #200 (line in Coconut source)
                _coconut_match_temp_22 = False  #200 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_visited = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_roots = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_todo = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #200 (line in Coconut source)
                if TYPE_CHECKING:  #200 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #200 (line in Coconut source)
                    g = _coconut_sentinel  #200 (line in Coconut source)
                    visited = _coconut_sentinel  #200 (line in Coconut source)
                    roots = _coconut_sentinel  #200 (line in Coconut source)
                    path = _coconut_sentinel  #200 (line in Coconut source)
                    v = _coconut_sentinel  #200 (line in Coconut source)
                    todo = _coconut_sentinel  #200 (line in Coconut source)
                    children = _coconut_sentinel  #200 (line in Coconut source)
                    rest = _coconut_sentinel  #200 (line in Coconut source)
                    forest = _coconut_sentinel  #200 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("visited" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("roots" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("forest" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #200 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("visited")  #200 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("roots")  #200 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #200 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("forest")  #200 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_26, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2):  #200 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_23  #200 (line in Coconut source)
                        _coconut_match_set_name_visited = _coconut_match_temp_24  #200 (line in Coconut source)
                        _coconut_match_set_name_roots = _coconut_match_temp_25  #200 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_26  #200 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)  #200 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_26[0]  #200 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_26[1]  #200 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_27  #200 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_28, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 3):  #200 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)  #200 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_28[0]  #200 (line in Coconut source)
                            _coconut_match_set_name_todo = _coconut_match_temp_28[1]  #200 (line in Coconut source)
                            _coconut_match_set_name_children = _coconut_match_temp_28[2]  #200 (line in Coconut source)
                            if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                _coconut_match_check_3 = True  #200 (line in Coconut source)
                if _coconut_match_check_3:  #200 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #200 (line in Coconut source)
                        g = _coconut_match_set_name_g  #200 (line in Coconut source)
                    if _coconut_match_set_name_visited is not _coconut_sentinel:  #200 (line in Coconut source)
                        visited = _coconut_match_set_name_visited  #200 (line in Coconut source)
                    if _coconut_match_set_name_roots is not _coconut_sentinel:  #200 (line in Coconut source)
                        roots = _coconut_match_set_name_roots  #200 (line in Coconut source)
                    if _coconut_match_set_name_path is not _coconut_sentinel:  #200 (line in Coconut source)
                        path = _coconut_match_set_name_path  #200 (line in Coconut source)
                    if _coconut_match_set_name_v is not _coconut_sentinel:  #200 (line in Coconut source)
                        v = _coconut_match_set_name_v  #200 (line in Coconut source)
                    if _coconut_match_set_name_todo is not _coconut_sentinel:  #200 (line in Coconut source)
                        todo = _coconut_match_set_name_todo  #200 (line in Coconut source)
                    if _coconut_match_set_name_children is not _coconut_sentinel:  #200 (line in Coconut source)
                        children = _coconut_match_set_name_children  #200 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #200 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #200 (line in Coconut source)
                    if _coconut_match_set_name_forest is not _coconut_sentinel:  #200 (line in Coconut source)
                        forest = _coconut_match_set_name_forest  #200 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_21 or _coconut_match_temp_22):  #200 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _dfs:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #200 (line in Coconut source)

                if _coconut_match_check_3:  #200 (line in Coconut source)

                        w = next((u for u in todo if u not in visited), None)  #201 (line in Coconut source)
                        if w is not None:  #202 (line in Coconut source)
                            try:  #202 (line in Coconut source)
                                _coconut_tre_check_0 = _dfs is _coconut_recursive_func_0  #202 (line in Coconut source)
                            except _coconut.NameError:  #202 (line in Coconut source)
                                _coconut_tre_check_0 = False  #202 (line in Coconut source)
                            if _coconut_tre_check_0:  #202 (line in Coconut source)
                                (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(g, _visit(visited, w), roots, ((w, iter(index(g, w)), ()), path), forest)  #202 (line in Coconut source)
                                continue  #202 (line in Coconut source)
                            else:  #202 (line in Coconut source)
                                return _coconut_tail_call_of(_dfs)(g, _visit(visited, w), roots, ((w, iter(index(g, w)), ()), path), forest)  #202 (line in Coconut source)

                        return _coconut_tail_call_of(_finished)(g, visited, roots, Node(v, _unpairs(children)), rest, forest)  #202 (line in Coconut source)



            if _coconut_match_check_3 is False:  #188 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _dfs:', _coconut_match_args)  #188 (line in Coconut source)
            return None  #188 (line in Coconut source)

    _coconut_recursive_func_0 = _dfs  #188 (line in Coconut source)



if TYPE_CHECKING:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def _finished(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], tree: Node[int], path: _Path, forest: _Trees) -> T.List[Node[int]]:  #208 (line in Coconut source)
        """Adds a finished tree to its parent's children, or to the forest if it's a root's."""  #208 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #208 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], tree: Node[int], path: _Path, forest: _Trees) -> None:  #208 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 0:  #208 (line in Coconut source)
            pass  #208 (line in Coconut source)
        elif _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 2:  #208 (line in Coconut source)
            _coconut.match_unhandled(path)  #208 (line in Coconut source)
            _coconut_exhaustiveness_field_1 = path[0]  #208 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3:  #208 (line in Coconut source)
                pass  #208 (line in Coconut source)
            else:  #208 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #208 (line in Coconut source)
        else:  #208 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(path, path if not _coconut.isinstance(path, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #208 (line in Coconut source)

else:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    @_coconut_match_params('5 g, visited, roots, tree, path, forest', {"g": 'Array[T.List[int]]', "visited": 'T.Set[int]', "roots": 'T.Iterator[int]', "tree": 'Node[int]', "path": '_Path', "forest": '_Trees', "return": 'T.List[Node[int]]'})  #209 (line in Coconut source)
    def _finished(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)
        """Adds a finished tree to its parent's children, or to the forest if it's a root's."""  #208 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #208 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #208 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #208 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #208 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #208 (line in Coconut source)
        if not _coconut_match_check_4:  #213 (line in Coconut source)
            if TYPE_CHECKING or ((5 <= _coconut_match_args_len <= 6)) and ((_coconut.isinstance(_coconut_match_args[4], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[4], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[4]) == 2):  #213 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
                _coconut_match_temp_29 = False  #213 (line in Coconut source)
                _coconut_match_temp_30 = False  #213 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_visited = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_roots = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_todo = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_siblings = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #213 (line in Coconut source)
                if TYPE_CHECKING:  #213 (line in Coconut source)
                    g = _coconut_sentinel  #213 (line in Coconut source)
                    visited = _coconut_sentinel  #213 (line in Coconut source)
                    roots = _coconut_sentinel  #213 (line in Coconut source)
                    tree = _coconut_sentinel  #213 (line in Coconut source)
                    u = _coconut_sentinel  #213 (line in Coconut source)
                    todo = _coconut_sentinel  #213 (line in Coconut source)
                    siblings = _coconut_sentinel  #213 (line in Coconut source)
                    outer = _coconut_sentinel  #213 (line in Coconut source)
                    forest = _coconut_sentinel  #213 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("forest" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #213 (line in Coconut source)
                    _coconut_match_set_name_visited = _coconut_match_args[1]  #213 (line in Coconut source)
                    _coconut_match_set_name_roots = _coconut_match_args[2]  #213 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_args[3]  #213 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[4]  #213 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("forest")  #213 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_31, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #213 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)  #213 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_31[0]  #213 (line in Coconut source)
                        _coconut_match_set_name_outer = _coconut_match_temp_31[1]  #213 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_32  #213 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_33, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 3):  #213 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)  #213 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_33[0]  #213 (line in Coconut source)
                            _coconut_match_set_name_todo = _coconut_match_temp_33[1]  #213 (line in Coconut source)
                            _coconut_match_set_name_siblings = _coconut_match_temp_33[2]  #213 (line in Coconut source)
                            if not _coconut_match_kwargs:  #213 (line in Coconut source)
                                _coconut_match_check_4 = True  #213 (line in Coconut source)
                if _coconut_match_check_4:  #213 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #213 (line in Coconut source)
                        g = _coconut_match_set_name_g  #213 (line in Coconut source)
                    if _coconut_match_set_name_visited is not _coconut_sentinel:  #213 (line in Coconut source)
                        visited = _coconut_match_set_name_visited  #213 (line in Coconut source)
                    if _coconut_match_set_name_roots is not _coconut_sentinel:  #213 (line in Coconut source)
                        roots = _coconut_match_set_name_roots  #213 (line in Coconut source)
                    if _coconut_match_set_name_tree is not _coconut_sentinel:  #213 (line in Coconut source)
                        tree = _coconut_match_set_name_tree  #213 (line in Coconut source)
                    if _coconut_match_set_name_u is not _coconut_sentinel:  #213 (line in Coconut source)
                        u = _coconut_match_set_name_u  #213 (line in Coconut source)
                    if _coconut_match_set_name_todo is not _coconut_sentinel:  #213 (line in Coconut source)
                        todo = _coconut_match_set_name_todo  #213 (line in Coconut source)
                    if _coconut_match_set_name_siblings is not _coconut_sentinel:  #213 (line in Coconut source)
                        siblings = _coconut_match_set_name_siblings  #213 (line in Coconut source)
                    if _coconut_match_set_name_outer is not _coconut_sentinel:  #213 (line in Coconut source)
                        outer = _coconut_match_set_name_outer  #213 (line in Coconut source)
                    if _coconut_match_set_name_forest is not _coconut_sentinel:  #213 (line in Coconut source)
                        forest = _coconut_match_set_name_forest  #213 (line in Coconut source)
                if _coconut_match_check_4 and (_coconut_match_temp_29 or _coconut_match_temp_30):  #213 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _finished:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)

            if _coconut_match_check_4:  #213 (line in Coconut source)

                    return _coconut_tail_call_of(_dfs)(g, visited, roots, ((u, todo, (tree, siblings)), outer), forest)  #214 (line in Coconut source)

        if not _coconut_match_check_4:  #215 (line in Coconut source)
            if TYPE_CHECKING or ((5 <= _coconut_match_args_len <= 6)) and ((_coconut.isinstance(_coconut_match_args[4], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[4], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[4]) == 0):  #215 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #215 (line in Coconut source)
                _coconut_match_temp_34 = False  #215 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #215 (line in Coconut source)
                _coconut_match_set_name_visited = _coconut_sentinel  #215 (line in Coconut source)
                _coconut_match_set_name_roots = _coconut_sentinel  #215 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #215 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_sentinel  #215 (line in Coconut source)
                if TYPE_CHECKING:  #215 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #215 (line in Coconut source)
                    g = _coconut_sentinel  #215 (line in Coconut source)
                    visited = _coconut_sentinel  #215 (line in Coconut source)
                    roots = _coconut_sentinel  #215 (line in Coconut source)
                    tree = _coconut_sentinel  #215 (line in Coconut source)
                    forest = _coconut_sentinel  #215 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("forest" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #215 (line in Coconut source)
                    _coconut_match_set_name_visited = _coconut_match_args[1]  #215 (line in Coconut source)
                    _coconut_match_set_name_roots = _coconut_match_args[2]  #215 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_args[3]  #215 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[4]  #215 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("forest")  #215 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_35, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 0):  #215 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)  #215 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_36  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_4 = True  #215 (line in Coconut source)
                if _coconut_match_check_4:  #215 (line in Coconut source)
                    if _coconut_match_set_name_g is not _coconut_sentinel:  #215 (line in Coconut source)
                        g = _coconut_match_set_name_g  #215 (line in Coconut source)
                    if _coconut_match_set_name_visited is not _coconut_sentinel:  #215 (line in Coconut source)
                        visited = _coconut_match_set_name_visited  #215 (line in Coconut source)
                    if _coconut_match_set_name_roots is not _coconut_sentinel:  #215 (line in Coconut source)
                        roots = _coconut_match_set_name_roots  #215 (line in Coconut source)
                    if _coconut_match_set_name_tree is not _coconut_sentinel:  #215 (line in Coconut source)
                        tree = _coconut_match_set_name_tree  #215 (line in Coconut source)
                    if _coconut_match_set_name_forest is not _coconut_sentinel:  #215 (line in Coconut source)
                        forest = _coconut_match_set_name_forest  #215 (line in Coconut source)
                if _coconut_match_check_4 and (_coconut_match_temp_34):  #215 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _finished:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)

            if _coconut_match_check_4:  #215 (line in Coconut source)

                    return _coconut_tail_call_of(_dfs)(g, visited, roots, (), (tree, forest))  #215 (line in Coconut source)



        if _coconut_match_check_4 is False:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished:', _coconut_match_args)  #208 (line in Coconut source)




@_coconut_tco  #218 (line in Coconut source)
def dfs(g: Array[T.List[int]], roots: _coconut.typing.Iterable[int]) -> T.List[Node[int]]:  #218 (line in Coconut source)
    """
    dfs :: Graph -> [Vertex] -> [Tree Vertex]
    -- the spanning forest of the vertices reachable from roots, visiting
    --  roots and successors in order
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(_dfs)(g, set(), iter(roots), (), ())  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfs)  #218 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def dff(g: Array[T.List[int]]) -> T.List[Node[int]]:  #227 (line in Coconut source)
    """
    dff :: Graph -> [Tree Vertex]
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(dfs)(g, vertices(g))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dff)  #227 (line in Coconut source)


def postOrd(g: Array[T.List[int]]) -> T.List[int]:  #234 (line in Coconut source)
    """
    postOrd :: Graph -> [Vertex]
    """  #237 (line in Coconut source)
    return [t.rootLabel for tree in dff(g) for t in postorder(tree)]  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postOrd)  #234 (line in Coconut source)


def topSort(g: Array[T.List[int]]) -> T.List[int]:  #241 (line in Coconut source)
    """
    topSort :: Graph -> [Vertex]
    -- every vertex comes before its successors (if the graph is acyclic)
    """  #245 (line in Coconut source)
    return postOrd(g)[::-1]  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topSort)  #241 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def reverseTopSort(g: Array[T.List[int]]) -> T.List[int]:  #249 (line in Coconut source)
    """
    reverseTopSort :: Graph -> [Vertex]
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(postOrd)(g)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseTopSort)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def components(g: Array[T.List[int]]) -> T.List[Node[int]]:  #256 (line in Coconut source)
    """
    components :: Graph -> [Tree Vertex]
    -- the connected components, ignoring edge directions
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(dff)(buildG(bounds(g), edges(g) + [(w, v) for v, w in edges(g)]))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(components)  #256 (line in Coconut source)


def bcc(g: Array[T.List[int]]) -> T.List[Node[T.List[int]]]:  #264 (line in Coconut source)
    """
    bcc :: Graph -> [Tree [Vertex]]
    -- the biconnected components of an undirected graph (one with an edge
    --  each way): the vertices of each, in trees where a component is
    --  below the one it shares a vertex with
    """  #270 (line in Coconut source)
    _coconut_where_forest_0 = dff(g)  #276 (line in Coconut source)
    _coconut_where_number_0 = {t.rootLabel: n for n, t in enumerate((t for root in _coconut_where_forest_0 for t in preorder(root)))}  #277 (line in Coconut source)


#: how far up the search tree a subtree's edges reach, the vertices of it
#:  that are in the same component as its parent, and the components below that
    return [Node([root.rootLabel, *vs], comps) for root in _coconut_where_forest_0 for _, vs, comps in map(_coconut_partial(foldTree, _coconut_partial(_bicomponents, g, _coconut_where_number_0)), root.subForest)]  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bcc)  #264 (line in Coconut source)


if TYPE_CHECKING:  #271 (line in Coconut source)
    _Bicomp: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[int, T.List[int], T.List[Node[T.List[int]]]])'  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    _Bicomp = _coconut_type_alias('_Bicomp', '(_coconut.typing.Tuple[int, T.List[int], T.List[Node[T.List[int]]]])', _coconut.globals())  #271 (line in Coconut source)



def _bicomponents(g: Array[T.List[int]], number: T.Dict[int, int], v: int, children: T.List[_Bicomp]) -> _Bicomp:  #285 (line in Coconut source)
    _coconut_where_here_0 = number[v]  #287 (line in Coconut source)
    _coconut_where_low_0 = min([_coconut_where_here_0,] + [number[w] for w in index(g, v)] + [child_low for child_low, _, _ in children])  #288 (line in Coconut source)
    _coconut_where_above_0 = [w for child_low, ws, _ in children if child_low < _coconut_where_here_0 for w in ws]  #289 (line in Coconut source)
    _coconut_where_below_0 = [comp for child_low, ws, comps in children for comp in (comps if child_low < _coconut_where_here_0 else [Node([v,] + ws, comps),])]  #290 (line in Coconut source)


    return (_coconut_where_low_0, [v,] + _coconut_where_above_0, _coconut_where_below_0)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bicomponents)  #285 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def scc(g: Array[T.List[int]]) -> T.List[Node[int]]:  #297 (line in Coconut source)
    """
    scc :: Graph -> [Tree Vertex]
    -- the strongly connected components, in reverse topological order
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(dfs)(g, (reversed)(reverseTopSort(transposeG(g))))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scc)  #297 (line in Coconut source)


def reachable(g: Array[T.List[int]], v: int) -> T.List[int]:  #305 (line in Coconut source)
    """
    reachable :: Graph -> Vertex -> [Vertex]
    """  #308 (line in Coconut source)
    return [x for t in dfs(g, [v,]) for x in flatten(t)]  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachable)  #305 (line in Coconut source)


def path(g: Array[T.List[int]], v: int, w: int) -> bool:  #312 (line in Coconut source)
    """
    path :: Graph -> Vertex -> Vertex -> Bool
    """  #315 (line in Coconut source)
    return w in reachable(g, v)  #316 (line in Coconut source)


# Strongly connected components of keyed nodes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #312 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #322 (line in Coconut source)
_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #322 (line in Coconut source)

def stronglyConnCompR(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]) -> T.List[SCC[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]]:  #322 (line in Coconut source)
    """
    stronglyConnCompR :: Ord key => [(node, key, [key])] -> [SCC (node, key, [key])]
    -- the strongly connected components, in reverse topological order
    --  (each component comes after every component it depends on)
    """  #327 (line in Coconut source)
    items = list(entries)  #328 (line in Coconut source)
    if not items:  #329 (line in Coconut source)
        return []  #330 (line in Coconut source)
    g, node_from_vertex, _ = graphFromEdges(items)  #331 (line in Coconut source)

    def decode(t: Node[int]) -> SCC[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]:  #333 (line in Coconut source)
        v = t.rootLabel  #334 (line in Coconut source)
        if t.subForest or v in index(g, v):  #335 (line in Coconut source)
            return CyclicSCC([node_from_vertex(x) for x in flatten(t)])  #336 (line in Coconut source)
        return AcyclicSCC(node_from_vertex(v))  #337 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode, None, {"Node": lambda: Node, "int": lambda: int, "SCC": lambda: SCC, "_coconut": lambda: _coconut, "_coconut_typevar_N_2": lambda: _coconut_typevar_N_2, "_coconut_typevar_K_2": lambda: _coconut_typevar_K_2, "T": lambda: T})  #333 (line in Coconut source)


    return [decode(t) for t in scc(g)]  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stronglyConnCompR)  #322 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #342 (line in Coconut source)
_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #342 (line in Coconut source)

def stronglyConnComp(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_3, _coconut_typevar_K_3, T.List[_coconut_typevar_K_3]])]) -> T.List[SCC[_coconut_typevar_N_3]]:  #342 (line in Coconut source)
    """
    stronglyConnComp :: Ord key => [(node, key, [key])] -> [SCC node]
    """  #345 (line in Coconut source)
    return [T.cast(SCC[_coconut_typevar_N_3], fmap(_coconut.operator.itemgetter((0)), c)) for c in stronglyConnCompR(entries)]  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stronglyConnComp)  #342 (line in Coconut source)


__all__ = ["Vertex", "Edge", "Bounds", "Graph", "Table", "SCC", "AcyclicSCC", "CyclicSCC", "flattenSCC", "flattenSCCs", "vertices", "edges", "buildG", "transposeG", "outdegree", "indegree", "graphFromEdges", "graphFromEdges_", "dfs", "dff", "postOrd", "topSort", "reverseTopSort", "components", "scc", "reachable", "path", "stronglyConnCompR", "stronglyConnComp", "NECyclicSCC", "flattenSCC1", "bcc", "Tree", "Forest", "Node", "rootLabel", "subForest", "foldTree"]  #349 (line in Coconut source)
