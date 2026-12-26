#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x76db29

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Graph/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph: graphs as adjacency arrays, depth-first search, topological
sorting, and strongly connected components, from Haskell's containers.

A Graph is an Array from vertices (ints) to lists of their successors.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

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
from prelude.Data.List.NonEmpty import NonEmpty  #22 (line in Coconut source)
from prelude.Data.Tree import Node  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Tree import Tree  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Tree import Forest  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Tree import rootLabel  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Tree import subForest  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Tree import foldTree  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Tree import flatten  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Tree import preorder  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Tree import postorder  # NOQA (re-exported)  #23 (line in Coconut source)


Vertex = int  #26 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    Edge = _coconut.TypeAliasType("Edge", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    Edge = _coconut_type_alias('Edge', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #27 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    Bounds = _coconut.TypeAliasType("Bounds", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Bounds = _coconut_type_alias('Bounds', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #28 (line in Coconut source)

Graph = Array  #29 (line in Coconut source)
Table = Array  #30 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_SCC: 'SCC[_coconut.typing.Any]'  #33 (line in Coconut source)
class _coconut_union_SCC(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    data SCC vertex = AcyclicSCC vertex | CyclicSCC [vertex]
    -- a strongly connected component: a vertex with no edge to itself, or
    --  a list of mutually reachable vertices
    """  #38 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SCC[_coconut.typing.Any]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SCC[_coconut.typing.Any]]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('AcyclicSCC', 'CyclicSCC')  #33 (line in Coconut source)

    if TYPE_CHECKING:  #43 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #43 (line in Coconut source)
                if _coconut.isinstance(self, AcyclicSCC) or _coconut.isinstance(self, CyclicSCC):  #43 (line in Coconut source)
                    pass  #43 (line in Coconut source)
                else:  #43 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #43 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC):  #45 (line in Coconut source)
                v = self.vertex  #45 (line in Coconut source)
                return [v,]  #45 (line in Coconut source)
            if _coconut.isinstance(self, CyclicSCC):  #46 (line in Coconut source)
                vs = self.vertices  #46 (line in Coconut source)
                return list(vs)  #46 (line in Coconut source)

            raise _coconut.NotImplementedError  #43 (line in Coconut source)
    else:  #43 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #43 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #43 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #43 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
            if not _coconut_match_check_0:  #45 (line in Coconut source)
                if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, AcyclicSCC):  #45 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is AcyclicSCC and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, AcyclicSCC, 'AcyclicSCC', 1)  #45 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #45 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_1[0]  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    v = _coconut_match_set_name_v  #45 (line in Coconut source)

                    return [v,]  #45 (line in Coconut source)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                if _coconut_match_args_len == 1:  #46 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #46 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, CyclicSCC):  #46 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is CyclicSCC and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, CyclicSCC, 'CyclicSCC', 1)  #46 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #46 (line in Coconut source)
                            _coconut_match_set_name_vs = _coconut_match_temp_3[0]  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    vs = _coconut_match_set_name_vs  #46 (line in Coconut source)

                    return list(vs)  #46 (line in Coconut source)


            if _coconut_match_check_0 is False:  #43 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)




    if TYPE_CHECKING:  #48 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> SCC[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #48 (line in Coconut source)
                if _coconut.isinstance(self, AcyclicSCC) or _coconut.isinstance(self, CyclicSCC):  #48 (line in Coconut source)
                    pass  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #48 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC):  #50 (line in Coconut source)
                _coconut_case_v_0 = self.vertex  #50 (line in Coconut source)
                return AcyclicSCC(func(_coconut_case_v_0))  #50 (line in Coconut source)
            if _coconut.isinstance(self, CyclicSCC):  #51 (line in Coconut source)
                vs = self.vertices  #51 (line in Coconut source)
                return CyclicSCC([func(v) for v in vs])  #51 (line in Coconut source)

            raise _coconut.NotImplementedError  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #48 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #48 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #48 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #48 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #48 (line in Coconut source)
            if not _coconut_match_check_1:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, AcyclicSCC):  #50 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is AcyclicSCC and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, AcyclicSCC, 'AcyclicSCC', 1)  #50 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5  #50 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #50 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_6[0]  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_1 = True  #50 (line in Coconut source)
                if _coconut_match_check_1:  #50 (line in Coconut source)
                    v = _coconut_match_set_name_v  #50 (line in Coconut source)
                    func = _coconut_match_set_name_func  #50 (line in Coconut source)

                    return AcyclicSCC(func(v))  #50 (line in Coconut source)

            if not _coconut_match_check_1:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, CyclicSCC):  #51 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is CyclicSCC and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, CyclicSCC, 'CyclicSCC', 1)  #51 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8  #51 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #51 (line in Coconut source)
                            _coconut_match_set_name_vs = _coconut_match_temp_9[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_1 = True  #51 (line in Coconut source)
                if _coconut_match_check_1:  #51 (line in Coconut source)
                    vs = _coconut_match_set_name_vs  #51 (line in Coconut source)
                    func = _coconut_match_set_name_func  #51 (line in Coconut source)

                    return CyclicSCC([func(v) for v in vs])  #51 (line in Coconut source)


            if _coconut_match_check_1 is False:  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




    if TYPE_CHECKING:  #53 (line in Coconut source)
        @_coconut_tco  #53 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #53 (line in Coconut source)
                if _coconut.isinstance(self, AcyclicSCC) or _coconut.isinstance(self, CyclicSCC):  #53 (line in Coconut source)
                    pass  #53 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #53 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC):  #55 (line in Coconut source)
                v = self.vertex  #55 (line in Coconut source)
                return fmap(AcyclicSCC, func(v))  #55 (line in Coconut source)
            if _coconut.isinstance(self, CyclicSCC):  #56 (line in Coconut source)
                vs = self.vertices  #56 (line in Coconut source)
                return fmap(CyclicSCC, traverse(func, list(vs)))  #56 (line in Coconut source)


            raise _coconut.NotImplementedError  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        @_coconut_tco  #53 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #53 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #53 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #53 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #53 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
            if not _coconut_match_check_2:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #55 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #55 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, AcyclicSCC):  #55 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is AcyclicSCC and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, AcyclicSCC, 'AcyclicSCC', 1)  #55 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_11  #55 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #55 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_12[0]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_2 = True  #55 (line in Coconut source)
                if _coconut_match_check_2:  #55 (line in Coconut source)
                    v = _coconut_match_set_name_v  #55 (line in Coconut source)
                    func = _coconut_match_set_name_func  #55 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(AcyclicSCC, func(v))  #55 (line in Coconut source)

            if not _coconut_match_check_2:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #56 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #56 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, CyclicSCC):  #56 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is CyclicSCC and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, CyclicSCC, 'CyclicSCC', 1)  #56 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_14  #56 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #56 (line in Coconut source)
                            _coconut_match_set_name_vs = _coconut_match_temp_15[0]  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_2 = True  #56 (line in Coconut source)
                if _coconut_match_check_2:  #56 (line in Coconut source)
                    vs = _coconut_match_set_name_vs  #56 (line in Coconut source)
                    func = _coconut_match_set_name_func  #56 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(CyclicSCC, traverse(func, list(vs)))  #56 (line in Coconut source)



            if _coconut_match_check_2 is False:  #53 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #33 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SCC = _coconut.class_named(_coconut_py_str('SCC'))(_coconut_union_SCC)  #33 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_AcyclicSCC(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('vertex',)  #39 (line in Coconut source)
        def __new__(cls, vertex: '_coconut_typevar_A_0'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def vertex(self) -> '_coconut_typevar_A_0':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_AcyclicSCC(_coconut.NamedTuple("AcyclicSCC", [("vertex", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class AcyclicSCC(_coconut_union_SCC[_coconut_typevar_A_0], _coconut_data_fields_AcyclicSCC[_coconut_typevar_A_0], _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('vertex',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        vertex: _coconut_typevar_A_0  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vertex,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vertex',))  #39 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_CyclicSCC(_coconut.typing.Tuple['T.List[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __match_args__ = ('vertices',)  #40 (line in Coconut source)
        def __new__(cls, vertices: 'T.List[_coconut_typevar_A_0]'):  #40 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def vertices(self) -> 'T.List[_coconut_typevar_A_0]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_CyclicSCC(_coconut.NamedTuple("CyclicSCC", [("vertices", 'T.List[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class CyclicSCC(_coconut_union_SCC[_coconut_typevar_A_0], _coconut_data_fields_CyclicSCC[_coconut_typevar_A_0], _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('vertices',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        vertices: T.List[_coconut_typevar_A_0]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vertices,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vertices',))  #40 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    SCC = _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]]  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_SCC.__union_variants__ = (AcyclicSCC, CyclicSCC)  #33 (line in Coconut source)
    _coconut_union_SCC.__union__ = _coconut_union_SCC  #33 (line in Coconut source)
    SCC = _coconut_union_SCC  #33 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)

def flattenSCC(scc: SCC[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_A_1]:  #59 (line in Coconut source)
    """
    flattenSCC :: SCC vertex -> [vertex]
    """  #62 (line in Coconut source)
    _coconut_case_match_to_0 = scc  #63 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
    if TYPE_CHECKING:  #64 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #64 (line in Coconut source)
        _coconut_match_set_name_v = _coconut_sentinel  #64 (line in Coconut source)
        v = _coconut_sentinel  #64 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, AcyclicSCC):  #64 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is AcyclicSCC and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, AcyclicSCC, 'AcyclicSCC', 1)  #64 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #64 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_match_temp_16[0]  #64 (line in Coconut source)
            _coconut_case_match_check_0 = True  #64 (line in Coconut source)
    if _coconut_case_match_check_0:  #64 (line in Coconut source)
        v = _coconut_match_set_name_v  #64 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #64 (line in Coconut source)
        return [v,]  #65 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #66 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #66 (line in Coconut source)
            _coconut_match_set_name_vs = _coconut_sentinel  #66 (line in Coconut source)
            vs = _coconut_sentinel  #66 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, CyclicSCC):  #66 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is CyclicSCC and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, CyclicSCC, 'CyclicSCC', 1)  #66 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #66 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_match_temp_17[0]  #66 (line in Coconut source)
                _coconut_case_match_check_0 = True  #66 (line in Coconut source)
        if _coconut_case_match_check_0:  #66 (line in Coconut source)
            vs = _coconut_match_set_name_vs  #66 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
            return list(vs)  #67 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #63 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, AcyclicSCC) or _coconut.isinstance(_coconut_case_match_to_0, CyclicSCC):  #63 (line in Coconut source)
                _coconut.match_already_handled()  #63 (line in Coconut source)
            else:  #63 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #63 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #63 (line in Coconut source)
            try: assert not _coconut.isinstance(scc, (AcyclicSCC, CyclicSCC))  #63 (line in Coconut source)
            finally: pass  #63 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenSCC)  #59 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def flattenSCC1(scc: SCC[_coconut_typevar_A_2]) -> NonEmpty[_coconut_typevar_A_2]:  #70 (line in Coconut source)
    """
    flattenSCC1 :: SCC vertex -> NonEmpty vertex
    """  #73 (line in Coconut source)
    _coconut_where_vs_0 = flattenSCC(scc)  #75 (line in Coconut source)


    return _coconut_tail_call_of(NonEmpty)(_coconut_where_vs_0[0], _coconut_where_vs_0[1:])  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenSCC1)  #70 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #78 (line in Coconut source)

def NECyclicSCC(vs: NonEmpty[_coconut_typevar_A_3]) -> SCC[_coconut_typevar_A_3]:  #78 (line in Coconut source)
    """
    NECyclicSCC :: NonEmpty vertex -> SCC vertex
    -- CyclicSCC, from a NonEmpty (which newer versions of containers use)
    """  #82 (line in Coconut source)
    return CyclicSCC([vs.head, *vs.tail])  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(NECyclicSCC)  #78 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #86 (line in Coconut source)

def flattenSCCs(sccs: _coconut.typing.Iterable[SCC[_coconut_typevar_A_4]]) -> T.List[_coconut_typevar_A_4]:  #86 (line in Coconut source)
    """
    flattenSCCs :: [SCC a] -> [a]
    """  #89 (line in Coconut source)
    return [v for scc in sccs for v in flattenSCC(scc)]  #90 (line in Coconut source)


# Building graphs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenSCCs)  #86 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def vertices(g: Array[T.List[int]]) -> T.List[int]:  #96 (line in Coconut source)
    """
    vertices :: Graph -> [Vertex]
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(indices)(g)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #96 (line in Coconut source)


def edges(g: Array[T.List[int]]) -> T.List[Edge]:  #103 (line in Coconut source)
    """
    edges :: Graph -> [Edge]
    """  #106 (line in Coconut source)
    return [(v, w) for v, ws in assocs(g) for w in ws]  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def buildG(bnds: Bounds, edges_: _coconut.typing.Iterable[Edge]) -> Array[T.List[int]]:  #110 (line in Coconut source)
    """
    buildG :: Bounds -> [Edge] -> Graph
    -- each vertex's successors are listed in the order of the edges
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(accumArray)(lambda ws, w: ws + [w,], [], bnds, edges_)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildG)  #110 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def transposeG(g: Array[T.List[int]]) -> Array[T.List[int]]:  #118 (line in Coconut source)
    """
    transposeG :: Graph -> Graph
    -- the graph with every edge reversed
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(buildG)(bounds(g), [(w, v) for v, w in edges(g)])  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transposeG)  #118 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def outdegree(g: Array[T.List[int]]) -> Array[int]:  #126 (line in Coconut source)
    """
    outdegree :: Graph -> Array Vertex Int
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(len, g)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outdegree)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def indegree(g: Array[T.List[int]]) -> Array[int]:  #133 (line in Coconut source)
    """
    indegree :: Graph -> Array Vertex Int
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(outdegree)(transposeG(g))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indegree)  #133 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #140 (line in Coconut source)
_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #140 (line in Coconut source)

def graphFromEdges(  #140 (line in Coconut source)
    entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut_typevar_K_0, T.List[_coconut_typevar_K_0]])]) -> (  #141 (line in Coconut source)
    _coconut.typing.Tuple[Array[T.List[int]], _coconut.typing.Callable[[int], (_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut_typevar_K_0, T.List[_coconut_typevar_K_0]])], _coconut.typing.Callable[[_coconut_typevar_K_0], Maybe[int]]]):  #142 (line in Coconut source)
    """
    graphFromEdges :: Ord key => [(node, key, [key])] -> (Graph, Vertex -> (node, key, [key]), key -> Maybe Vertex)
    -- each entry is a node, its key, and the keys of its successors;
    --  vertices are numbered in key order, and successor keys that aren't
    --  in the list are dropped
    """  #148 (line in Coconut source)
    table = (tuple)(sorted(entries, key=(lambda entry: entry[1])))  # type: ignore  #149 (line in Coconut source)
    vertex_of = {key: v for v, (_, key, _) in enumerate(table)}  #150 (line in Coconut source)
    bnds = (0, len(table) - 1)  #151 (line in Coconut source)
    graph = listArray(  #152 (line in Coconut source)
        bnds, [[vertex_of[k] for k in ks if k in vertex_of] for _, _, ks in table])  #153 (line in Coconut source)
    return (  #155 (line in Coconut source)
        graph,  #156 (line in Coconut source)
        table.__getitem__,  #157 (line in Coconut source)
        (lambda k: Just(vertex_of[k]) if k in vertex_of else nothing))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphFromEdges)  #140 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #162 (line in Coconut source)
_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #162 (line in Coconut source)

def graphFromEdges_(  #162 (line in Coconut source)
    entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_1, _coconut_typevar_K_1, T.List[_coconut_typevar_K_1]])]) -> (  #163 (line in Coconut source)
    _coconut.typing.Tuple[Array[T.List[int]], _coconut.typing.Callable[[int], (_coconut.typing.Tuple[_coconut_typevar_N_1, _coconut_typevar_K_1, T.List[_coconut_typevar_K_1]])]]):  #164 (line in Coconut source)
    """
    graphFromEdges' :: Ord key => [(node, key, [key])] -> (Graph, Vertex -> (node, key, [key]))
    """  #167 (line in Coconut source)
    _coconut_where_g_0, _coconut_where_node_from_vertex_0, _coconut_where___0 = graphFromEdges(entries)  #169 (line in Coconut source)


    # Depth-first search:


    # dfs is two mutually tail-recursive functions over an explicit stack (so
    #  deep graphs don't overflow Python's stack): the path being explored is
    #  nested pairs (innermost first) of (vertex, successors still to visit,
    #  children so far as nested pairs, newest first) frames, and the finished
    #  trees are nested pairs too. Like the ST monad in Haskell's implementation,
    #  the visited set is mutable: Python has no persistent set (frozenset
    #  updates copy).


    #: nested pairs, newest first: () or (newest, the rest)
    return (_coconut_where_g_0, _coconut_where_node_from_vertex_0)  #168 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphFromEdges_)  #162 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    _Trees = _coconut.TypeAliasType("_Trees", '_coconut.typing.Union[(_coconut.typing.Tuple[Node[int], _Trees]), Unit]')  # type: _coconut.typing.TypeAlias  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    _Trees = _coconut_type_alias('_Trees', '_coconut.typing.Union[(_coconut.typing.Tuple[Node[int], _Trees]), Unit]', _coconut.globals())  #185 (line in Coconut source)

if TYPE_CHECKING:  #186 (line in Coconut source)
    _Path = _coconut.TypeAliasType("_Path", '_coconut.typing.Union[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, T.Iterator[int], _Trees]), _Path]), Unit]')  # type: _coconut.typing.TypeAlias  #186 (line in Coconut source)
else:  #186 (line in Coconut source)
    _Path = _coconut_type_alias('_Path', '_coconut.typing.Union[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, T.Iterator[int], _Trees]), _Path]), Unit]', _coconut.globals())  #186 (line in Coconut source)



def _visit(visited: T.Set[int], v: int) -> T.Set[int]:  #189 (line in Coconut source)
    visited.add(v)  # NOQA (the local visited set)  #190 (line in Coconut source)
    return visited  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_visit)  #189 (line in Coconut source)


def _unpairs(pairs: _Trees) -> T.List[Node[int]]:  #194 (line in Coconut source)
    """The items of nested pairs that hold them newest first, oldest first."""  #195 (line in Coconut source)
    return (  #196 (line in Coconut source)
        (list)(  #200 (line in Coconut source)
        (reversed)(  #199 (line in Coconut source)
        (list)(  #198 (line in Coconut source)
        unfold(lambda p: p or None, pairs)))))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unpairs)  #194 (line in Coconut source)


if TYPE_CHECKING:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    def _dfs(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], path: _Path, forest: _Trees) -> T.List[Node[int]]:  #204 (line in Coconut source)
        """Explores the next successor of the innermost vertex on the path, or finishes that vertex."""  #204 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #204 (line in Coconut source)
            if _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 0:  #204 (line in Coconut source)
                pass  #204 (line in Coconut source)
            elif _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 2:  #204 (line in Coconut source)
                _coconut.match_unhandled(path)  #204 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = path[0]  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #204 (line in Coconut source)
                    pass  #204 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #204 (line in Coconut source)
            else:  #204 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(path, path if not _coconut.isinstance(path, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #204 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 0:  #216 (line in Coconut source)
            root = next((r for r in roots if r not in visited), None)  #217 (line in Coconut source)
            return (  #218 (line in Coconut source)
                _unpairs(forest) if root is None  #219 (line in Coconut source)
                else _dfs(  #220 (line in Coconut source)
                    g,  #221 (line in Coconut source)
                    _visit(visited, root),  #222 (line in Coconut source)
                    roots,  #223 (line in Coconut source)
                    ((root, iter(index(g, root)), ()), ()),  #224 (line in Coconut source)
                    forest))  #225 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 2 and _coconut.bool():  #228 (line in Coconut source)
            _coconut_case_item_0 = path[0]  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #228 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 3  #228 (line in Coconut source)
            v = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)
            todo = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)
            children = _coconut_case_item_0[2]  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)
            rest = path[1]  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)
            _coconut_case_path_0 = path  #228 (line in Coconut source)
            w = next((u for u in todo if u not in visited), None)  #229 (line in Coconut source)
            return (  #230 (line in Coconut source)
                _dfs(  #231 (line in Coconut source)
                    g, _visit(visited, w), roots, ((w, iter(index(g, w)), ()), _coconut_case_path_0), forest)  #232 (line in Coconut source)
                if w is not None  #234 (line in Coconut source)
                else _finished(g, visited, roots, Node(v, _unpairs(children)), rest, forest))  #235 (line in Coconut source)


        raise _coconut.NotImplementedError  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    @_coconut_match_params('0 g, visited, roots, path, forest', {"g": 'Array[T.List[int]]', "visited": 'T.Set[int]', "roots": 'T.Iterator[int]', "path": '_Path', "forest": '_Trees', "return": 'T.List[Node[int]]'})  #204 (line in Coconut source)
    def _dfs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)
        """Explores the next successor of the innermost vertex on the path, or finishes that vertex."""  #204 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #204 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #204 (line in Coconut source)
        while True:  #204 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #204 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #204 (line in Coconut source)
            # nothing being explored: start a tree at the next unvisited root, if any
            if not _coconut_match_check_3:  #216 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("forest" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #216 (line in Coconut source)
                    _coconut_match_set_name_visited = _coconut_match_args[1]  #216 (line in Coconut source)
                    _coconut_match_set_name_roots = _coconut_match_args[2]  #216 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3]  #216 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("forest")  #216 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 0):  #216 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_19  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_3 = True  #216 (line in Coconut source)
                if _coconut_match_check_3:  #216 (line in Coconut source)
                    g = _coconut_match_set_name_g  #216 (line in Coconut source)
                    visited = _coconut_match_set_name_visited  #216 (line in Coconut source)
                    roots = _coconut_match_set_name_roots  #216 (line in Coconut source)
                    forest = _coconut_match_set_name_forest  #216 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #216 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(g, visited, roots, (), forest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #216 (line in Coconut source)

                    root = next((r for r in roots if r not in visited), None)  #217 (line in Coconut source)
                    if root is None:  #219 (line in Coconut source)
                        return _coconut_tail_call_of(_unpairs)(forest)  #219 (line in Coconut source)
                    try:  #220 (line in Coconut source)
                        _coconut_tre_check_0 = _dfs is _coconut_recursive_func_0  #220 (line in Coconut source)
                    except _coconut.NameError:  #220 (line in Coconut source)
                        _coconut_tre_check_0 = False  #220 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #220 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(g,  #218 (line in Coconut source)
                                _visit(visited, root), roots,  #222 (line in Coconut source)
                                ((root, iter(index(g, root)), ()), ()), forest)  #224 (line in Coconut source)
                        continue  #218 (line in Coconut source)
                    else:  #220 (line in Coconut source)
                        return _coconut_tail_call_of(_dfs)(  #220 (line in Coconut source)
                                g,  #221 (line in Coconut source)
                                _visit(visited, root),  #222 (line in Coconut source)
                                roots,  #223 (line in Coconut source)
                                ((root, iter(index(g, root)), ()), ()),  #224 (line in Coconut source)
                                forest)  #225 (line in Coconut source)


            if not _coconut_match_check_3:  #228 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("visited" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("roots" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("forest" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #228 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("visited")  #228 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("roots")  #228 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #228 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("forest")  #228 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2):  #228 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_20  #228 (line in Coconut source)
                        _coconut_match_set_name_visited = _coconut_match_temp_21  #228 (line in Coconut source)
                        _coconut_match_set_name_roots = _coconut_match_temp_22  #228 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_23  #228 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_23[0]  #228 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_23[1]  #228 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_24  #228 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 3):  #228 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_25[0]  #228 (line in Coconut source)
                            _coconut_match_set_name_todo = _coconut_match_temp_25[1]  #228 (line in Coconut source)
                            _coconut_match_set_name_children = _coconut_match_temp_25[2]  #228 (line in Coconut source)
                            if not _coconut_match_kwargs:  #228 (line in Coconut source)
                                _coconut_match_check_3 = True  #228 (line in Coconut source)
                if _coconut_match_check_3:  #228 (line in Coconut source)
                    g = _coconut_match_set_name_g  #228 (line in Coconut source)
                    visited = _coconut_match_set_name_visited  #228 (line in Coconut source)
                    roots = _coconut_match_set_name_roots  #228 (line in Coconut source)
                    path = _coconut_match_set_name_path  #228 (line in Coconut source)
                    v = _coconut_match_set_name_v  #228 (line in Coconut source)
                    todo = _coconut_match_set_name_todo  #228 (line in Coconut source)
                    children = _coconut_match_set_name_children  #228 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #228 (line in Coconut source)
                    forest = _coconut_match_set_name_forest  #228 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #228 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(g, visited, roots, ((v, todo, children), rest) as path, forest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)

                    w = next((u for u in todo if u not in visited), None)  #229 (line in Coconut source)
                    if w is not None:  #234 (line in Coconut source)
                        try:  #231 (line in Coconut source)
                            _coconut_tre_check_0 = _dfs is _coconut_recursive_func_0  #231 (line in Coconut source)
                        except _coconut.NameError:  #231 (line in Coconut source)
                            _coconut_tre_check_0 = False  #231 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #231 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #230 (line in Coconut source)
                                    g, _visit(visited, w), roots, ((w, iter(index(g, w)), ()), path), forest)  #232 (line in Coconut source)
                            continue  #230 (line in Coconut source)
                        else:  #231 (line in Coconut source)
                            return _coconut_tail_call_of(_dfs)(  #231 (line in Coconut source)
                                    g, _visit(visited, w), roots, ((w, iter(index(g, w)), ()), path), forest)  #232 (line in Coconut source)
                    return _coconut_tail_call_of(_finished)(g, visited, roots, Node(v, _unpairs(children)), rest, forest)  #235 (line in Coconut source)



            if _coconut_match_check_3 is False:  #204 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _dfs', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)
            return None  #204 (line in Coconut source)

    _coconut_recursive_func_0 = _dfs  #204 (line in Coconut source)



if TYPE_CHECKING:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    def _finished(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], tree: Node[int], path: _Path, forest: _Trees) -> T.List[Node[int]]:  #239 (line in Coconut source)
        """Adds a finished tree to its parent's children, or to the forest if it's a root's."""  #239 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #239 (line in Coconut source)
            if _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 0:  #239 (line in Coconut source)
                pass  #239 (line in Coconut source)
            elif _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 2:  #239 (line in Coconut source)
                _coconut.match_unhandled(path)  #239 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = path[0]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3:  #239 (line in Coconut source)
                    pass  #239 (line in Coconut source)
                else:  #239 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #239 (line in Coconut source)
            else:  #239 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(path, path if not _coconut.isinstance(path, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #239 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 2 and _coconut.bool():  #251 (line in Coconut source)
            _coconut_case_item_1 = path[0]  # pyright: ignore[reportGeneralTypeIssues]  #251 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #251 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 3  #251 (line in Coconut source)
            u = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #251 (line in Coconut source)
            todo = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #251 (line in Coconut source)
            siblings = _coconut_case_item_1[2]  # pyright: ignore[reportGeneralTypeIssues]  #251 (line in Coconut source)
            outer = path[1]  # pyright: ignore[reportGeneralTypeIssues]  #251 (line in Coconut source)
            return _dfs(g, visited, roots, ((u, todo, (tree, siblings)), outer), forest)  #252 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 0:  #253 (line in Coconut source)
            return _dfs(  #253 (line in Coconut source)
                g, visited, roots, (), (tree, forest))  #254 (line in Coconut source)


        raise _coconut.NotImplementedError  #239 (line in Coconut source)
else:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    @_coconut_match_params('5 g, visited, roots, tree, path, forest', {"g": 'Array[T.List[int]]', "visited": 'T.Set[int]', "roots": 'T.Iterator[int]', "tree": 'Node[int]', "path": '_Path', "forest": '_Trees', "return": 'T.List[Node[int]]'})  #239 (line in Coconut source)
    def _finished(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)
        """Adds a finished tree to its parent's children, or to the forest if it's a root's."""  #239 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #239 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #239 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #239 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #239 (line in Coconut source)
        if not _coconut_match_check_4:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("forest" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #251 (line in Coconut source)
                _coconut_match_set_name_visited = _coconut_match_args[1]  #251 (line in Coconut source)
                _coconut_match_set_name_roots = _coconut_match_args[2]  #251 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_args[3]  #251 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[4]  #251 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("forest")  #251 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2):  #251 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_26[0]  #251 (line in Coconut source)
                    _coconut_match_set_name_outer = _coconut_match_temp_26[1]  #251 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_match_temp_27  #251 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 3):  #251 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_28[0]  #251 (line in Coconut source)
                        _coconut_match_set_name_todo = _coconut_match_temp_28[1]  #251 (line in Coconut source)
                        _coconut_match_set_name_siblings = _coconut_match_temp_28[2]  #251 (line in Coconut source)
                        if not _coconut_match_kwargs:  #251 (line in Coconut source)
                            _coconut_match_check_4 = True  #251 (line in Coconut source)
            if _coconut_match_check_4:  #251 (line in Coconut source)
                g = _coconut_match_set_name_g  #251 (line in Coconut source)
                visited = _coconut_match_set_name_visited  #251 (line in Coconut source)
                roots = _coconut_match_set_name_roots  #251 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #251 (line in Coconut source)
                u = _coconut_match_set_name_u  #251 (line in Coconut source)
                todo = _coconut_match_set_name_todo  #251 (line in Coconut source)
                siblings = _coconut_match_set_name_siblings  #251 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #251 (line in Coconut source)
                forest = _coconut_match_set_name_forest  #251 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #251 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(g, visited, roots, tree, ((u, todo, siblings), outer), forest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #251 (line in Coconut source)

                return _coconut_tail_call_of(_dfs)(g, visited, roots, ((u, todo, (tree, siblings)), outer), forest)  #252 (line in Coconut source)

        if not _coconut_match_check_4:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #253 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("forest" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #253 (line in Coconut source)
                _coconut_match_set_name_visited = _coconut_match_args[1]  #253 (line in Coconut source)
                _coconut_match_set_name_roots = _coconut_match_args[2]  #253 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_args[3]  #253 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[4]  #253 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("forest")  #253 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 0):  #253 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_match_temp_30  #253 (line in Coconut source)
                    if not _coconut_match_kwargs:  #253 (line in Coconut source)
                        _coconut_match_check_4 = True  #253 (line in Coconut source)
            if _coconut_match_check_4:  #253 (line in Coconut source)
                g = _coconut_match_set_name_g  #253 (line in Coconut source)
                visited = _coconut_match_set_name_visited  #253 (line in Coconut source)
                roots = _coconut_match_set_name_roots  #253 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #253 (line in Coconut source)
                forest = _coconut_match_set_name_forest  #253 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #253 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(g, visited, roots, tree, (), forest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #253 (line in Coconut source)

                return _coconut_tail_call_of(_dfs)(  #253 (line in Coconut source)
                    g, visited, roots, (), (tree, forest))  #254 (line in Coconut source)



        if _coconut_match_check_4 is False:  #239 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished', _coconut_match_args, _coconut_match_kwargs)  #239 (line in Coconut source)




@_coconut_tco  #258 (line in Coconut source)
def dfs(g: Array[T.List[int]], roots: _coconut.typing.Iterable[int]) -> T.List[Node[int]]:  #258 (line in Coconut source)
    """
    dfs :: Graph -> [Vertex] -> [Tree Vertex]
    -- the spanning forest of the vertices reachable from roots, visiting
    --  roots and successors in order
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(_dfs)(g, set(), iter(roots), (), ())  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfs)  #258 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def dff(g: Array[T.List[int]]) -> T.List[Node[int]]:  #267 (line in Coconut source)
    """
    dff :: Graph -> [Tree Vertex]
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(dfs)(g, vertices(g))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dff)  #267 (line in Coconut source)


def postOrd(g: Array[T.List[int]]) -> T.List[int]:  #274 (line in Coconut source)
    """
    postOrd :: Graph -> [Vertex]
    """  #277 (line in Coconut source)
    return [t.rootLabel for tree in dff(g) for t in postorder(tree)]  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postOrd)  #274 (line in Coconut source)


def topSort(g: Array[T.List[int]]) -> T.List[int]:  #281 (line in Coconut source)
    """
    topSort :: Graph -> [Vertex]
    -- every vertex comes before its successors (if the graph is acyclic)
    """  #285 (line in Coconut source)
    return postOrd(g)[::-1]  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topSort)  #281 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def reverseTopSort(g: Array[T.List[int]]) -> T.List[int]:  #289 (line in Coconut source)
    """
    reverseTopSort :: Graph -> [Vertex]
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(postOrd)(g)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseTopSort)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def components(g: Array[T.List[int]]) -> T.List[Node[int]]:  #296 (line in Coconut source)
    """
    components :: Graph -> [Tree Vertex]
    -- the connected components, ignoring edge directions
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(dff)(buildG(bounds(g), edges(g) + [(w, v) for v, w in edges(g)]))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(components)  #296 (line in Coconut source)


def bcc(g: Array[T.List[int]]) -> T.List[Node[T.List[int]]]:  #304 (line in Coconut source)
    """
    bcc :: Graph -> [Tree [Vertex]]
    -- the biconnected components of an undirected graph (one with an edge
    --  each way): the vertices of each, in trees where a component is
    --  below the one it shares a vertex with
    """  #310 (line in Coconut source)
    _coconut_where_forest_0 = dff(g)  #316 (line in Coconut source)
    _coconut_where_number_0 = {  #317 (line in Coconut source)
        t.rootLabel: n  #318 (line in Coconut source)
        for n, t in enumerate((t for root in _coconut_where_forest_0 for t in preorder(root)))}  #319 (line in Coconut source)


    #: how far up the search tree a subtree's edges reach, the vertices of it
    #:  that are in the same component as its parent, and the components below that
    return [  #311 (line in Coconut source)
        Node([root.rootLabel, *vs], comps)  #312 (line in Coconut source)
        for root in  #313 (line in Coconut source)
        _coconut_where_forest_0 for _, vs, comps in map(_coconut_partial(foldTree, _coconut_partial(_bicomponents, g, _coconut_where_number_0)), root.subForest)]  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bcc)  #304 (line in Coconut source)


if TYPE_CHECKING:  #325 (line in Coconut source)
    _Bicomp = _coconut.TypeAliasType("_Bicomp", '(_coconut.typing.Tuple[int, T.List[int], T.List[Node[T.List[int]]]])')  # type: _coconut.typing.TypeAlias  #325 (line in Coconut source)
else:  #325 (line in Coconut source)
    _Bicomp = _coconut_type_alias('_Bicomp', '(_coconut.typing.Tuple[int, T.List[int], T.List[Node[T.List[int]]]])', _coconut.globals())  #325 (line in Coconut source)



def _bicomponents(  #328 (line in Coconut source)
    g: Array[T.List[int]],  #329 (line in Coconut source)
    number: T.Dict[int, int],  #330 (line in Coconut source)
    v: int,  #331 (line in Coconut source)
    children: T.List[_Bicomp]  #332 (line in Coconut source)
    ) -> _Bicomp:  #333 (line in Coconut source)
    _coconut_where_here_0 = number[v]  #335 (line in Coconut source)
    _coconut_where_low_0 = min(  #336 (line in Coconut source)
        [_coconut_where_here_0,]  #337 (line in Coconut source)
        + [number[w] for w in index(g, v)]  #338 (line in Coconut source)
        + [child_low for child_low, _, _ in children])  #339 (line in Coconut source)
    _coconut_where_above_0 = [w for child_low, ws, _ in children if child_low < _coconut_where_here_0 for w in ws]  #341 (line in Coconut source)
    _coconut_where_below_0 = [  #342 (line in Coconut source)
        comp  #343 (line in Coconut source)
        for child_low, ws, comps in children  #344 (line in Coconut source)
        for comp in (comps if child_low < _coconut_where_here_0 else [Node([v,] + ws, comps),])]  #345 (line in Coconut source)


    return (_coconut_where_low_0, [v,] + _coconut_where_above_0, _coconut_where_below_0)  #334 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bicomponents)  #328 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def scc(g: Array[T.List[int]]) -> T.List[Node[int]]:  #349 (line in Coconut source)
    """
    scc :: Graph -> [Tree Vertex]
    -- the strongly connected components, in reverse topological order
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(dfs)(g, (reversed)(reverseTopSort(transposeG(g))))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scc)  #349 (line in Coconut source)


def reachable(g: Array[T.List[int]], v: int) -> T.List[int]:  #357 (line in Coconut source)
    """
    reachable :: Graph -> Vertex -> [Vertex]
    """  #360 (line in Coconut source)
    return [x for t in dfs(g, [v,]) for x in flatten(t)]  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachable)  #357 (line in Coconut source)


def path(g: Array[T.List[int]], v: int, w: int) -> bool:  #364 (line in Coconut source)
    """
    path :: Graph -> Vertex -> Vertex -> Bool
    """  #367 (line in Coconut source)
    return w in reachable(g, v)  #368 (line in Coconut source)


# Strongly connected components of keyed nodes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #364 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #374 (line in Coconut source)
_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #374 (line in Coconut source)

def stronglyConnCompR(  #374 (line in Coconut source)
    entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]  #375 (line in Coconut source)
    ) -> T.List[SCC[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]]:  #376 (line in Coconut source)
    """
    stronglyConnCompR :: Ord key => [(node, key, [key])] -> [SCC (node, key, [key])]
    -- the strongly connected components, in reverse topological order
    --  (each component comes after every component it depends on)
    """  #381 (line in Coconut source)
    items = list(entries)  #382 (line in Coconut source)
    if not items:  #383 (line in Coconut source)
        return []  #384 (line in Coconut source)
    g, node_from_vertex, _ = graphFromEdges(items)  #385 (line in Coconut source)

    def decode(t: Node[int]) -> SCC[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]:  #387 (line in Coconut source)
        v = t.rootLabel  #388 (line in Coconut source)
        if t.subForest or v in index(g, v):  #389 (line in Coconut source)
            return CyclicSCC([node_from_vertex(x) for x in flatten(t)])  #390 (line in Coconut source)
        return AcyclicSCC(node_from_vertex(v))  #391 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode, None, lambda: {"Node": lambda: Node, "int": lambda: int, "SCC": lambda: SCC, "_coconut": lambda: _coconut, "_coconut_typevar_N_2": lambda: _coconut_typevar_N_2, "_coconut_typevar_K_2": lambda: _coconut_typevar_K_2, "T": lambda: T})  #387 (line in Coconut source)


    return [decode(t) for t in scc(g)]  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stronglyConnCompR)  #374 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #396 (line in Coconut source)
_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #396 (line in Coconut source)

def stronglyConnComp(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_3, _coconut_typevar_K_3, T.List[_coconut_typevar_K_3]])]) -> T.List[SCC[_coconut_typevar_N_3]]:  #396 (line in Coconut source)
    """
    stronglyConnComp :: Ord key => [(node, key, [key])] -> [SCC node]
    """  #399 (line in Coconut source)
    return [T.cast(SCC[_coconut_typevar_N_3], fmap(_coconut.operator.itemgetter((0)), c)) for c in stronglyConnCompR(entries)]  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stronglyConnComp)  #396 (line in Coconut source)


__all__ = [  #403 (line in Coconut source)
    "Vertex",  #404 (line in Coconut source)
    "Edge",  #405 (line in Coconut source)
    "Bounds",  #406 (line in Coconut source)
    "Graph",  #407 (line in Coconut source)
    "Table",  #408 (line in Coconut source)
    "SCC",  #409 (line in Coconut source)
    "AcyclicSCC",  #410 (line in Coconut source)
    "CyclicSCC",  #411 (line in Coconut source)
    "flattenSCC",  #412 (line in Coconut source)
    "flattenSCCs",  #413 (line in Coconut source)
    "vertices",  #414 (line in Coconut source)
    "edges",  #415 (line in Coconut source)
    "buildG",  #416 (line in Coconut source)
    "transposeG",  #417 (line in Coconut source)
    "outdegree",  #418 (line in Coconut source)
    "indegree",  #419 (line in Coconut source)
    "graphFromEdges",  #420 (line in Coconut source)
    "graphFromEdges_",  #421 (line in Coconut source)
    "dfs",  #422 (line in Coconut source)
    "dff",  #423 (line in Coconut source)
    "postOrd",  #424 (line in Coconut source)
    "topSort",  #425 (line in Coconut source)
    "reverseTopSort",  #426 (line in Coconut source)
    "components",  #427 (line in Coconut source)
    "scc",  #428 (line in Coconut source)
    "reachable",  #429 (line in Coconut source)
    "path",  #430 (line in Coconut source)
    "stronglyConnCompR",  #431 (line in Coconut source)
    "stronglyConnComp",  #432 (line in Coconut source)
    "NECyclicSCC",  #433 (line in Coconut source)
    "flattenSCC1",  #434 (line in Coconut source)
    "bcc",  #435 (line in Coconut source)
    "Tree",  #436 (line in Coconut source)
    "Forest",  #437 (line in Coconut source)
    "Node",  #438 (line in Coconut source)
    "rootLabel",  #439 (line in Coconut source)
    "subForest",  #440 (line in Coconut source)
    "foldTree"]  #441 (line in Coconut source)
