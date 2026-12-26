#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa1284325

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Data/Graph/Inductive/Query/SP.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph.Inductive.Query.SP: shortest paths, for edges labeled with lengths
that aren't negative.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Gr  #9 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import LPath  #9 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Path  #9 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.Heap import Heap  #10 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.Heap import isEmpty  #10 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.Heap import mergeAll  #10 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.Heap import splitMin  #10 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.Heap import unit  #10 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.RootPath import LRTree  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.Thread import unvisited  #18 (line in Coconut source)


def _nested(path: T.List[T.Any]) -> T.Any:  #21 (line in Coconut source)
    return reduce(  #21 (line in Coconut source)
        lambda rest, x: (x, rest), reversed(path), None)  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nested)  #21 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #26 (line in Coconut source)

@_coconut_tco  #26 (line in Coconut source)
def _labeled_path(p: T.Any) -> LPath[_coconut_typevar_B_0]:  #26 (line in Coconut source)
    return _coconut_tail_call_of(LPath)((list)(unfold(ident, p)))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labeled_path)  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def _best_first(  #29 (line in Coconut source)
    key: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #30 (line in Coconut source)
    heap: Heap[T.Any, T.Any],  #31 (line in Coconut source)
    g: Gr[T.Any, T.Any]) -> _coconut.typing.Iterable[T.Any]:  #32 (line in Coconut source)
    """
    Visit nodes in the order of a heap of paths to them, as nested pairs
    (labeled node, rest), adding the paths that go on from each one, whose
    keys are made from the label of the path so far and that of the edge.
    """  #38 (line in Coconut source)
    visit = unvisited(g)  #39 (line in Coconut source)

    @_coconut_tco  #41 (line in Coconut source)
    def step(h: Heap[T.Any, T.Any]) -> T.Any:  #41 (line in Coconut source)
        while True:  #41 (line in Coconut source)
            if isEmpty(h):  #42 (line in Coconut source)
                return None  #43 (line in Coconut source)
            _, p, rest = splitMin(h)  #44 (line in Coconut source)
            c = visit(p[0][0])  #45 (line in Coconut source)
            if c is None:  #46 (line in Coconut source)
                try:  #47 (line in Coconut source)
                    _coconut_tre_check_0 = step is _coconut_recursive_func_0  #47 (line in Coconut source)
                except _coconut.NameError:  #47 (line in Coconut source)
                    _coconut_tre_check_0 = False  #47 (line in Coconut source)
                if _coconut_tre_check_0:  #47 (line in Coconut source)
                    (h,) = (rest,)  #47 (line in Coconut source)
                    continue  #47 (line in Coconut source)
                else:  #47 (line in Coconut source)
                    return _coconut_tail_call_of(step)(rest)  #47 (line in Coconut source)

            extended = ((key(p[0][1], l), w) for l, w in c[3])  #48 (line in Coconut source)
            return (p, mergeAll([rest, *(unit(k, ((w, k), p)) for k, w in extended)]))  #49 (line in Coconut source)
            return None  #41 (line in Coconut source)

    _coconut_recursive_func_0 = step  #41 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"Heap": lambda: Heap, "T": lambda: T})  #41 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(step, heap)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_first)  #29 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #54 (line in Coconut source)

def dijkstra(heap: Heap[_coconut_typevar_B_1, LPath[_coconut_typevar_B_1]], g: Gr[T.Any, _coconut_typevar_B_1]) -> LRTree[_coconut_typevar_B_1]:  #54 (line in Coconut source)
    """
    dijkstra :: (Graph gr, Real b) => Heap b (LPath b) -> gr a b -> LRTree b
    -- the shortest paths from each node back to the start of one in the heap
    """  #58 (line in Coconut source)
    return [_labeled_path(p) for p in _best_first((_coconut.operator.add), _nest_paths(heap), g)]  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dijkstra)  #54 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def _nest_paths(heap: Heap[T.Any, T.Any]) -> Heap[T.Any, T.Any]:  #62 (line in Coconut source)

        if isEmpty(heap):  #64 (line in Coconut source)
            _coconut_case_h_0 = heap  #64 (line in Coconut source)
            return _coconut_case_h_0  #64 (line in Coconut source)
        _coconut_case_h_1 = _coconut_sentinel  #65 (line in Coconut source)
        k, p, rest = splitMin(_coconut_case_h_1)  #66 (line in Coconut source)
        return mergeAll([unit(k, _nested(p.unLPath)), _nest_paths(rest)])  #67 (line in Coconut source)


else:  #62 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    @_coconut_match_params('1 heap', {"heap": 'Heap[T.Any, T.Any]', "return": 'Heap[T.Any, T.Any]'})  #62 (line in Coconut source)
    def _nest_paths(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #62 (line in Coconut source)
        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("h" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("h")  #64 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_temp_0  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                h = _coconut_match_set_name_h  #64 (line in Coconut source)
                if isEmpty(h):  #64 (line in Coconut source)

                    return h  #64 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut_match_check_0 = False  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("h" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("h")  #65 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_temp_1  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                h = _coconut_match_set_name_h  #65 (line in Coconut source)

                k, p, rest = splitMin(h)  #66 (line in Coconut source)
                return _coconut_tail_call_of(mergeAll)([unit(k, _nested(p.unLPath)), _nest_paths(rest)])  #67 (line in Coconut source)



        if _coconut_match_check_0 is False:  #62 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nest_paths', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def _shortest(v: int, g: Gr[T.Any, _coconut_typevar_B_2]) -> _coconut.typing.Iterable[T.Any]:  #70 (line in Coconut source)
    return _coconut_tail_call_of(_best_first)((_coconut.operator.add)  #70 (line in Coconut source)
        , unit(0, ((v, 0), None)), g)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shortest)  #70 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #75 (line in Coconut source)

def spTree(v: int, g: Gr[T.Any, _coconut_typevar_B_3]) -> LRTree[_coconut_typevar_B_3]:  #75 (line in Coconut source)
    """
    spTree :: (Graph gr, Real b) => Node -> gr a b -> LRTree b
    -- the shortest paths from each node back to v, where each node is labeled
    --  with its distance
    """  #80 (line in Coconut source)
    return [_labeled_path(p) for p in _shortest(v, g)]  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spTree)  #75 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #84 (line in Coconut source)

def spLength(s: int, t: int, g: Gr[T.Any, _coconut_typevar_B_4]) -> Maybe[_coconut_typevar_B_4]:  #84 (line in Coconut source)
    """
    spLength :: (Graph gr, Real b) => Node -> Node -> gr a b -> Maybe b
    -- the length of the shortest path from s to t, if there's one
    """  #88 (line in Coconut source)
    return next((Just(p[0][1]) for p in _shortest(s, g) if p[0][0] == t), nothing)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spLength)  #84 (line in Coconut source)


def sp(s: int, t: int, g: Gr[T.Any, T.Any]) -> Maybe[Path]:  #92 (line in Coconut source)
    """
    sp :: (Graph gr, Real b) => Node -> Node -> gr a b -> Maybe Path
    -- the shortest path from s to t, if there's one
    """  #96 (line in Coconut source)
    return next((  #97 (line in Coconut source)
            Just([v for v, _ in _labeled_path(p).unLPath][::-1])  #99 (line in Coconut source)
            for p in _shortest(s, g)  #100 (line in Coconut source)
            if p[0][0] == t),  #101 (line in Coconut source)
        nothing)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sp)  #92 (line in Coconut source)


__all__ = [  #107 (line in Coconut source)
    "LRTree",  #108 (line in Coconut source)
    "Heap",  #109 (line in Coconut source)
    "dijkstra",  #110 (line in Coconut source)
    "spTree",  #111 (line in Coconut source)
    "spLength",  #112 (line in Coconut source)
    "sp"]  #113 (line in Coconut source)
