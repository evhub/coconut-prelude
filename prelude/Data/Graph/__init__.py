#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe05ddeae

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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
from prelude.Data.Tree import Node  #23 (line in Coconut source)
from prelude.Data.Tree import Tree  #23 (line in Coconut source)
from prelude.Data.Tree import Forest  #23 (line in Coconut source)
from prelude.Data.Tree import rootLabel  #23 (line in Coconut source)
from prelude.Data.Tree import subForest  #23 (line in Coconut source)
from prelude.Data.Tree import foldTree  #23 (line in Coconut source)
from prelude.Data.Tree import flatten  #23 (line in Coconut source)
from prelude.Data.Tree import preorder  #23 (line in Coconut source)
from prelude.Data.Tree import postorder  #23 (line in Coconut source)


Vertex = int  #36 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    Edge = _coconut.TypeAliasType("Edge", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    Edge = _coconut_type_alias('Edge', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #37 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    Bounds = _coconut.TypeAliasType("Bounds", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    Bounds = _coconut_type_alias('Bounds', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #38 (line in Coconut source)

Graph = Array  #39 (line in Coconut source)
Table = Array  #40 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #58 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_SCC: 'SCC[_coconut.typing.Any]'  #43 (line in Coconut source)
class _coconut_union_SCC(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
    """
    data SCC vertex = AcyclicSCC vertex | CyclicSCC [vertex]
    -- a strongly connected component: a vertex with no edge to itself, or
    --  a list of mutually reachable vertices
    """  #48 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    if TYPE_CHECKING:  #43 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SCC[_coconut.typing.Any]], ...]]'  #43 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SCC[_coconut.typing.Any]]]'  #43 (line in Coconut source)
    else:  #43 (line in Coconut source)
        _coconut_union_variants = ('AcyclicSCC', 'CyclicSCC')  #43 (line in Coconut source)

    if TYPE_CHECKING:  #53 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #53 (line in Coconut source)
                if _coconut.isinstance(self, AcyclicSCC) or _coconut.isinstance(self, CyclicSCC):  #53 (line in Coconut source)
                    pass  #53 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #53 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC):  #55 (line in Coconut source)
                v = self.vertex  #55 (line in Coconut source)
                return [v,]  #55 (line in Coconut source)
            if _coconut.isinstance(self, CyclicSCC):  #56 (line in Coconut source)
                vs = self.vertices  #56 (line in Coconut source)
                return list(vs)  #56 (line in Coconut source)

            raise _coconut.NotImplementedError  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #53 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #53 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #53 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #53 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
            if not _coconut_match_check_0:  #55 (line in Coconut source)
                if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, AcyclicSCC):  #55 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is AcyclicSCC and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, AcyclicSCC, 'AcyclicSCC', 1)  #55 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #55 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_1[0]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    v = _coconut_match_set_name_v  #55 (line in Coconut source)

                    return [v,]  #55 (line in Coconut source)

            if not _coconut_match_check_0:  #56 (line in Coconut source)
                if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #56 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, CyclicSCC):  #56 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is CyclicSCC and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, CyclicSCC, 'CyclicSCC', 1)  #56 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #56 (line in Coconut source)
                            _coconut_match_set_name_vs = _coconut_match_temp_3[0]  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    vs = _coconut_match_set_name_vs  #56 (line in Coconut source)

                    return list(vs)  #56 (line in Coconut source)


            if _coconut_match_check_0 is False:  #53 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)




    if TYPE_CHECKING:  #58 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> SCC[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #58 (line in Coconut source)
                if _coconut.isinstance(self, AcyclicSCC) or _coconut.isinstance(self, CyclicSCC):  #58 (line in Coconut source)
                    pass  #58 (line in Coconut source)
                else:  #58 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #58 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC):  #60 (line in Coconut source)
                _coconut_case_v_0 = self.vertex  #60 (line in Coconut source)
                return AcyclicSCC(func(_coconut_case_v_0))  #60 (line in Coconut source)
            if _coconut.isinstance(self, CyclicSCC):  #61 (line in Coconut source)
                vs = self.vertices  #61 (line in Coconut source)
                return CyclicSCC([func(v) for v in vs])  #61 (line in Coconut source)

            raise _coconut.NotImplementedError  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #58 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #58 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #58 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #58 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #58 (line in Coconut source)
            if not _coconut_match_check_1:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #60 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #60 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, AcyclicSCC):  #60 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is AcyclicSCC and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, AcyclicSCC, 'AcyclicSCC', 1)  #60 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5  #60 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #60 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_6[0]  #60 (line in Coconut source)
                            if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                _coconut_match_check_1 = True  #60 (line in Coconut source)
                if _coconut_match_check_1:  #60 (line in Coconut source)
                    v = _coconut_match_set_name_v  #60 (line in Coconut source)
                    func = _coconut_match_set_name_func  #60 (line in Coconut source)

                    return AcyclicSCC(func(v))  #60 (line in Coconut source)

            if not _coconut_match_check_1:  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #61 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #61 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, CyclicSCC):  #61 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is CyclicSCC and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, CyclicSCC, 'CyclicSCC', 1)  #61 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8  #61 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #61 (line in Coconut source)
                            _coconut_match_set_name_vs = _coconut_match_temp_9[0]  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_1 = True  #61 (line in Coconut source)
                if _coconut_match_check_1:  #61 (line in Coconut source)
                    vs = _coconut_match_set_name_vs  #61 (line in Coconut source)
                    func = _coconut_match_set_name_func  #61 (line in Coconut source)

                    return CyclicSCC([func(v) for v in vs])  #61 (line in Coconut source)


            if _coconut_match_check_1 is False:  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)




    if TYPE_CHECKING:  #63 (line in Coconut source)
        @_coconut_tco  #63 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #63 (line in Coconut source)
                if _coconut.isinstance(self, AcyclicSCC) or _coconut.isinstance(self, CyclicSCC):  #63 (line in Coconut source)
                    pass  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #63 (line in Coconut source)
            if _coconut.isinstance(self, AcyclicSCC):  #65 (line in Coconut source)
                v = self.vertex  #65 (line in Coconut source)
                return fmap(AcyclicSCC, func(v))  #65 (line in Coconut source)
            if _coconut.isinstance(self, CyclicSCC):  #66 (line in Coconut source)
                vs = self.vertices  #66 (line in Coconut source)
                return fmap(CyclicSCC, traverse(func, list(vs)))  #66 (line in Coconut source)


            raise _coconut.NotImplementedError  #63 (line in Coconut source)
    else:  #63 (line in Coconut source)
        @_coconut_tco  #63 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #63 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #63 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #63 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #63 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #63 (line in Coconut source)
            if not _coconut_match_check_2:  #65 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #65 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #65 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, AcyclicSCC):  #65 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is AcyclicSCC and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, AcyclicSCC, 'AcyclicSCC', 1)  #65 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_11  #65 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #65 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_12[0]  #65 (line in Coconut source)
                            if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                _coconut_match_check_2 = True  #65 (line in Coconut source)
                if _coconut_match_check_2:  #65 (line in Coconut source)
                    v = _coconut_match_set_name_v  #65 (line in Coconut source)
                    func = _coconut_match_set_name_func  #65 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(AcyclicSCC, func(v))  #65 (line in Coconut source)

            if not _coconut_match_check_2:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #66 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #66 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, CyclicSCC):  #66 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is CyclicSCC and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, CyclicSCC, 'CyclicSCC', 1)  #66 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_14  #66 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #66 (line in Coconut source)
                            _coconut_match_set_name_vs = _coconut_match_temp_15[0]  #66 (line in Coconut source)
                            if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                _coconut_match_check_2 = True  #66 (line in Coconut source)
                if _coconut_match_check_2:  #66 (line in Coconut source)
                    vs = _coconut_match_set_name_vs  #66 (line in Coconut source)
                    func = _coconut_match_set_name_func  #66 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(CyclicSCC, traverse(func, list(vs)))  #66 (line in Coconut source)



            if _coconut_match_check_2 is False:  #63 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SCC = _coconut.class_named(_coconut_py_str('SCC'))(_coconut_union_SCC)  #43 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_AcyclicSCC(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __match_args__ = ('vertex',)  #49 (line in Coconut source)
        def __new__(cls, vertex: '_coconut_typevar_A_0'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def vertex(self) -> '_coconut_typevar_A_0':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_AcyclicSCC(_coconut.NamedTuple("AcyclicSCC", [("vertex", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
class AcyclicSCC(_coconut_union_SCC[_coconut_typevar_A_0], _coconut_data_fields_AcyclicSCC[_coconut_typevar_A_0], _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('vertex',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        vertex: _coconut_typevar_A_0  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vertex,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vertex',))  #49 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    class _coconut_data_fields_CyclicSCC(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __match_args__ = ('vertices',)  #50 (line in Coconut source)
        def __new__(cls, vertices: '_coconut.typing.Sequence[_coconut_typevar_A_0]'):  #50 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def vertices(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    class _coconut_data_fields_CyclicSCC(_coconut.NamedTuple("CyclicSCC", [("vertices", '_coconut.typing.Sequence[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __slots__ = ()  #50 (line in Coconut source)
class CyclicSCC(_coconut_union_SCC[_coconut_typevar_A_0], _coconut_data_fields_CyclicSCC[_coconut_typevar_A_0], _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('vertices',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        vertices: _coconut.typing.Sequence[_coconut_typevar_A_0]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vertices,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vertices',))  #50 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    SCC: _coconut.typing.TypeAlias = _coconut.typing.Union[AcyclicSCC[_coconut_typevar_A_0], CyclicSCC[_coconut_typevar_A_0]]  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _coconut_union_SCC.__union_variants__ = (AcyclicSCC, CyclicSCC)  #43 (line in Coconut source)
    _coconut_union_SCC.__union__ = _coconut_union_SCC  #43 (line in Coconut source)
    SCC = _coconut_union_SCC  #43 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #69 (line in Coconut source)

def flattenSCC(scc: SCC[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_A_1]:  #69 (line in Coconut source)
    """
    flattenSCC :: SCC vertex -> [vertex]
    """  #72 (line in Coconut source)
    _coconut_case_match_to_0 = scc  #73 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #74 (line in Coconut source)
        _coconut_match_set_name_v = _coconut.unmatched  #74 (line in Coconut source)
        v = _coconut.unmatched  #74 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, AcyclicSCC):  #74 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is AcyclicSCC and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, AcyclicSCC, 'AcyclicSCC', 1)  #74 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #74 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_match_temp_16[0]  #74 (line in Coconut source)
            _coconut_case_match_check_0 = True  #74 (line in Coconut source)
    if _coconut_case_match_check_0:  #74 (line in Coconut source)
        v = _coconut_match_set_name_v  #74 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
        return [v,]  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
            _coconut_match_set_name_vs = _coconut.unmatched  #76 (line in Coconut source)
            vs = _coconut.unmatched  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, CyclicSCC):  #76 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is CyclicSCC and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, CyclicSCC, 'CyclicSCC', 1)  #76 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #76 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_match_temp_17[0]  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_0:  #76 (line in Coconut source)
            vs = _coconut_match_set_name_vs  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
            return list(vs)  #77 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #73 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, AcyclicSCC) or _coconut.isinstance(_coconut_case_match_to_0, CyclicSCC):  #73 (line in Coconut source)
                _coconut.match_already_handled()  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #73 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #73 (line in Coconut source)
            assert not _coconut.isinstance(scc, (AcyclicSCC, CyclicSCC))  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenSCC)  #69 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def flattenSCC1(scc: SCC[_coconut_typevar_A_2]) -> NonEmpty[_coconut_typevar_A_2]:  #80 (line in Coconut source)
    """
    flattenSCC1 :: SCC vertex -> NonEmpty vertex
    """  #83 (line in Coconut source)
    _coconut_where_vs_0 = flattenSCC(scc)  #85 (line in Coconut source)


    return _coconut_tail_call_of(NonEmpty)(_coconut_where_vs_0[0], _coconut_where_vs_0[1:])  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenSCC1)  #80 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #88 (line in Coconut source)

def NECyclicSCC(vs: NonEmpty[_coconut_typevar_A_3]) -> SCC[_coconut_typevar_A_3]:  #88 (line in Coconut source)
    """
    NECyclicSCC :: NonEmpty vertex -> SCC vertex
    -- CyclicSCC, from a NonEmpty (which newer versions of containers use)
    """  #92 (line in Coconut source)
    return CyclicSCC([vs.head, *vs.tail])  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(NECyclicSCC)  #88 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #96 (line in Coconut source)

def flattenSCCs(sccs: _coconut.typing.Iterable[SCC[_coconut_typevar_A_4]]) -> T.List[_coconut_typevar_A_4]:  #96 (line in Coconut source)
    """
    flattenSCCs :: [SCC a] -> [a]
    """  #99 (line in Coconut source)
    return [v for scc in sccs for v in flattenSCC(scc)]  #100 (line in Coconut source)


# Building graphs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenSCCs)  #96 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def vertices(g: Array[T.List[int]]) -> T.List[int]:  #106 (line in Coconut source)
    """
    vertices :: Graph -> [Vertex]
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(indices)(g)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #106 (line in Coconut source)


def edges(g: Array[T.List[int]]) -> T.List[Edge]:  #113 (line in Coconut source)
    """
    edges :: Graph -> [Edge]
    """  #116 (line in Coconut source)
    return [(v, w) for v, ws in assocs(g) for w in ws]  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def buildG(bnds: Bounds, edges_: _coconut.typing.Iterable[Edge]) -> Array[T.List[int]]:  #120 (line in Coconut source)
    """
    buildG :: Bounds -> [Edge] -> Graph
    -- each vertex's successors are listed in the order of the edges
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(accumArray)(lambda ws, w: ws + [w,], [], bnds, edges_)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildG)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def transposeG(g: Array[T.List[int]]) -> Array[T.List[int]]:  #128 (line in Coconut source)
    """
    transposeG :: Graph -> Graph
    -- the graph with every edge reversed
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(buildG)(bounds(g), [(w, v) for v, w in edges(g)])  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transposeG)  #128 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def outdegree(g: Array[T.List[int]]) -> Array[int]:  #136 (line in Coconut source)
    """
    outdegree :: Graph -> Array Vertex Int
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(len, g)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outdegree)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def indegree(g: Array[T.List[int]]) -> Array[int]:  #143 (line in Coconut source)
    """
    indegree :: Graph -> Array Vertex Int
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(outdegree)(transposeG(g))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indegree)  #143 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #150 (line in Coconut source)

def graphFromEdges(  #150 (line in Coconut source)
    entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut_typevar_K_0, T.List[_coconut_typevar_K_0]])]) -> (  #151 (line in Coconut source)
    _coconut.typing.Tuple[Array[T.List[int]], _coconut.typing.Callable[[int], (_coconut.typing.Tuple[_coconut_typevar_N_0, _coconut_typevar_K_0, T.List[_coconut_typevar_K_0]])], _coconut.typing.Callable[[_coconut_typevar_K_0], Maybe[int]]]):  #152 (line in Coconut source)
    """
    graphFromEdges :: Ord key => [(node, key, [key])] -> (Graph, Vertex -> (node, key, [key]), key -> Maybe Vertex)
    -- each entry is a node, its key, and the keys of its successors;
    --  vertices are numbered in key order, and successor keys that aren't
    --  in the list are dropped
    """  #158 (line in Coconut source)
    table = (tuple)(sorted(entries, key=_coconut.operator.itemgetter((1))))  # type: ignore  #159 (line in Coconut source)
    vertex_of = {key: v for v, (_, key, _) in enumerate(table)}  #160 (line in Coconut source)
    bnds = (0, len(table) - 1)  #161 (line in Coconut source)
    graph = listArray(  #162 (line in Coconut source)
        bnds, [[vertex_of[k] for k in ks if k in vertex_of] for _, _, ks in table])  #163 (line in Coconut source)
    return (  #165 (line in Coconut source)
        graph,  #166 (line in Coconut source)
        table.__getitem__,  #167 (line in Coconut source)
        (lambda k: Just(vertex_of[k]) if k in vertex_of else nothing))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphFromEdges)  #150 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #172 (line in Coconut source)
_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #172 (line in Coconut source)

def graphFromEdges_(  #172 (line in Coconut source)
    entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_1, _coconut_typevar_K_1, T.List[_coconut_typevar_K_1]])]) -> (  #173 (line in Coconut source)
    _coconut.typing.Tuple[Array[T.List[int]], _coconut.typing.Callable[[int], (_coconut.typing.Tuple[_coconut_typevar_N_1, _coconut_typevar_K_1, T.List[_coconut_typevar_K_1]])]]):  #174 (line in Coconut source)
    """
    graphFromEdges' :: Ord key => [(node, key, [key])] -> (Graph, Vertex -> (node, key, [key]))
    """  #177 (line in Coconut source)
    _coconut_where_g_0, _coconut_where_node_from_vertex_0, _coconut_where___0 = graphFromEdges(entries)  #179 (line in Coconut source)


    # Depth-first search:


    # dfs is two mutually tail-recursive functions over an explicit stack (so
    #  deep graphs don't overflow Python's stack): the path being explored is
    #  nested pairs (innermost first) of (vertex, successors still to visit,
    #  children so far as nested pairs, newest first) frames, and the finished
    #  trees are nested pairs too. Like the ST monad in Haskell's implementation,
    #  the visited set is mutable: Python has no persistent set (frozenset
    #  updates copy).


    #: nested pairs, newest first: () or (newest, the rest)
    return (_coconut_where_g_0, _coconut_where_node_from_vertex_0)  #178 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphFromEdges_)  #172 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    _Trees = _coconut.TypeAliasType("_Trees", '_coconut.typing.Union[(_coconut.typing.Tuple[Node[int], _Trees]), Unit]')  # type: _coconut.typing.TypeAlias  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    _Trees = _coconut_type_alias('_Trees', '_coconut.typing.Union[(_coconut.typing.Tuple[Node[int], _Trees]), Unit]', _coconut.globals())  #195 (line in Coconut source)

if TYPE_CHECKING:  #196 (line in Coconut source)
    _Path = _coconut.TypeAliasType("_Path", '_coconut.typing.Union[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, T.Iterator[int], _Trees]), _Path]), Unit]')  # type: _coconut.typing.TypeAlias  #196 (line in Coconut source)
else:  #196 (line in Coconut source)
    _Path = _coconut_type_alias('_Path', '_coconut.typing.Union[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, T.Iterator[int], _Trees]), _Path]), Unit]', _coconut.globals())  #196 (line in Coconut source)



def _visit(visited: T.Set[int], v: int) -> T.Set[int]:  #199 (line in Coconut source)
    visited.add(v)  # NOQA (the local visited set)  #200 (line in Coconut source)
    return visited  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_visit)  #199 (line in Coconut source)


def _unpairs(pairs: _Trees) -> T.List[Node[int]]:  #204 (line in Coconut source)
    """The items of nested pairs that hold them newest first, oldest first."""  #205 (line in Coconut source)
    return (  #206 (line in Coconut source)
        (list)(  #210 (line in Coconut source)
        (reversed)(  #209 (line in Coconut source)
        (list)(  #208 (line in Coconut source)
        unfold(lambda p: p or None, pairs)))))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unpairs)  #204 (line in Coconut source)


if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def _dfs(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], path: _Path, forest: _Trees) -> T.List[Node[int]]:  #214 (line in Coconut source)
        """Explores the next successor of the innermost vertex on the path, or finishes that vertex."""  #214 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #214 (line in Coconut source)
            if _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 0:  #214 (line in Coconut source)
                pass  #214 (line in Coconut source)
            elif _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 2:  #214 (line in Coconut source)
                _coconut.match_unhandled(path)  #214 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = path[0]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #214 (line in Coconut source)
                    pass  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #214 (line in Coconut source)
            else:  #214 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(path, path if not _coconut.isinstance(path, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #214 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #226 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 0:  #226 (line in Coconut source)
            root = next((r for r in roots if r not in visited), None)  #227 (line in Coconut source)
            return (  #228 (line in Coconut source)
                _unpairs(forest) if root is None  #229 (line in Coconut source)
                else _dfs(  #230 (line in Coconut source)
                    g,  #231 (line in Coconut source)
                    _visit(visited, root),  #232 (line in Coconut source)
                    roots,  #233 (line in Coconut source)
                    ((root, iter(index(g, root)), ()), ()),  #234 (line in Coconut source)
                    forest))  #235 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #238 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 2 and _coconut.bool():  #238 (line in Coconut source)
            _coconut_case_item_0 = path[0]  # pyright: ignore[reportGeneralTypeIssues]  #238 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #238 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 3  #238 (line in Coconut source)
            v = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #238 (line in Coconut source)
            todo = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #238 (line in Coconut source)
            children = _coconut_case_item_0[2]  # pyright: ignore[reportGeneralTypeIssues]  #238 (line in Coconut source)
            rest = path[1]  # pyright: ignore[reportGeneralTypeIssues]  #238 (line in Coconut source)
            _coconut_case_path_0 = path  #238 (line in Coconut source)
            w = next((u for u in todo if u not in visited), None)  #239 (line in Coconut source)
            return (  #240 (line in Coconut source)
                _dfs(  #241 (line in Coconut source)
                    g, _visit(visited, w), roots, ((w, iter(index(g, w)), ()), _coconut_case_path_0), forest)  #242 (line in Coconut source)
                if w is not None  #244 (line in Coconut source)
                else _finished(g, visited, roots, Node(v, _unpairs(children)), rest, forest))  #245 (line in Coconut source)


        raise _coconut.NotImplementedError  #214 (line in Coconut source)
else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('0 g, visited, roots, path, forest', {"g": 'Array[T.List[int]]', "visited": 'T.Set[int]', "roots": 'T.Iterator[int]', "path": '_Path', "forest": '_Trees', "return": 'T.List[Node[int]]'})  #214 (line in Coconut source)
    def _dfs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
        """Explores the next successor of the innermost vertex on the path, or finishes that vertex."""  #214 (line in Coconut source)
        while True:  #214 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #214 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
            # nothing being explored: start a tree at the next unvisited root, if any
            if not _coconut_match_check_3:  #226 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("forest" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #226 (line in Coconut source)
                    _coconut_match_set_name_visited = _coconut_match_args[1]  #226 (line in Coconut source)
                    _coconut_match_set_name_roots = _coconut_match_args[2]  #226 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3]  #226 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("forest")  #226 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 0):  #226 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_19  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_3 = True  #226 (line in Coconut source)
                if _coconut_match_check_3:  #226 (line in Coconut source)
                    g = _coconut_match_set_name_g  #226 (line in Coconut source)
                    visited = _coconut_match_set_name_visited  #226 (line in Coconut source)
                    roots = _coconut_match_set_name_roots  #226 (line in Coconut source)
                    forest = _coconut_match_set_name_forest  #226 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #226 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(g, visited, roots, (), forest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #226 (line in Coconut source)

                    root = next((r for r in roots if r not in visited), None)  #227 (line in Coconut source)
                    if root is None:  #229 (line in Coconut source)
                        return _coconut_tail_call_of(_unpairs)(forest)  #229 (line in Coconut source)
                    try:  #230 (line in Coconut source)
                        _coconut_tre_check_0 = _dfs is _coconut_recursive_func_0  #230 (line in Coconut source)
                    except _coconut.NameError:  #230 (line in Coconut source)
                        _coconut_tre_check_0 = False  #230 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #230 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (g,  #228 (line in Coconut source)
                                _visit(visited, root), roots,  #232 (line in Coconut source)
                                ((root, iter(index(g, root)), ()), ()), forest,), {}  #234 (line in Coconut source)
                        continue  #228 (line in Coconut source)
                    else:  #230 (line in Coconut source)
                        return _coconut_tail_call_of(_dfs)(  #230 (line in Coconut source)
                                g,  #231 (line in Coconut source)
                                _visit(visited, root),  #232 (line in Coconut source)
                                roots,  #233 (line in Coconut source)
                                ((root, iter(index(g, root)), ()), ()),  #234 (line in Coconut source)
                                forest)  #235 (line in Coconut source)


            if not _coconut_match_check_3:  #238 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #238 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("visited" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("roots" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("forest" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #238 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("visited")  #238 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("roots")  #238 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #238 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("forest")  #238 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 2):  #238 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_20  #238 (line in Coconut source)
                        _coconut_match_set_name_visited = _coconut_match_temp_21  #238 (line in Coconut source)
                        _coconut_match_set_name_roots = _coconut_match_temp_22  #238 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_23  #238 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_23[0]  #238 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_23[1]  #238 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_24  #238 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 3):  #238 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_25[0]  #238 (line in Coconut source)
                            _coconut_match_set_name_todo = _coconut_match_temp_25[1]  #238 (line in Coconut source)
                            _coconut_match_set_name_children = _coconut_match_temp_25[2]  #238 (line in Coconut source)
                            if not _coconut_match_kwargs:  #238 (line in Coconut source)
                                _coconut_match_check_3 = True  #238 (line in Coconut source)
                if _coconut_match_check_3:  #238 (line in Coconut source)
                    g = _coconut_match_set_name_g  #238 (line in Coconut source)
                    visited = _coconut_match_set_name_visited  #238 (line in Coconut source)
                    roots = _coconut_match_set_name_roots  #238 (line in Coconut source)
                    path = _coconut_match_set_name_path  #238 (line in Coconut source)
                    v = _coconut_match_set_name_v  #238 (line in Coconut source)
                    todo = _coconut_match_set_name_todo  #238 (line in Coconut source)
                    children = _coconut_match_set_name_children  #238 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #238 (line in Coconut source)
                    forest = _coconut_match_set_name_forest  #238 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #238 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(g, visited, roots, ((v, todo, children), rest) as path, forest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #238 (line in Coconut source)

                    w = next((u for u in todo if u not in visited), None)  #239 (line in Coconut source)
                    if w is not None:  #244 (line in Coconut source)
                        try:  #241 (line in Coconut source)
                            _coconut_tre_check_0 = _dfs is _coconut_recursive_func_0  #241 (line in Coconut source)
                        except _coconut.NameError:  #241 (line in Coconut source)
                            _coconut_tre_check_0 = False  #241 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #241 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #240 (line in Coconut source)
                                    g, _visit(visited, w), roots, ((w, iter(index(g, w)), ()), path), forest,), {}  #242 (line in Coconut source)
                            continue  #240 (line in Coconut source)
                        else:  #241 (line in Coconut source)
                            return _coconut_tail_call_of(_dfs)(  #241 (line in Coconut source)
                                    g, _visit(visited, w), roots, ((w, iter(index(g, w)), ()), path), forest)  #242 (line in Coconut source)
                    return _coconut_tail_call_of(_finished)(g, visited, roots, Node(v, _unpairs(children)), rest, forest)  #245 (line in Coconut source)



            if _coconut_match_check_3 is False:  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _dfs', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)
            return None  #214 (line in Coconut source)

    _coconut_recursive_func_0 = _dfs  #214 (line in Coconut source)



if TYPE_CHECKING:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    def _finished(g: Array[T.List[int]], visited: T.Set[int], roots: T.Iterator[int], tree: Node[int], path: _Path, forest: _Trees) -> T.List[Node[int]]:  #249 (line in Coconut source)
        """Adds a finished tree to its parent's children, or to the forest if it's a root's."""  #249 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #249 (line in Coconut source)
            if _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 0:  #249 (line in Coconut source)
                pass  #249 (line in Coconut source)
            elif _coconut.isinstance(path, _coconut.tuple) and _coconut.len(path) == 2:  #249 (line in Coconut source)
                _coconut.match_unhandled(path)  #249 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = path[0]  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3:  #249 (line in Coconut source)
                    pass  #249 (line in Coconut source)
                else:  #249 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #249 (line in Coconut source)
            else:  #249 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(path, path if not _coconut.isinstance(path, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #249 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #261 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 2 and _coconut.bool():  #261 (line in Coconut source)
            _coconut_case_item_1 = path[0]  # pyright: ignore[reportGeneralTypeIssues]  #261 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #261 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 3  #261 (line in Coconut source)
            u = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #261 (line in Coconut source)
            todo = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #261 (line in Coconut source)
            siblings = _coconut_case_item_1[2]  # pyright: ignore[reportGeneralTypeIssues]  #261 (line in Coconut source)
            outer = path[1]  # pyright: ignore[reportGeneralTypeIssues]  #261 (line in Coconut source)
            return _dfs(g, visited, roots, ((u, todo, (tree, siblings)), outer), forest)  #262 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #263 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 0:  #263 (line in Coconut source)
            return _dfs(  #263 (line in Coconut source)
                g, visited, roots, (), (tree, forest))  #264 (line in Coconut source)


        raise _coconut.NotImplementedError  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    @_coconut_match_params('5 g, visited, roots, tree, path, forest', {"g": 'Array[T.List[int]]', "visited": 'T.Set[int]', "roots": 'T.Iterator[int]', "tree": 'Node[int]', "path": '_Path', "forest": '_Trees', "return": 'T.List[Node[int]]'})  #249 (line in Coconut source)
    def _finished(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)
        """Adds a finished tree to its parent's children, or to the forest if it's a root's."""  #249 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #249 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #249 (line in Coconut source)
        if not _coconut_match_check_4:  #261 (line in Coconut source)
            if not TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[4]) if (_coconut.isinstance(_coconut_match_args[4], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[4], _coconut.list) or _coconut.isinstance(_coconut_match_args[4], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[4], "ndim", 1) != 0)) else -1) if 5 <= _coconut_match_args_len <= 6 else -1  #261 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #261 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #261 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("forest" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #261 (line in Coconut source)
                    _coconut_match_set_name_visited = _coconut_match_args[1]  #261 (line in Coconut source)
                    _coconut_match_set_name_roots = _coconut_match_args[2]  #261 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_args[3]  #261 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[4]  #261 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("forest")  #261 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 2):  #261 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_26[0]  #261 (line in Coconut source)
                        _coconut_match_set_name_outer = _coconut_match_temp_26[1]  #261 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_27  #261 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 3):  #261 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_28[0]  #261 (line in Coconut source)
                            _coconut_match_set_name_todo = _coconut_match_temp_28[1]  #261 (line in Coconut source)
                            _coconut_match_set_name_siblings = _coconut_match_temp_28[2]  #261 (line in Coconut source)
                            if not _coconut_match_kwargs:  #261 (line in Coconut source)
                                _coconut_match_check_4 = True  #261 (line in Coconut source)
                if _coconut_match_check_4:  #261 (line in Coconut source)
                    g = _coconut_match_set_name_g  #261 (line in Coconut source)
                    visited = _coconut_match_set_name_visited  #261 (line in Coconut source)
                    roots = _coconut_match_set_name_roots  #261 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #261 (line in Coconut source)
                    u = _coconut_match_set_name_u  #261 (line in Coconut source)
                    todo = _coconut_match_set_name_todo  #261 (line in Coconut source)
                    siblings = _coconut_match_set_name_siblings  #261 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #261 (line in Coconut source)
                    forest = _coconut_match_set_name_forest  #261 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #261 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(g, visited, roots, tree, ((u, todo, siblings), outer), forest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #261 (line in Coconut source)

                    return _coconut_tail_call_of(_dfs)(g, visited, roots, ((u, todo, (tree, siblings)), outer), forest)  #262 (line in Coconut source)

        if not _coconut_match_check_4:  #263 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #263 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #263 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("g" not in _coconut_match_kwargs) and ("visited" not in _coconut_match_kwargs) and ("roots" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("forest" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[0]  #263 (line in Coconut source)
                    _coconut_match_set_name_visited = _coconut_match_args[1]  #263 (line in Coconut source)
                    _coconut_match_set_name_roots = _coconut_match_args[2]  #263 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_args[3]  #263 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[4]  #263 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("forest")  #263 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) == 0):  #263 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_30  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_4 = True  #263 (line in Coconut source)
                if _coconut_match_check_4:  #263 (line in Coconut source)
                    g = _coconut_match_set_name_g  #263 (line in Coconut source)
                    visited = _coconut_match_set_name_visited  #263 (line in Coconut source)
                    roots = _coconut_match_set_name_roots  #263 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #263 (line in Coconut source)
                    forest = _coconut_match_set_name_forest  #263 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #263 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(g, visited, roots, tree, (), forest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #263 (line in Coconut source)

                    return _coconut_tail_call_of(_dfs)(  #263 (line in Coconut source)
                        g, visited, roots, (), (tree, forest))  #264 (line in Coconut source)



        if _coconut_match_check_4 is False:  #249 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)




@_coconut_tco  #268 (line in Coconut source)
def dfs(g: Array[T.List[int]], roots: _coconut.typing.Iterable[int]) -> T.List[Node[int]]:  #268 (line in Coconut source)
    """
    dfs :: Graph -> [Vertex] -> [Tree Vertex]
    -- the spanning forest of the vertices reachable from roots, visiting
    --  roots and successors in order
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(_dfs)(g, set(), iter(roots), (), ())  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfs)  #268 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def dff(g: Array[T.List[int]]) -> T.List[Node[int]]:  #277 (line in Coconut source)
    """
    dff :: Graph -> [Tree Vertex]
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(dfs)(g, vertices(g))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dff)  #277 (line in Coconut source)


def postOrd(g: Array[T.List[int]]) -> T.List[int]:  #284 (line in Coconut source)
    """
    postOrd :: Graph -> [Vertex]
    """  #287 (line in Coconut source)
    return [t.rootLabel for tree in dff(g) for t in postorder(tree)]  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postOrd)  #284 (line in Coconut source)


def topSort(g: Array[T.List[int]]) -> T.List[int]:  #291 (line in Coconut source)
    """
    topSort :: Graph -> [Vertex]
    -- every vertex comes before its successors (if the graph is acyclic)
    """  #295 (line in Coconut source)
    return postOrd(g)[::-1]  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topSort)  #291 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def reverseTopSort(g: Array[T.List[int]]) -> T.List[int]:  #299 (line in Coconut source)
    """
    reverseTopSort :: Graph -> [Vertex]
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(postOrd)(g)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseTopSort)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def components(g: Array[T.List[int]]) -> T.List[Node[int]]:  #306 (line in Coconut source)
    """
    components :: Graph -> [Tree Vertex]
    -- the connected components, ignoring edge directions
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(dff)(buildG(bounds(g), edges(g) + [(w, v) for v, w in edges(g)]))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(components)  #306 (line in Coconut source)


def bcc(g: Array[T.List[int]]) -> T.List[Node[T.List[int]]]:  #314 (line in Coconut source)
    """
    bcc :: Graph -> [Tree [Vertex]]
    -- the biconnected components of an undirected graph (one with an edge
    --  each way): the vertices of each, in trees where a component is
    --  below the one it shares a vertex with
    """  #320 (line in Coconut source)
    _coconut_where_forest_0 = dff(g)  #326 (line in Coconut source)
    _coconut_where_number_0 = {  #327 (line in Coconut source)
        t.rootLabel: n  #328 (line in Coconut source)
        for n, t in enumerate((t for root in _coconut_where_forest_0 for t in preorder(root)))}  #329 (line in Coconut source)


    #: how far up the search tree a subtree's edges reach, the vertices of it
    #:  that are in the same component as its parent, and the components below that
    return [  #321 (line in Coconut source)
        Node([root.rootLabel, *vs], comps)  #322 (line in Coconut source)
        for root in  #323 (line in Coconut source)
        _coconut_where_forest_0 for _, vs, comps in map(_coconut_partial(foldTree, _coconut_partial(_bicomponents, g, _coconut_where_number_0)), root.subForest)]  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bcc)  #314 (line in Coconut source)


if TYPE_CHECKING:  #335 (line in Coconut source)
    _Bicomp = _coconut.TypeAliasType("_Bicomp", '(_coconut.typing.Tuple[int, T.List[int], T.List[Node[T.List[int]]]])')  # type: _coconut.typing.TypeAlias  #335 (line in Coconut source)
else:  #335 (line in Coconut source)
    _Bicomp = _coconut_type_alias('_Bicomp', '(_coconut.typing.Tuple[int, T.List[int], T.List[Node[T.List[int]]]])', _coconut.globals())  #335 (line in Coconut source)



def _bicomponents(  #338 (line in Coconut source)
    g: Array[T.List[int]],  #339 (line in Coconut source)
    number: T.Dict[int, int],  #340 (line in Coconut source)
    v: int,  #341 (line in Coconut source)
    children: T.List[_Bicomp]  #342 (line in Coconut source)
    ) -> _Bicomp:  #343 (line in Coconut source)
    _coconut_where_here_0 = number[v]  #345 (line in Coconut source)
    _coconut_where_low_0 = min(  #346 (line in Coconut source)
        [_coconut_where_here_0,]  #347 (line in Coconut source)
        + [number[w] for w in index(g, v)]  #348 (line in Coconut source)
        + [child_low for child_low, _, _ in children])  #349 (line in Coconut source)
    _coconut_where_above_0 = [w for child_low, ws, _ in children if child_low < _coconut_where_here_0 for w in ws]  #351 (line in Coconut source)
    _coconut_where_below_0 = [  #352 (line in Coconut source)
        comp  #353 (line in Coconut source)
        for child_low, ws, comps in children  #354 (line in Coconut source)
        for comp in (comps if child_low < _coconut_where_here_0 else [Node([v,] + ws, comps),])]  #355 (line in Coconut source)


    return (_coconut_where_low_0, [v,] + _coconut_where_above_0, _coconut_where_below_0)  #344 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bicomponents)  #338 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def scc(g: Array[T.List[int]]) -> T.List[Node[int]]:  #359 (line in Coconut source)
    """
    scc :: Graph -> [Tree Vertex]
    -- the strongly connected components, in reverse topological order
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(dfs)(g, (reversed)(reverseTopSort(transposeG(g))))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scc)  #359 (line in Coconut source)


def reachable(g: Array[T.List[int]], v: int) -> T.List[int]:  #367 (line in Coconut source)
    """
    reachable :: Graph -> Vertex -> [Vertex]
    """  #370 (line in Coconut source)
    return [x for t in dfs(g, [v,]) for x in flatten(t)]  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachable)  #367 (line in Coconut source)


def path(g: Array[T.List[int]], v: int, w: int) -> bool:  #374 (line in Coconut source)
    """
    path :: Graph -> Vertex -> Vertex -> Bool
    """  #377 (line in Coconut source)
    return w in reachable(g, v)  #378 (line in Coconut source)


# Strongly connected components of keyed nodes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #374 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #384 (line in Coconut source)
_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #384 (line in Coconut source)

def stronglyConnCompR(  #384 (line in Coconut source)
    entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]  #385 (line in Coconut source)
    ) -> T.List[SCC[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]]:  #386 (line in Coconut source)
    """
    stronglyConnCompR :: Ord key => [(node, key, [key])] -> [SCC (node, key, [key])]
    -- the strongly connected components, in reverse topological order
    --  (each component comes after every component it depends on)
    """  #391 (line in Coconut source)
    items = list(entries)  #392 (line in Coconut source)
    if not items:  #393 (line in Coconut source)
        return []  #394 (line in Coconut source)
    g, node_from_vertex, _ = graphFromEdges(items)  #395 (line in Coconut source)

    def decode(t: Node[int]) -> SCC[(_coconut.typing.Tuple[_coconut_typevar_N_2, _coconut_typevar_K_2, T.List[_coconut_typevar_K_2]])]:  #397 (line in Coconut source)
        v = t.rootLabel  #398 (line in Coconut source)
        if t.subForest or v in index(g, v):  #399 (line in Coconut source)
            return CyclicSCC([node_from_vertex(x) for x in flatten(t)])  #400 (line in Coconut source)
        return AcyclicSCC(node_from_vertex(v))  #401 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode, None, lambda: {"Node": lambda: Node, "int": lambda: int, "SCC": lambda: SCC, "_coconut": lambda: _coconut, "_coconut_typevar_N_2": lambda: _coconut_typevar_N_2, "_coconut_typevar_K_2": lambda: _coconut_typevar_K_2, "T": lambda: T})  #397 (line in Coconut source)


    return [decode(t) for t in scc(g)]  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stronglyConnCompR)  #384 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #406 (line in Coconut source)
_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #406 (line in Coconut source)

def stronglyConnComp(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_N_3, _coconut_typevar_K_3, T.List[_coconut_typevar_K_3]])]) -> T.List[SCC[_coconut_typevar_N_3]]:  #406 (line in Coconut source)
    """
    stronglyConnComp :: Ord key => [(node, key, [key])] -> [SCC node]
    """  #409 (line in Coconut source)
    return [T.cast(SCC[_coconut_typevar_N_3], fmap(_coconut.operator.itemgetter((0)), c)) for c in stronglyConnCompR(entries)]  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stronglyConnComp)  #406 (line in Coconut source)


__all__ = [  #413 (line in Coconut source)
    "Vertex",  #414 (line in Coconut source)
    "Edge",  #415 (line in Coconut source)
    "Bounds",  #416 (line in Coconut source)
    "Graph",  #417 (line in Coconut source)
    "Table",  #418 (line in Coconut source)
    "SCC",  #419 (line in Coconut source)
    "AcyclicSCC",  #420 (line in Coconut source)
    "CyclicSCC",  #421 (line in Coconut source)
    "flattenSCC",  #422 (line in Coconut source)
    "flattenSCCs",  #423 (line in Coconut source)
    "vertices",  #424 (line in Coconut source)
    "edges",  #425 (line in Coconut source)
    "buildG",  #426 (line in Coconut source)
    "transposeG",  #427 (line in Coconut source)
    "outdegree",  #428 (line in Coconut source)
    "indegree",  #429 (line in Coconut source)
    "graphFromEdges",  #430 (line in Coconut source)
    "graphFromEdges_",  #431 (line in Coconut source)
    "dfs",  #432 (line in Coconut source)
    "dff",  #433 (line in Coconut source)
    "postOrd",  #434 (line in Coconut source)
    "topSort",  #435 (line in Coconut source)
    "reverseTopSort",  #436 (line in Coconut source)
    "components",  #437 (line in Coconut source)
    "scc",  #438 (line in Coconut source)
    "reachable",  #439 (line in Coconut source)
    "path",  #440 (line in Coconut source)
    "stronglyConnCompR",  #441 (line in Coconut source)
    "stronglyConnComp",  #442 (line in Coconut source)
    "NECyclicSCC",  #443 (line in Coconut source)
    "flattenSCC1",  #444 (line in Coconut source)
    "bcc",  #445 (line in Coconut source)
    "Tree",  #446 (line in Coconut source)
    "Forest",  #447 (line in Coconut source)
    "Node",  #448 (line in Coconut source)
    "rootLabel",  #449 (line in Coconut source)
    "subForest",  #450 (line in Coconut source)
    "foldTree"]  #451 (line in Coconut source)
